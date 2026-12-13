"""Frozen battery B0-B4, B6, B7 (CRITERIA_FROZEN.md). B5 (NEOWISE) is in neowise.py.
Every external query fails closed: an exception is recorded as UNVERIFIED in the result."""
import os, json, math, time, warnings, urllib.request
warnings.filterwarnings('ignore')
import numpy as np, pandas as pd
import astropy.units as u
from astropy.coordinates import SkyCoord
from astropy.io import fits
from astroquery.ipac.irsa import Irsa
from astroquery.vizier import Vizier
from astroquery.ipac.ned import Ned
import pyvo

ROOT = os.environ.get('TS_ROOT', '.')
CACHE = f'{ROOT}/out/cache'; os.makedirs(CACHE, exist_ok=True)
TRACTOR = f'{ROOT}/data_raw/tractor'; os.makedirs(TRACTOR, exist_ok=True)
SIMBAD = pyvo.dal.TAPService('https://simbad.cfa.harvard.edu/simbad/sim-tap')
VZ = Vizier(row_limit=200, columns=['**', '_RAJ2000', '_DEJ2000']); VZ.VIZIER_SERVER = 'vizier.cfa.harvard.edu'
F0 = {'w1': 309.540, 'w2': 171.787, 'w3': 31.674, 'w4': 8.363}        # Jy, Vega zero points (Wright 2010)
VEGA2AB = {'w1': 2.699, 'w2': 3.339, 'w3': 5.174, 'w4': 6.620}
EP_ALLWISE, EP_2MASS, EP_GAIA, EP_LS = 2010.56, 2000.0, 2016.0, 2016.0
PHOT = pd.read_csv(f'{ROOT}/out/photcal.csv')

def retry(f, n=3, wait=5):
    for i in range(n):
        try:
            return f()
        except Exception as e:
            err = e; time.sleep(wait * (i + 1))
    raise err

def prop(t, ep):
    """Gaia DR3 position propagated to epoch ep (linear, no RV)."""
    ra, dec = float(t['ra']), float(t['dec'])
    pmra, pmdec = t.get('pmra'), t.get('pmdec')
    if pmra is None or pmdec is None or not np.isfinite(pmra) or not np.isfinite(pmdec) or not np.isfinite(t.get('ra_gaia', np.nan)):
        return ra, dec
    dt = ep - EP_GAIA
    return ra + pmra * dt / 3.6e6 / math.cos(math.radians(dec)), dec + pmdec * dt / 3.6e6

def sep(ra1, dec1, ra2, dec2):
    return SkyCoord(ra1 * u.deg, dec1 * u.deg).separation(SkyCoord(ra2 * u.deg, dec2 * u.deg)).arcsec

def phot_colour(bprp, key):
    """Interpolated median colour from the frozen table (bin centres)."""
    P = PHOT.dropna(subset=[key])
    x = (P.bp_rp_lo + P.bp_rp_hi) / 2
    return float(np.interp(bprp, x, P[key])), float(np.interp(bprp, x, P[key + '_sd']))

def mag2jy(m, b): return F0[b] * 10 ** (-0.4 * m)

def allwise(t):
    ra, dec = prop(t, EP_ALLWISE)
    w = retry(lambda: Irsa.query_region(SkyCoord(ra * u.deg, dec * u.deg), catalog='allwise_p3as_psd', spatial='Cone', radius=12 * u.arcsec))
    rows = []
    for r in w:
        d = {k: (None if np.ma.is_masked(r[k]) else (r[k].item() if hasattr(r[k], 'item') else r[k])) for k in
             ['designation', 'ra', 'dec', 'sigra', 'sigdec', 'w1mpro', 'w1sigmpro', 'w2mpro', 'w2sigmpro', 'w3mpro', 'w3sigmpro', 'w3snr',
              'w4mpro', 'w4sigmpro', 'w4snr', 'cc_flags', 'ext_flg', 'ph_qual', 'nb', 'na']}
        d['sep'] = sep(ra, dec, d['ra'], d['dec']); rows.append(d)
    rows.sort(key=lambda d: d['sep'])
    return rows, (ra, dec)

def tmass(t):
    ra, dec = prop(t, EP_2MASS)
    r = retry(lambda: Irsa.query_region(SkyCoord(ra * u.deg, dec * u.deg), catalog='fp_psc', spatial='Cone', radius=3 * u.arcsec))
    if len(r) == 0:
        return None
    s = SkyCoord(r['ra'], r['dec'], unit='deg').separation(SkyCoord(ra * u.deg, dec * u.deg)).arcsec
    i = int(np.argmin(s)); x = r[i]
    return {'k_m': None if np.ma.is_masked(x['k_m']) else float(x['k_m']),
            'k_msigcom': None if np.ma.is_masked(x['k_msigcom']) else float(x['k_msigcom']),
            'ph_qual': str(x['ph_qual']), 'sep': float(s[i])}

_BRICKS = None
def bricks():
    global _BRICKS
    if _BRICKS is None:
        p = f'{TRACTOR}/survey-bricks.fits.gz'
        if not os.path.exists(p):
            urllib.request.urlretrieve('https://portal.nersc.gov/cfs/cosmo/data/legacysurvey/dr10/survey-bricks.fits.gz', p)
        _BRICKS = fits.getdata(p)
    return _BRICKS

def tractor_file(ra, dec):
    B = bricks()
    m = (B['RA1'] <= ra) & (ra < B['RA2']) & (B['DEC1'] <= dec) & (dec < B['DEC2'])
    if not m.any():
        return None, None
    name = B['BRICKNAME'][m][0]
    for rel, reg in [('dr10', 'south'), ('dr9', 'north')]:
        p = f'{TRACTOR}/{rel}-{reg}-tractor-{name}.fits'
        if os.path.exists(p) and os.path.getsize(p) > 1000:
            return p, f'{rel}/{reg}'
        url = f'https://portal.nersc.gov/cfs/cosmo/data/legacysurvey/{rel}/{reg}/tractor/{name[:3]}/tractor-{name}.fits'
        try:
            urllib.request.urlretrieve(url, p)
            if os.path.getsize(p) > 1000:
                return p, f'{rel}/{reg}'
        except Exception:
            if os.path.exists(p): os.remove(p)
    return None, None

def tractor(t, phot_w3_vega, phot_w4_vega):
    ra, dec = float(t['ra']), float(t['dec'])
    p, rel = tractor_file(ra, dec)
    if p is None:
        return {'status': 'N/A (outside Legacy footprint)'}
    d = fits.getdata(p)
    s = SkyCoord(d['ra'] * u.deg, d['dec'] * u.deg).separation(SkyCoord(ra * u.deg, dec * u.deg)).arcsec
    m = s < 12
    S = d[m]; ss = s[m]
    out = {'status': 'OK', 'release': rel, 'file': os.path.basename(p), 'n_12as': int(m.sum()), 'sources': []}
    for r, sp in zip(S, ss):
        e = {'type': r['type'].strip() if isinstance(r['type'], str) else r['type'].decode().strip(), 'sep': float(sp),
             'flux_r': float(r['flux_r']), 'ref_cat': str(r['ref_cat']).strip(), 'ref_id': int(r['ref_id'])}
        for b in ['w1', 'w2', 'w3', 'w4']:
            f, iv = float(r[f'flux_{b}']), float(r[f'flux_ivar_{b}'])
            e[f'flux_{b}'] = f; e[f'snr_{b}'] = f * math.sqrt(iv) if iv > 0 else 0.0; e[f'err_{b}'] = 1 / math.sqrt(iv) if iv > 0 else None
        out['sources'].append(e)
    # star match: Gaia-referenced Tractor source (ref_id == Gaia id) or nearest PSF within 1" (1.5" if PM>100 mas/yr)
    gid = str(t.get('gaia_dr3_id') or '')
    star = [e for e in out['sources'] if gid and str(e['ref_id']) == gid]
    pm = math.hypot(t.get('pmra') or 0, t.get('pmdec') or 0) if np.isfinite(t.get('pmra') or np.nan) else 0
    rad = 1.5 if pm > 100 else 1.0
    if not star:
        star = [e for e in sorted(out['sources'], key=lambda e: e['sep']) if e['sep'] < rad]
    out['star'] = star[0] if star else None
    if out['star'] is None:
        out['status'] = 'N/A (star not in Tractor)'
        return out
    for b, ph in [('w3', phot_w3_vega), ('w4', phot_w4_vega)]:
        st = out['star']
        if ph is None:
            continue
        phn = 10 ** (-0.4 * (ph + VEGA2AB[b] - 22.5))
        err = st[f'err_{b}']
        chi = (st[f'flux_{b}'] - phn) / math.sqrt((err or 1e9) ** 2 + (0.05 * phn) ** 2)
        pos = sum(max(e[f'flux_{b}'], 0) for e in out['sources'])
        others = [e for e in out['sources'] if e is not st and e[f'snr_{b}'] >= 3]
        out[b] = {'phot_nmgy': phn, 'star_flux': st[f'flux_{b}'], 'star_chi': chi,
                  'f_star': (max(st[f'flux_{b}'], 0) / pos) if pos > 0 else None,
                  'others_3sig': [(o['type'], round(o['sep'], 2), round(o[f'snr_{b}'], 1)) for o in others]}
    out['nonpsf_r23_6p5'] = [(e['type'], round(e['sep'], 2), round(e['flux_r'], 2)) for e in out['sources']
                             if e is not out['star'] and e['type'] not in ('PSF', 'DUP') and e['sep'] < 6.5 and e['flux_r'] > 0.631]
    return out

RADIO = [('FIRST', 'VIII/92/first14', 3), ('NVSS', 'VIII/65/nvss', 15), ('VLASS', 'J/ApJS/255/30/comp', 3),
         ('LoTSS-DR2', 'J/A+A/659/A1/catalog', 3), ('RACS-low', 'J/other/PASA/38.58', 10)]
def radio(ra, dec, ir=None):
    out = {}
    for lab, cat, rmax in RADIO:
        try:
            q = retry(lambda: VZ.query_region(SkyCoord(ra * u.deg, dec * u.deg), radius=30 * u.arcsec, catalog=cat), n=2)
            if len(q) == 0:
                out[lab] = {'n': 0, 'hits': []}; continue
            T = q[0]; hits = []
            for r in T:
                rr, dd = float(r['_RAJ2000']), float(r['_DEJ2000'])
                s_star = sep(ra, dec, rr, dd)
                s_ir = sep(ir[0], ir[1], rr, dd) if ir else None
                if s_star <= rmax or (s_ir is not None and s_ir <= rmax):
                    hits.append({'ra': rr, 'dec': dd, 'sep_star': s_star, 'sep_ir': s_ir})
            out[lab] = {'n_30as': len(T), 'hits': hits}
        except Exception as e:
            out[lab] = {'status': 'UNVERIFIED', 'err': str(e)[:120]}
    return out

CATS = [('CottenSong2016', 'J/ApJS/225/15'), ('MartonWISE_YSO', 'J/MNRAS/458/3479'), ('SPICY', 'J/ApJS/254/33'), ('VSX', 'B/vsx/vsx')]
def priors(ra, dec):
    out = {}
    try:
        q = (f"SELECT main_id, otype, ra, dec, DISTANCE(POINT('ICRS',ra,dec),POINT('ICRS',{ra},{dec}))*3600 AS sep "
             f"FROM basic WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{ra},{dec},{10/3600}))=1")
        t = retry(lambda: SIMBAD.search(q).to_table())
        out['simbad'] = [(str(r['main_id']), str(r['otype']), round(float(r['sep']), 2)) for r in t]
    except Exception as e:
        out['simbad'] = 'UNVERIFIED ' + str(e)[:100]
    try:
        t = retry(lambda: Ned.query_region(SkyCoord(ra * u.deg, dec * u.deg), radius=10 * u.arcsec), n=2)
        out['ned'] = [(str(r['Object Name']), str(r['Phys Type']), None if np.ma.is_masked(r['Redshift (z)']) else float(r['Redshift (z)']),
                       round(float(r['Separation']) * 60, 2)) for r in t]
    except Exception as e:
        out['ned'] = 'UNVERIFIED ' + str(e)[:100]
    for lab, cat in CATS:
        try:
            q = retry(lambda: VZ.query_region(SkyCoord(ra * u.deg, dec * u.deg), radius=5 * u.arcsec, catalog=cat), n=2)
            out[lab] = 0 if len(q) == 0 else len(q[0])
        except Exception as e:
            out[lab] = 'UNVERIFIED'
    return out

def run(t):
    t = {k: (None if (isinstance(v, float) and not np.isfinite(v)) else v) for k, v in t.items()}
    for k in ['ra', 'dec', 'pmra', 'pmdec', 'ra_gaia', 'bp_rp', 'ruwe', 'ipd_frac_multi_peak', 'parallax']:
        t[k] = float(t[k]) if t.get(k) is not None else np.nan
    R = {'target': t['target']}
    aw, (raw, dew) = allwise(t)
    R['allwise_all'] = aw
    ir = aw[0] if aw and aw[0]['sep'] <= 3.0 else None
    R['ir'] = ir
    if ir is None:
        R['B0'] = 'NO-IR-SOURCE'
    # B0
    tm = tmass(t) if np.isfinite(t['ra_gaia']) else None
    R['tmass'] = tm
    phw3 = phw4 = None
    galaxy = str(t.get('is_galaxy')) == 'True'
    if ir and not galaxy and np.isfinite(t['bp_rp']):
        if tm and tm['k_m'] is not None:
            c3, sd3 = phot_colour(t['bp_rp'], 'ksw3'); c4, sd4 = phot_colour(t['bp_rp'], 'ksw4')
            phw3, phw4, base = tm['k_m'] - c3, tm['k_m'] - c4, 'Ks'
        else:
            c3, sd3 = phot_colour(t['bp_rp'], 'w1w3'); c4, sd4 = phot_colour(t['bp_rp'], 'w1w4')
            phw3, phw4, base = ir['w1mpro'] - c3, ir['w1mpro'] - c4, 'W1'
        b0 = {'base': base, 'phot_w3': phw3, 'phot_w4': phw4}
        for b, ph in [('w3', phw3), ('w4', phw4)]:
            m, sg = ir[f'{b}mpro'], ir[f'{b}sigmpro']
            if m is None or sg is None:
                b0[f'chi_{b}'] = None; continue
            fo, fp = mag2jy(m, b), mag2jy(ph, b)
            so = fo * sg * math.log(10) / 2.5
            b0[f'chi_{b}'] = (fo - fp) / math.sqrt(so ** 2 + (0.05 * fp) ** 2)
            b0[f'ratio_{b}'] = fo / fp
        q4 = ir['ph_qual'][3] in 'AB'
        b0['reproduced'] = bool((b0.get('chi_w3') or 0) >= 5 or ((b0.get('chi_w4') or 0) >= 5 and q4))
        b0['excess_bands'] = [b for b in ['w3', 'w4'] if (b0.get(f'chi_{b}') or 0) >= 5 and (b == 'w3' or q4)]
        R['B0'] = b0
    elif galaxy:
        R['B0'] = {'reproduced': None, 'note': 'N/A galaxy'}
    elif ir:   # D5: no Gaia star -> no photosphere model
        R['B0'] = {'reproduced': None, 'note': 'N/A no Gaia DR3 star within 2"'}
    # B1
    if ir:
        cc, ph = ir['cc_flags'], ir['ph_qual']
        bands = R['B0'].get('excess_bands') if isinstance(R['B0'], dict) and R['B0'].get('excess_bands') else ['w3']
        idx = {'w3': 2, 'w4': 3}
        R['B1'] = {'cc_w3': cc[2], 'cc_w4': cc[3], 'ext_flg': ir['ext_flg'], 'nb': ir['nb'], 'ph_qual': ph,
                   'Q': bool(cc[2] != '0' or cc[3] != '0' or (ir['ext_flg'] or 0) > 0 or (ir['nb'] or 1) > 1 or
                             any(ph[idx[b]] not in 'AB' for b in bands)),
                   'artefact_in_excess_bands': bool(bands and all(cc[idx[b]] in 'DHOP' for b in bands))}
    # B2
    try:
        R['B2'] = tractor(t, phw3, phw4) if not galaxy else {'status': 'N/A galaxy'}
    except Exception as e:
        R['B2'] = {'status': 'UNVERIFIED', 'err': str(e)[:150]}
    # B3
    if ir and ir['w1mpro'] is not None and ir['w2mpro'] is not None:
        w1, w2, w3, w4 = ir['w1mpro'], ir['w2mpro'], ir['w3mpro'], ir['w4mpro']
        agn = (w1 - w2) >= 0.8 and w2 < 15.05
        hd = w1 > 17.4 and ((w4 is not None and w4 < 7.7 and (w2 - w4) > 8.2) or (w3 is not None and w3 < 10.6 and (w2 - w3) > 5.3))
        R['B3'] = {'W1-W2': w1 - w2, 'AGN_Stern12': bool(agn), 'hotDOG_E12': bool(hd), 'W1_brighter_than_17.4': w1 <= 17.4, 'C': bool(agn or hd)}
    # B4
    if ir and np.isfinite(t['ra_gaia']):
        off = sep(raw, dew, ir['ra'], ir['dec'])
        sig = math.hypot(max(ir['sigra'] or 0, 0.1), max(ir['sigdec'] or 0, 0.1)) / math.sqrt(2)
        R['B4'] = {'offset_as': off, 'offset_sig': off / sig, 'O': bool(off / sig > 3 and off > 0.5),
                   'ruwe': t['ruwe'], 'R': bool(np.isfinite(t['ruwe']) and t['ruwe'] > 1.4),
                   'ipd_multi': t['ipd_frac_multi_peak'], 'R2': bool(np.isfinite(t['ipd_frac_multi_peak']) and t['ipd_frac_multi_peak'] > 2)}
    # B6, B7 (at star position, epoch 2000 for catalogues near enough; IR position also checked for radio)
    r0, d0 = prop(t, 2000.0) if np.isfinite(t['ra_gaia']) else (t['ra'], t['dec'])
    R['B6'] = radio(r0, d0, (ir['ra'], ir['dec']) if ir else None)
    R['B7'] = priors(r0, d0)
    return R

if __name__ == '__main__':
    import sys
    T = pd.read_csv(f'{ROOT}/out/targets.csv', dtype={'gaia_dr3_id': str})
    sel = sys.argv[1].split(',') if len(sys.argv) > 1 else None
    for _, row in T.iterrows():
        if sel and not any(row.target.startswith(s) for s in sel):
            continue
        p = f"{CACHE}/{row.target}.json"
        if os.path.exists(p):
            continue
        t0 = time.time()
        try:
            R = run(row.to_dict())
        except Exception as e:
            R = {'target': row.target, 'FATAL': str(e)[:300]}
        json.dump(R, open(p, 'w'), indent=1, default=str)
        b0 = R.get('B0')
        print(row.target, round(time.time() - t0), 'B0', b0 if not isinstance(b0, dict) else
              {k: (round(v, 2) if isinstance(v, float) else v) for k, v in b0.items()}, flush=True)
