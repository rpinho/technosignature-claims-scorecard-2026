"""EXPLORATORY, POST HOC: per-claim columns that are NOT part of the frozen verdict.
- tractor_chi_w3/w4: excess chi of the star's own Tractor forced-photometry flux vs the photosphere prediction (B2 internals)
- resid_frac: r-band residual flux in a 1.6-7" annulus / star flux (06_residual_check.py); C3 plain stars give the null
- residual_class: visual class of the Legacy residual image (out/residual_visual.csv, by eye, one inspector)
- neowise W1/W2 variability (B5, informational in the frozen battery)"""
import json, os, numpy as np, pandas as pd
s = pd.read_csv('out/scorecard.csv'); r = pd.read_csv('out/residual_check.csv'); v = pd.read_csv('out/residual_visual.csv')
r['resid_frac'] = r.ann_flux_nmgy / 10 ** ((22.5 - r.G) / 2.5)
rows = []
for t in s.target:
    B = json.load(open(f'out/cache/{t}.json')); b2 = B.get('B2') or {}
    d = {'target': t}
    for b in ['w3', 'w4']:
        x = b2.get(b) or {}; d[f'tractor_chi_{b}'] = x.get('star_chi'); d[f'tractor_fstar_{b}'] = x.get('f_star')
    p = f'out/neowise/{t}.json'
    if os.path.exists(p):
        N = json.load(open(p))
        for b in ['w1', 'w2']:
            x = N.get(b) or {}; d[f'neowise_{b}_var'] = x.get('variable'); d[f'neowise_{b}_pct'] = x.get('percentile')
        d['neowise_status'] = N.get('status')
    else:
        d['neowise_status'] = 'not run'
    rows.append(d)
P = s[['target', 'role', 'tier', 'verdict']].merge(pd.DataFrame(rows), on='target').merge(r[['target', 'resid_frac', 'pos_frac']], on='target', how='left').merge(v, on='target', how='left')
P.to_csv('out/posthoc.csv', index=False)
print('C3 resid_frac max', r[r.role == 'C3'].resid_frac.max())
pd.set_option('display.width', 250)
print(P[P.role.isin(['claim', 'C1'])].drop(columns=['note']).round(3).to_string())
