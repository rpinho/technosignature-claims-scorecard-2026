"""Frozen photosphere table: median Ks-W3 and Ks-W4 (and W1-W3, W1-W4) of Gaia DR3 stars within 100 pc
with AllWISE W3 S/N>=10, in 0.25-mag bins of BP-RP. Robust spread (1.4826 MAD) is saved too."""
import sys, warnings
warnings.filterwarnings('ignore')
import numpy as np, pandas as pd
from astroquery.gaia import Gaia
ROOT = sys.argv[1] if len(sys.argv) > 1 else '.'
q = """SELECT g.source_id, g.bp_rp, g.phot_g_mean_mag, t.ks_m, t.ks_msigcom, a.w1mpro, a.w3mpro, a.w3mpro_error,
 a.w4mpro, a.w4mpro_error, a.cc_flags, a.ext_flag, a.ph_qual
FROM gaiadr3.gaia_source AS g
JOIN gaiadr3.allwise_best_neighbour AS x ON x.source_id=g.source_id
JOIN gaiadr1.allwise_original_valid AS a ON a.allwise_oid=x.allwise_oid
JOIN gaiadr3.tmass_psc_xsc_best_neighbour AS tx ON tx.source_id=g.source_id
JOIN gaiadr1.tmass_original_valid AS t ON t.tmass_oid=tx.original_psc_source_id
WHERE g.parallax>10 AND g.parallax_over_error>10 AND g.ruwe<1.4 AND a.w3mpro_error<0.1086
AND g.bp_rp IS NOT NULL"""
try:
    df = Gaia.launch_job_async(q).get_results().to_pandas()
except Exception as e:
    # tmass_original_valid key name differs; fall back to designation join
    print('join fallback', e)
    q2 = q.replace("JOIN gaiadr1.tmass_original_valid AS t ON t.tmass_oid=tx.original_psc_source_id",
                   "JOIN gaiadr1.tmass_original_valid AS t ON t.designation=tx.original_ext_source_id")
    df = Gaia.launch_job_async(q2).get_results().to_pandas()
print('stars', len(df))
df = df[(df['ext_flag'] == 0) & df['cc_flags'].astype(str).str[2:4].eq('00')]
print('after cc/ext', len(df))
df['ksw3'] = df.ks_m - df.w3mpro; df['ksw4'] = df.ks_m - df.w4mpro
df['w1w3'] = df.w1mpro - df.w3mpro; df['w1w4'] = df.w1mpro - df.w4mpro
edges = np.arange(0.0, 4.75, 0.25)
rows = []
for lo, hi in zip(edges[:-1], edges[1:]):
    s = df[(df.bp_rp >= lo) & (df.bp_rp < hi)]
    if len(s) < 20:
        continue
    r = dict(bp_rp_lo=lo, bp_rp_hi=hi, n=len(s))
    for k in ['ksw3', 'ksw4', 'w1w3', 'w1w4']:
        v = s[k].dropna()
        if k.endswith('4'):
            v = s.loc[s.w4mpro_error < 0.2, k].dropna()   # W4 only from W4 S/N>=5 stars
        r[k] = float(np.median(v)) if len(v) >= 10 else np.nan
        r[k + '_sd'] = float(1.4826 * np.median(np.abs(v - np.median(v)))) if len(v) >= 10 else np.nan
        r[k + '_n'] = len(v)
    rows.append(r)
P = pd.DataFrame(rows)
P.to_csv(f'{ROOT}/out/photcal.csv', index=False)
print(P.to_string())
