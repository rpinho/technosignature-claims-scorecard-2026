# Referee: fresh SIMBAD (10") / NED (10") / radio (VizieR CfA, 30") for UNEXPLAINED + SECURE targets, no 3"/1.5" truncation
import pandas as pd, numpy as np, pyvo, math, warnings; warnings.filterwarnings('ignore')
import astropy.units as u
from astropy.coordinates import SkyCoord
from astroquery.vizier import Vizier
from astroquery.ipac.ned import Ned
T=pd.read_csv('out/targets.csv',dtype={'gaia_dr3_id':str}).set_index('target')
names=['ELG-1','ELG-4','Hephaistos-C','Hephaistos-E','Hestia-2','Lehmann-1376763865657488512','chief-1','chief-2','chief-3','chief-4','Hephaistos-A','Hephaistos-B']
S=pyvo.dal.TAPService('https://simbad.cfa.harvard.edu/simbad/sim-tap')
V=Vizier(row_limit=50,columns=['**','_RAJ2000','_DEJ2000']); V.VIZIER_SERVER='vizier.cfa.harvard.edu'
RAD={'FIRST':'VIII/92/first14','NVSS':'VIII/65/nvss','VLASS':'J/ApJS/255/30/comp','LoTSS':'J/A+A/659/A1/catalog','RACS-low':'J/other/PASA/38.58'}
for n in names:
    t=T.loc[n]; ra,de=float(t.ra),float(t.dec); print('==',n,ra,de)
    r=S.search(f"SELECT main_id,otype,ra,dec FROM basic WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{ra},{de},{10/3600}))=1").to_table()
    c0=SkyCoord(ra*u.deg,de*u.deg)
    print(' SIMBAD10:',[(str(x['main_id']),str(x['otype']),round(c0.separation(SkyCoord(x['ra']*u.deg,x['dec']*u.deg)).arcsec,1)) for x in r])
    try:
        q=Ned.query_region(c0,radius=15*u.arcsec); print(' NED15:',[(str(x['Object Name']),str(x['Type']),str(x['Redshift']) ,round(float(x['Separation'])*60,1)) for x in q][:8])
    except Exception as e: print(' NED',str(e)[:60])
    for k,c in RAD.items():
        try:
            q=V.query_region(c0,radius=40*u.arcsec,catalog=c)
            if len(q): print(' ',k,[round(c0.separation(SkyCoord(x['_RAJ2000']*u.deg,x['_DEJ2000']*u.deg)).arcsec,1) for x in q[0]])
        except Exception as e: print(' ',k,'ERR',str(e)[:50])
