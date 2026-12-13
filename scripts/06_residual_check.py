"""EXPLORATORY, POST HOC (not in the frozen battery): Legacy DR10 residual-image check for background sources hidden
under the star (the blind spot exposed by the Lehmann case). Downloads the grz residual cutout (Tractor model
subtracted), sums r-band (or i/z if r absent) residual flux in a 1.6-7" annulus, and reports flux, S/N and the
positive/negative balance. Run on claims, C1 and the C3 plain stars (null distribution)."""
import os, sys, json, math, urllib.request, warnings
warnings.filterwarnings('ignore')
import numpy as np, pandas as pd
from astropy.io import fits
ROOT = os.environ.get('TS_ROOT', '.')
OUT = f'{ROOT}/out/residual'; os.makedirs(OUT, exist_ok=True)
T = pd.read_csv(f'{ROOT}/out/targets.csv', dtype={'gaia_dr3_id': str})
PIX = 0.262; N = 80
def get(ra, dec, layer, ext):
    p = f'{OUT}/{ra:.5f}_{dec:.5f}_{layer}.{ext}'
    if not os.path.exists(p):
        u = (f'https://www.legacysurvey.org/viewer/{"fits" if ext=="fits" else "jpeg"}-cutout?ra={ra}&dec={dec}&layer={layer}'
             f'&pixscale={PIX}&size={N}' + ('&bands=griz' if ext == 'fits' else ''))
        urllib.request.urlretrieve(u, p)
    return p
rows = []
for _, t in T.iterrows():
    if t.role not in ('claim', 'C1', 'C3') or not np.isfinite(t.ra):
        continue
    ra, dec = float(t.ra), float(t.dec)
    res = {'target': t.target, 'role': t.role, 'G': t.phot_g_mean_mag}
    for layer in ['ls-dr10', 'ls-dr9-north']:
        try:
            p = get(ra, dec, layer + '-resid', 'fits')
            d = fits.getdata(p)
            if d is None or not np.isfinite(d).any() or np.nanmax(np.abs(d)) == 0:
                continue
            bands = ['g', 'r', 'i', 'z'] if d.shape[0] == 4 else ['g', 'r', 'z']
            yy, xx = np.mgrid[:N, :N]; rr = np.hypot(xx - (N - 1) / 2, yy - (N - 1) / 2) * PIX
            ann = (rr > 1.6) & (rr < 7.0); bg = rr > 9.0
            for b in ['r', 'i', 'z', 'g']:
                if b not in bands: continue
                im = d[bands.index(b)]
                if not np.isfinite(im[ann]).any() or np.nanstd(im[bg]) == 0: continue
                mu = np.nanmedian(im[bg]); sd = 1.4826 * np.nanmedian(np.abs(im[bg] - mu))
                a = im[ann] - mu
                f = float(np.nansum(a)); e = float(sd * math.sqrt(ann.sum()))
                res.update(layer=layer, band=b, ann_flux_nmgy=f, ann_snr=f / e if e > 0 else None,
                           ann_mag=(22.5 - 2.5 * math.log10(f)) if f > 0 else None,
                           pos_frac=float(np.nansum(a[a > 0]) / np.nansum(np.abs(a))) if np.nansum(np.abs(a)) > 0 else None)
                break
            get(ra, dec, layer + '-resid', 'jpg'); get(ra, dec, layer, 'jpg')
            break
        except Exception as ex:
            res['err'] = str(ex)[:100]
    rows.append(res); print(res, flush=True)
pd.DataFrame(rows).to_csv(f'{ROOT}/out/residual_check.csv', index=False)
