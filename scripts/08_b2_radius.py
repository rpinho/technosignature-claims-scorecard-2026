"""EXPLORATORY, POST HOC (referee finding 2): B2-SECURE-BLEND sensitivity to the frozen 12" radius.
For every target with a Tractor star match, re-read the brick and ask, at R = 12, 15, 20, 25":
  (a) frozen-style test: star |chi_w3| < 3 and another source within R has W3 S/N >= 3;
  (b) stricter test: star |chi_w3| < 3 and another source within R has W3 flux >= 50% of the AllWISE excess
      (AllWISE W3 flux - photosphere), i.e. it could carry the excess.
C3 plain stars give the chance rate of (a)/(b) firing on an unrelated field (B0 aside)."""
import json, math, os, sys
import numpy as np, pandas as pd
from astropy.io import fits
from astropy.coordinates import SkyCoord
import astropy.units as u
sys.path.insert(0, 'scripts')
import battery as B
T = pd.read_csv('out/targets.csv', dtype={'gaia_dr3_id': str})
rows = []
for _, t in T.iterrows():
    cj = f'out/cache/{t.target}.json'
    if not os.path.exists(cj): continue
    C = json.load(open(cj)); b2 = C.get('B2') or {}; b0 = C.get('B0') or {}
    if b2.get('status') != 'OK' or not b2.get('w3') or not C.get('ir'): continue
    st = b2['star']; chi = b2['w3']['star_chi']; phn = b2['w3']['phot_nmgy']
    aw = 10 ** (-0.4 * (float(C['ir']['w3mpro']) + B.VEGA2AB['w3'] - 22.5))
    exc = aw - phn
    p, rel = B.tractor_file(float(t.ra), float(t.dec))
    d = fits.getdata(p)
    s = SkyCoord(d['ra'] * u.deg, d['dec'] * u.deg).separation(SkyCoord(float(t.ra) * u.deg, float(t.dec) * u.deg)).arcsec
    iv = d['flux_ivar_w3']; f = d['flux_w3']; snr = np.where(iv > 0, f * np.sqrt(np.clip(iv, 0, None)), 0)
    notstar = ~((np.abs(s - st['sep']) < 0.05) & (np.abs(f - st['flux_w3']) < 1e-3 * max(1, abs(st['flux_w3']))))
    r = {'target': t.target, 'role': t.role, 'star_chi_w3': round(chi, 2), 'allwise_excess_nmgy': round(exc, 1)}
    for R in [12, 15, 20, 25]:
        m = notstar & (s < R)
        r[f'a_{R}'] = bool(abs(chi) < 3 and (snr[m] >= 3).any())
        r[f'b_{R}'] = bool(abs(chi) < 3 and exc > 0 and (f[m] >= 0.5 * exc).any() and (snr[m] >= 3).any())
        k = m & (snr >= 3)
        if k.any():
            j = np.argmax(np.where(k, f, -np.inf)); r[f'max_{R}'] = f'{s[j]:.1f}" W3={f[j]:.0f} S/N={snr[j]:.1f}'
    rows.append(r)
D = pd.DataFrame(rows); D.to_csv('out/b2_radius_sensitivity.csv', index=False)
pd.set_option('display.width', 250); pd.set_option('display.max_colwidth', 40)
print(D[D.role == 'claim'].to_string())
c3 = D[D.role == 'C3']
print('C3 n', len(c3), {c: int(c3[c].sum()) for c in D.columns if c[:2] in ('a_', 'b_')})
