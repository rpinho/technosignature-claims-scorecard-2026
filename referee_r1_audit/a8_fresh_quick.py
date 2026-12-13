# Referee: fresh AllWISE cone (IRSA) per target at the Gaia-PM-propagated position (2010.56), compared with the authors' cached AllWISE row
import json, math, warnings; warnings.filterwarnings('ignore')
import pandas as pd, numpy as np, astropy.units as u
from astropy.coordinates import SkyCoord
from astroquery.ipac.irsa import Irsa
T=pd.read_csv('out/targets.csv',dtype={'gaia_dr3_id':str}).set_index('target')
G=pd.read_csv('_referee_audit/a3_gaia.csv').set_index('source_id')
names=['ELG-1','ELG-4','ELG-5','Hephaistos-A','Hephaistos-B','Hephaistos-C','Hephaistos-D','Hephaistos-E','Hephaistos-F','Hephaistos-G','Hephaistos-H','Hephaistos-I','Hephaistos-J','Hestia-1','Hestia-2','Lehmann-1376763865657488512','chief-1','chief-2','chief-3','chief-4','CoRoT-102631100']
for n in names:
    t=T.loc[n]; 
    try: g=G.loc[int(t.gaia_dr3_id)]
    except Exception: print(n,'no fresh gaia'); continue
    ra=g.ra+g.pmra*(2010.56-2016)/3.6e6/math.cos(math.radians(g.dec)); de=g.dec+g.pmdec*(2010.56-2016)/3.6e6
    w=Irsa.query_region(SkyCoord(ra*u.deg,de*u.deg),catalog='allwise_p3as_psd',spatial='Cone',radius=6*u.arcsec).to_pandas()
    c=SkyCoord(w.ra.values*u.deg,w.dec.values*u.deg); w['sep']=c.separation(SkyCoord(ra*u.deg,de*u.deg)).arcsec; w=w.sort_values('sep').iloc[0]
    R=json.load(open(f'out/cache/{n}.json')); ir=R['ir']
    print(f"{n:28s} gaiaPM fresh=({g.pmra:.1f},{g.pmdec:.1f}) cache=({t.pmra:.1f},{t.pmdec:.1f}) RUWE {g.ruwe:.2f} | fresh {w.designation} sep {w.sep:.2f} W3 {w.w3mpro:.3f} W4 {w.w4mpro:.3f} cc {w.cc_flags} | cache {ir['designation']} W3 {ir['w3mpro']:.3f} W4 {ir['w4mpro']:.3f}",flush=True)
