# Referee: does B2-SECURE-BLEND change if the 12" radius is widened (W3 FWHM 6.5", AllWISE profile-fit aperture ~ 3 FWHM)?
import sys, json, math, numpy as np
sys.path.insert(0,'_referee_audit')
from a2_tractor import sources
import pandas as pd
T=pd.read_csv('out/targets.csv',dtype={'gaia_dr3_id':str}).set_index('target')
for n in ['ELG-1','ELG-4','Hephaistos-C','Hephaistos-E','Hestia-2','Lehmann-1376763865657488512','chief-1','chief-2','chief-3']:
    t=T.loc[n]; R=json.load(open(f'out/cache/{n}.json')); b2=R['B2']; ph=(b2.get('w3') or {}).get('phot_nmgy')
    S,s=sources(float(t.ra),float(t.dec),rad=25)
    if S is None: print(n,'no cov'); continue
    out=[]
    for r,sp in zip(S,s):
        iv=r['flux_ivar_w3']; sn=r['flux_w3']*math.sqrt(iv) if iv>0 else 0
        if sp>11.5 and sn>=3 and r['flux_w3']>0.3*(ph or 1): out.append((round(float(sp),1),round(float(r['flux_w3'])),round(sn,1)))
    print(n,'star phot W3 nmgy',None if ph is None else round(ph),'| bright W3 neighbours 11.5-25":',out)
