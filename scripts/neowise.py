"""B5 NEOWISE W1/W2 variability vs brightness-matched field controls (CRITERIA_FROZEN B5).
Controls: 30 AllWISE sources within 30' with |dW2|<0.25, cc_flags '0000', ext_flg 0, W3 S/N<3, chosen nearest
to the target in W2 (ties by position). Target + controls are fetched in one IRSA TAP query with an uploaded table."""
import os, sys, json, time, math, warnings
warnings.filterwarnings('ignore')
import numpy as np, pandas as pd, pyvo
from astropy.table import Table

ROOT = os.environ.get('TS_ROOT', '.')
IRSA = pyvo.dal.TAPService('https://irsa.ipac.caltech.edu/TAP')
OUT = f'{ROOT}/out/neowise'; os.makedirs(OUT, exist_ok=True)

def controls(ra, dec, w2, n=30):
    q = f"""SELECT designation, ra, dec, w2mpro, w3snr FROM allwise_p3as_psd
    WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{ra},{dec},0.5))=1
    AND w2mpro BETWEEN {w2-0.25} AND {w2+0.25} AND cc_flags='0000' AND ext_flg=0
    AND ((w3snr<3 OR w3snr IS NULL) OR (w2mpro - w3mpro) < 0.5)"""   # Amendment A1
    t = IRSA.run_sync(q, maxrec=100000).to_table().to_pandas()
    t['d'] = np.hypot((t.ra - ra) * math.cos(math.radians(dec)), t.dec - dec) * 3600
    t = t[t.d > 30]
    t['dw2'] = (t.w2mpro - w2).abs()
    return t.sort_values(['dw2', 'd']).head(n)

def lightcurves(pos):
    ids = list(pos['id']); up = Table({'k': np.arange(len(ids), dtype=np.int32), 'ra': pos['ra'].astype(float).values, 'dec': pos['dec'].astype(float).values})
    q = """SELECT u.k, n.mjd, n.w1mpro, n.w2mpro, n.qual_frame, n.cc_flags, n.moon_masked, n.saa_sep
    FROM neowiser_p1bs_psd AS n, TAP_UPLOAD.pos AS u
    WHERE CONTAINS(POINT('ICRS',n.ra,n.dec),CIRCLE('ICRS',u.ra,u.dec,3.0/3600))=1"""
    df = IRSA.run_sync(q, maxrec=500000, uploads={'pos': up}).to_table().to_pandas()
    df['id'] = [ids[int(k)] for k in df['k']]
    return df

def stat(df, band):
    m = (df.qual_frame > 0) & (df.cc_flags.astype(str).str[:2] == '00') & (df.moon_masked.astype(str).str[:2] == '00') & (df.saa_sep > 5)
    d = df[m & np.isfinite(df[f'{band}mpro'])].sort_values('mjd')
    if len(d) < 8:
        return None, 0
    mjd = d.mjd.values; mag = d[f'{band}mpro'].values
    g = np.split(np.arange(len(mjd)), np.where(np.diff(mjd) > 30)[0] + 1)
    med = np.array([np.median(mag[i]) for i in g if len(i) >= 4])
    if len(med) < 3:
        return None, len(med)
    f = 10 ** (-0.4 * (med - np.median(med)))
    return float((f.max() - f.min()) / np.median(f)), len(med)

def run(target, ra, dec, w2):
    c = controls(ra, dec, w2)
    pos = pd.concat([pd.DataFrame({'id': ['TARGET'], 'ra': [ra], 'dec': [dec]}),
                     pd.DataFrame({'id': c.designation.values, 'ra': c.ra.values, 'dec': c.dec.values})])
    lc = lightcurves(pos)
    lc.to_csv(f'{OUT}/{target}_lc.csv', index=False)
    res = {'target': target, 'n_controls': int(len(c))}
    for b in ['w1', 'w2']:
        s, nv = stat(lc[lc.id == 'TARGET'], b)
        cs = [stat(lc[lc.id == i], b)[0] for i in c.designation]
        cs = np.array([x for x in cs if x is not None])
        thr = float(np.percentile(cs, 99)) if len(cs) >= 100 else (float(cs.max()) if len(cs) else None)
        res[b] = {'ptp': s, 'n_visits': nv, 'controls_n': int(len(cs)),
                  'controls_median': float(np.median(cs)) if len(cs) else None, 'threshold': thr,
                  'percentile': float((cs < s).mean() * 100) if (s is not None and len(cs)) else None,
                  'variable': (None if (s is None or thr is None) else bool(s > thr))}
    return res

if __name__ == '__main__':
    T = pd.read_csv(f'{ROOT}/out/targets.csv', dtype={'gaia_dr3_id': str})
    sel = sys.argv[1].split(',') if len(sys.argv) > 1 else None
    for _, r in T.iterrows():
        if sel and not any(r.target.startswith(s) for s in sel):
            continue
        p = f'{OUT}/{r.target}.json'
        if os.path.exists(p):
            continue
        cj = f'{ROOT}/out/cache/{r.target}.json'
        if not os.path.exists(cj):
            continue
        B = json.load(open(cj))
        ir = B.get('ir')
        if not ir or ir.get('w2mpro') is None:
            json.dump({'target': r.target, 'status': 'N/A (no IR source)'}, open(p, 'w')); continue
        t0 = time.time()
        try:
            res = run(r.target, ir['ra'], ir['dec'], float(ir['w2mpro']))
        except Exception as e:
            res = {'target': r.target, 'status': 'UNVERIFIED', 'err': str(e)[:200]}
        json.dump(res, open(p, 'w'), indent=1)
        print(r.target, round(time.time() - t0), json.dumps({k: res.get(k) for k in ['w1', 'w2', 'status']})[:400], flush=True)
