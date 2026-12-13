# Referee: fresh Gaia DR3 + AllWISE + 2MASS for all claim targets (own queries, positions propagated by me)
import pyvo, numpy as np, pandas as pd, math, json
import astropy.units as u
from astropy.coordinates import SkyCoord
from astroquery.ipac.irsa import Irsa
T=pd.read_csv('out/targets.csv',dtype={'gaia_dr3_id':str}); T=T[T.role.isin(['claim','C1'])&T.gaia_dr3_id.notna()]
G=pyvo.dal.TAPService('https://gea.esac.esa.int/tap-server/tap')
ids=','.join(T.gaia_dr3_id.astype(str))
g=G.run_async(f"SELECT source_id,ra,dec,pmra,pmdec,parallax,phot_g_mean_mag,bp_rp,ruwe,ipd_frac_multi_peak,ipd_frac_odd_win FROM gaiadr3.gaia_source WHERE source_id IN ({ids})",timeout=600).to_table().to_pandas()
g.to_csv('_referee_audit/a3_gaia.csv',index=False); print(len(g))
rows=[]
for _,r in g.iterrows():
    ra=r.ra+r.pmra*(2010.56-2016.0)/3.6e6/math.cos(math.radians(r.dec)); de=r.dec+r.pmdec*(2010.56-2016.0)/3.6e6
    w=Irsa.query_region(SkyCoord(ra*u.deg,de*u.deg),catalog='allwise_p3as_psd',spatial='Cone',radius=6*u.arcsec).to_pandas()
    if len(w)==0: rows.append(dict(source_id=r.source_id)); continue
    c=SkyCoord(w.ra.values*u.deg,w.dec.values*u.deg); w['sep']=c.separation(SkyCoord(ra*u.deg,de*u.deg)).arcsec
    w=w.sort_values('sep').iloc[0]
    # 2MASS at epoch 2000
    ra0=r.ra+r.pmra*(2000-2016.0)/3.6e6/math.cos(math.radians(r.dec)); de0=r.dec+r.pmdec*(2000-2016.0)/3.6e6
    tm=Irsa.query_region(SkyCoord(ra0*u.deg,de0*u.deg),catalog='fp_psc',spatial='Cone',radius=3*u.arcsec).to_pandas()
    k=float(tm.k_m.iloc[0]) if len(tm) else np.nan; ke=float(tm.k_msigcom.iloc[0]) if len(tm) else np.nan
    rows.append(dict(source_id=r.source_id,sep=w.sep,w1=w.w1mpro,w2=w.w2mpro,w3=w.w3mpro,w3e=w.w3sigmpro,w3snr=w.w3snr,w4=w.w4mpro,w4e=w.w4sigmpro,w4snr=w.w4snr,cc=w.cc_flags,ext=w.ext_flg,phq=w.ph_qual,nb=w.nb,k=k,ke=ke,ks_allwise_2mass=w.k_m_2mass))
A=pd.DataFrame(rows); out=g.merge(A,on='source_id'); out=out.merge(T[['target','gaia_dr3_id']].assign(source_id=T.gaia_dr3_id.astype('int64')),on='source_id')
out.to_csv('_referee_audit/a3_fresh.csv',index=False); print(out[['target','sep','w3','w3snr','w4','w4snr','cc','ph' if 'ph' in out else 'phq','nb','k']].to_string())
