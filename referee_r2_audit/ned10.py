import pandas as pd, sys, warnings
warnings.filterwarnings('ignore')
from astroquery.ipac.ned import Ned
from astropy.coordinates import SkyCoord
import astropy.units as u
T=pd.read_csv('out/targets.csv').set_index('target')
for n in sys.argv[1:]:
    t=T.loc[n]
    try:
        r=Ned.query_region(SkyCoord(t.ra*u.deg,t.dec*u.deg),radius=12*u.arcsec)
        print('==',n)
        for x in r: print('  ',x['Object Name'],'|',x['Phys Type'],'| z=',x['Redshift (z)'],'|',round(float(x['Separation']),1) if x['Separation'] is not None else '')
    except Exception as e: print(n,'ERR',str(e)[:100])
