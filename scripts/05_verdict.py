"""Apply CRITERIA_FROZEN section 4 to cached battery results -> out/scorecard.csv (+ scorecard.json)."""
import os, json, glob, math, warnings
warnings.filterwarnings('ignore')
import numpy as np, pandas as pd
import astropy.units as u
from astropy.coordinates import SkyCoord
from astropy.io import fits

ROOT = os.environ.get('TS_ROOT', '.')
GAL_OTYPES = {'G', 'GiC', 'GiG', 'GiP', 'AGN', 'QSO', 'Sy1', 'Sy2', 'SyG', 'BLL', 'Bla', 'LIN', 'rG', 'EmG', 'SBG', 'IG',
              'PaG', 'BiC', 'ClG', 'GrG', 'CGG', 'LSB', 'H2G', 'bCG', 'AG?', 'Q?', 'G?', 'Gr?', 'Bz?', 'BL?', 'SFG', 'BClG'}
YSO_OTYPES = {'Y*O', 'YSO', 'Or*', 'TT*'}   # D8: frozen text 'YSO, Orion variable or T Tauri' (was a wider set incl. Y*?, Be*)
NED_GAL = {'G', 'QSO', 'GPair', 'GTrpl', 'GGroup', 'GClstr', 'QGroup', 'Q_Lens', 'G_Lens', 'RadioS', 'IrS', 'UvS', 'XrayS'}
NED_GAL_STRICT = {'G', 'QSO', 'GPair', 'GTrpl', 'GGroup', 'GClstr', 'QGroup', 'Q_Lens', 'G_Lens'}
T = pd.read_csv(f'{ROOT}/out/targets.csv', dtype={'gaia_dr3_id': str}).set_index('target')
LIT = json.load(open(f'{ROOT}/claims/literature_vlbi.json')) if os.path.exists(f'{ROOT}/claims/literature_vlbi.json') else {}

RADIO_EP = {'FIRST': (1997.0, 1.0), 'NVSS': (1995.0, 5.0), 'VLASS': (2019.0, 1.0), 'LoTSS-DR2': (2016.0, 1.0), 'RACS-low': (2019.5, 2.5)}   # D7: epoch, 1-sigma position error (")

def star_at(t, ep):
    if not np.isfinite(t.get('ra_gaia', np.nan)) or not np.isfinite(t.pmra):
        return float(t.ra), float(t.dec)
    dt = ep - 2016.0
    return float(t.ra) + t.pmra * dt / 3.6e6 / math.cos(math.radians(float(t.dec))), float(t.dec) + t.pmdec * dt / 3.6e6

def sep(a, b, c, d):
    return SkyCoord(a * u.deg, b * u.deg).separation(SkyCoord(c * u.deg, d * u.deg)).arcsec

def tractor_sources(B2):
    p = f"{ROOT}/data_raw/tractor/{B2.get('file')}"
    if not B2.get('file') or not os.path.exists(p):
        return None
    return fits.getdata(p)

def verdict(name, R, N):
    t = T.loc[name]
    galaxy = str(t.is_galaxy) == 'True'
    tests, soft, na = [], [], []
    if 'FATAL' in R:
        return dict(verdict='NOT RUN (fatal error)', deciding=R['FATAL'][:80])
    ir = R.get('ir')
    B0 = R.get('B0')
    if not ir:
        return dict(verdict='NO EXCESS (no AllWISE source within 3")', deciding='B0')
    excess_bands = []
    nostar = (not galaxy) and isinstance(B0, dict) and 'no Gaia' in str(B0.get('note'))
    if not galaxy and not nostar:
        if not isinstance(B0, dict) or B0.get('reproduced') is None:
            return dict(verdict='NOT RUN (B0 incomplete)', deciding=str(B0)[:80])
        if not B0['reproduced']:
            return dict(verdict='NO EXCESS (claim not reproduced)', deciding=f"B0 chi_w3={B0.get('chi_w3'):.1f} chi_w4={B0.get('chi_w4') or float('nan'):.1f}")
        excess_bands = B0['excess_bands']
    B1, B2, B3, B4, B6, B7 = (R.get(k) or {} for k in ['B1', 'B2', 'B3', 'B4', 'B6', 'B7'])
    # --- SECURE tests ---
    # (a) B2-SECURE-BLEND
    b2_bad = None
    if B2.get('status') == 'OK' and B2.get('star'):
        st = B2['star']
        if (st.get('err_w3') is None) or (st.get('flux_w3') == 0.0 and st.get('snr_w3') == 0.0):
            b2_bad = 'N/A (no Tractor WISE forced photometry in this brick) [D6]'
        elif any(e != st and e['sep'] < 0.5 and abs(e.get('snr_w3') or 0) > 3 for e in B2['sources']):
            b2_bad = 'N/A (duplicate Tractor model at the star position) [D6]'
    if b2_bad:
        na.append('B2:' + b2_bad)
    if B2.get('status') == 'OK' and B2.get('star') and not b2_bad:
        for b in excess_bands:
            x = B2.get(b)
            if x and abs(x['star_chi']) < 3 and x['others_3sig']:
                tests.append(f'B2-SECURE-BLEND({b}: star chi={x["star_chi"]:.1f}, others={x["others_3sig"][:2]})')
        fs = [B2[b]['f_star'] for b in excess_bands if B2.get(b) and B2[b]['f_star'] is not None]
        if any(f < 0.5 for f in fs):
            soft.append(f'B2-SOFT(f_star={min(fs):.2f})')
        if B2.get('nonpsf_r23_6p5'):
            soft.append(f'B2-SOFT(non-PSF r<23 within 6.5": {B2["nonpsf_r23_6p5"][:2]})')
    elif not galaxy and not b2_bad:
        na.append('B2:' + str(B2.get('status')))
    if nostar: na.append('B0: no Gaia star (D5)')
    # Tractor non-PSF positions for (b)/(d)
    nonpsf = []
    D = tractor_sources(B2) if B2.get('status') == 'OK' else None
    if D is not None:
        for r in D:
            ty = r['type'] if isinstance(r['type'], str) else r['type'].decode()
            if ty.strip() not in ('PSF', 'DUP') and sep(float(t.ra), float(t.dec), float(r['ra']), float(r['dec'])) < 30:
                nonpsf.append((float(r['ra']), float(r['dec']), ty.strip()))
    # (b) RAD
    radio_hits = []
    for lab, v in B6.items():
        if isinstance(v, dict) and v.get('status') == 'UNVERIFIED':
            na.append(f'B6:{lab} UNVERIFIED')
        for h in (v.get('hits') or []) if isinstance(v, dict) else []:
            radio_hits.append((lab, h))
    rad_secure = []
    for lab, h in radio_hits:
        ep, sig = RADIO_EP[lab]
        sra, sde = star_at(t, ep)
        s_star = sep(sra, sde, h['ra'], h['dec'])
        s_ir = h['sep_ir']
        near_np = [x for x in (sep(h['ra'], h['dec'], a, b) for a, b, _ in nonpsf) if x < 2 * sig]
        if s_star > 3 * sig and ((s_ir is not None and s_ir < 2 * sig) or near_np):
            rad_secure.append(f'{lab}(star {s_star:.1f}" > 3x{sig}", IR {s_ir if s_ir is None else round(s_ir,1)}")')
    if name in LIT:
        rad_secure.append('literature VLBI: ' + LIT[name])
    if rad_secure:
        tests.append(f'RAD-SECURE({rad_secure})')
    elif radio_hits:
        soft.append(f'RAD({[l for l, _ in radio_hits]})')
    # (c) catalogued objects
    sim = B7.get('simbad') if isinstance(B7.get('simbad'), list) else []
    if isinstance(B7.get('simbad'), str): na.append('B7:SIMBAD UNVERIFIED')
    ned = B7.get('ned') if isinstance(B7.get('ned'), list) else []
    if isinstance(B7.get('ned'), str): na.append('B7:NED UNVERIFIED')
    kgal = [s for s in sim if s[1] in GAL_OTYPES and s[2] <= 3.0]
    kgal += [n for n in ned if n[1] in NED_GAL_STRICT and n[3] <= 3.0 and (n[2] is not None)]
    kyso = [s for s in sim if s[1] in YSO_OTYPES and s[2] <= 1.5]
    kdisk = (B7.get('CottenSong2016') or 0) if isinstance(B7.get('CottenSong2016'), int) else 0
    if not galaxy:
        if kgal:
            tests.append(f'K-GAL({kgal[:2]})')
        if kyso:
            tests.append(f'K-YSO({kyso[:2]})')
    # (d) B4 O with IR source near a non-PSF Legacy source or NED galaxy
    if B4.get('O'):
        close = [ty for a, b, ty in nonpsf if sep(ir['ra'], ir['dec'], a, b) < 1.5]
        if close:
            tests.append(f'B4-O+nonPSF({close[:2]}, offset {B4["offset_as"]:.2f}")')
        else:
            soft.append(f'B4-O(offset {B4["offset_as"]:.2f}" = {B4["offset_sig"]:.1f} sig)')
    # (e) artefacts
    if B1.get('artefact_in_excess_bands') and not galaxy:
        tests.append(f'B1-ARTEFACT(cc={B1["cc_w3"]}{B1["cc_w4"]})')
    if B1.get('Q'):
        soft.append(f'B1-Q(cc={B1.get("cc_w3")}{B1.get("cc_w4")},ext={B1.get("ext_flg")},nb={B1.get("nb")},ph={B1.get("ph_qual")})')
    if B3.get('C'):
        soft.append(f'B3-C(AGN={B3["AGN_Stern12"]},hotDOG={B3["hotDOG_E12"]},W1-W2={B3["W1-W2"]:.2f})')
    # galaxies: SECURE only with RAD + AGN colours + catalogued AGN class
    if galaxy:
        agn_cls = [s for s in sim if s[1] in {'AGN', 'QSO', 'Sy1', 'Sy2', 'SyG', 'BLL', 'Bla', 'LIN', 'rG'}]
        tests = []
        if radio_hits and B3.get('C') and agn_cls:
            tests.append(f'GAL-AGN(radio {[l for l,_ in radio_hits]}, colours, SIMBAD {agn_cls[:1]})')
    info = []
    if kdisk: info.append('K-DISK(Cotten&Song2016)')
    if B4.get('R'): info.append(f'R(RUWE={B4["ruwe"]:.2f})')
    if B4.get('R2'): info.append('R2(ipd multi-peak)')
    if N and isinstance(N.get('w2'), dict):
        v = N['w2']
        info.append(f"B5 W2 ptp={v['ptp'] if v['ptp'] is None else round(v['ptp'],3)} ctrl_med={None if v['controls_median'] is None else round(v['controls_median'],3)} "
                    f"thr={None if v['threshold'] is None else round(v['threshold'],3)} n_ctrl={v['controls_n']} variable={v['variable']}")
    elif N:
        info.append(f"B5 {N.get('status')}")
    if tests:
        v = 'natural explanation SECURE'
    elif soft:
        v = 'natural explanation LIKELY'
    else:
        v = 'UNEXPLAINED by contamination'
    return dict(verdict=v, deciding='; '.join(tests) if tests else '; '.join(soft), soft='; '.join(soft), info='; '.join(info),
                na='; '.join(na), excess_bands=','.join(excess_bands),
                chi_w3=None if (galaxy or nostar) else round(B0.get('chi_w3') or 0, 1), chi_w4=None if (galaxy or nostar) else (round(B0['chi_w4'], 1) if B0.get('chi_w4') is not None else None),
                ratio_w3=None if (galaxy or nostar) else round(B0.get('ratio_w3') or 0, 2))

rows = []
for p in sorted(glob.glob(f'{ROOT}/out/cache/*.json')):
    name = os.path.basename(p)[:-5]
    R = json.load(open(p))
    np_ = f'{ROOT}/out/neowise/{name}.json'
    N = json.load(open(np_)) if os.path.exists(np_) else None
    d = verdict(name, R, N)
    d.update(target=name, role=T.loc[name, 'role'], tier=T.loc[name, 'tier'] if isinstance(T.loc[name, 'tier'], str) else '')
    rows.append(d)
S = pd.DataFrame(rows)
cols = ['target', 'role', 'tier', 'verdict', 'deciding', 'soft', 'info', 'na', 'excess_bands', 'chi_w3', 'chi_w4', 'ratio_w3']
S = S[[c for c in cols if c in S.columns]]
S.to_csv(f'{ROOT}/out/scorecard.csv', index=False)
pd.set_option('display.max_colwidth', 120); pd.set_option('display.width', 250)
print(S[['target', 'verdict', 'chi_w3', 'chi_w4', 'deciding', 'info']].to_string())
