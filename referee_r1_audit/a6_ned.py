import warnings; warnings.filterwarnings('ignore')
import pandas as pd, astropy.units as u
from astropy.coordinates import SkyCoord
from astroquery.ipac.ned import Ned
T=pd.read_csv('out/targets.csv',dtype={'gaia_dr3_id':str}).set_index('target')
for n in ['ELG-1','ELG-4','Hephaistos-C','Hephaistos-E','Hestia-2','Lehmann-1376763865657488512','chief-1','chief-2','chief-3','chief-4']:
    t=T.loc[n]
    try:
        q=Ned.query_region(SkyCoord(float(t.ra)*u.deg,float(t.dec)*u.deg),radius=20*u.arcsec)
        cols=[c for c in q.colnames if c in ('Object Name','Phys Type','Type','Redshift (z)','Redshift','Separation')]
        print(n,len(q)); print(q[cols].to_pandas().head(8).to_string(index=False))
    except Exception as e: print(n,'ERR',str(e)[:80])
