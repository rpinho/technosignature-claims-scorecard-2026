# Referee: independent B2 re-derivation from raw Tractor brick files (own code; downloads into _referee_audit/bricks_raw/)
import os, sys, math, urllib.request, numpy as np, pandas as pd
from astropy.io import fits
from astropy.coordinates import SkyCoord
import astropy.units as u
D='_referee_audit/bricks_raw'; os.makedirs(D,exist_ok=True)
def brick(ra,dec):
    p=f'{D}/survey-bricks.fits.gz'
    if not os.path.exists(p): urllib.request.urlretrieve('https://portal.nersc.gov/cfs/cosmo/data/legacysurvey/dr10/survey-bricks.fits.gz',p)
    B=fits.getdata(p); m=(B['RA1']<=ra)&(ra<B['RA2'])&(B['DEC1']<=dec)&(dec<B['DEC2']); return B['BRICKNAME'][m][0]
def load(ra,dec):
    n=brick(ra,dec)
    for rel,reg in [('dr10','south'),('dr9','north')]:
        f=f'{D}/{rel}-{reg}-{n}.fits'
        if not (os.path.exists(f) and os.path.getsize(f)>1000):
            try: urllib.request.urlretrieve(f'https://portal.nersc.gov/cfs/cosmo/data/legacysurvey/{rel}/{reg}/tractor/{n[:3]}/tractor-{n}.fits',f)
            except Exception: 
                if os.path.exists(f): os.remove(f)
                continue
        return fits.getdata(f),f
    return None,None
def sources(ra,dec,rad=14):
    d,f=load(ra,dec)
    if d is None: return None,None
    s=SkyCoord(d['ra']*u.deg,d['dec']*u.deg).separation(SkyCoord(ra*u.deg,dec*u.deg)).arcsec
    m=s<rad; return d[m],s[m]
if __name__=='__main__':
    T=pd.read_csv('out/targets.csv',dtype={'gaia_dr3_id':str}).set_index('target')
    for name in sys.argv[1:]:
        t=T.loc[name]; S,s=sources(float(t.ra),float(t.dec))
        print('==',name,'ra,dec',round(t.ra,5),round(t.dec,5),'G',round(t.phot_g_mean_mag,2))
        if S is None: print(' no coverage'); continue
        for r,sp in sorted(zip(S,s),key=lambda x:x[1]):
            ty=r['type'].strip() if isinstance(r['type'],str) else r['type'].decode().strip()
            sn=lambda b: (r[f'flux_{b}']*math.sqrt(r[f'flux_ivar_{b}'])) if r[f'flux_ivar_{b}']>0 else 0
            print(f" {ty:4s} sep={sp:5.2f} r={22.5-2.5*math.log10(max(r['flux_r'],1e-3)):5.2f} ref_id={r['ref_id']:>20d} W1={r['flux_w1']:9.1f} W2={r['flux_w2']:9.1f} W3={r['flux_w3']:9.1f}(S/N {sn('w3'):5.1f}) W4={r['flux_w4']:9.1f}(S/N {sn('w4'):5.1f}) shape_r={r['shape_r']:.2f}")
