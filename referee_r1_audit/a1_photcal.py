# Referee: independent photosphere calibration (own sample via random_index, not source_id-ordered)
import pyvo, numpy as np, pandas as pd
from astropy.table import Table
S=pyvo.dal.TAPService('https://gea.esac.esa.int/tap-server/tap')
q="""SELECT TOP 12000 g.source_id,g.bp_rp,g.parallax,o.designation
FROM gaiadr3.gaia_source g JOIN gaiadr3.allwise_best_neighbour b ON b.source_id=g.source_id
JOIN gaiadr1.allwise_original_valid o ON o.allwise_oid=b.allwise_oid
WHERE g.parallax>10 AND g.parallax_over_error>20 AND g.random_index<60000000 AND g.bp_rp IS NOT NULL AND b.number_of_neighbours=1 AND b.number_of_mates=0"""
t=S.run_async(q,timeout=900).to_table().to_pandas(); print(len(t))
t['designation']=[x.decode() if isinstance(x,bytes) else str(x) for x in t.designation]; t['designation']=t.designation.str.strip(); t.to_csv('_referee_audit/a1_gaia.csv',index=False)
I=pyvo.dal.TAPService('https://irsa.ipac.caltech.edu/TAP')
out=[]
for i in range(0,len(t),3000):
    sub=t.iloc[i:i+3000]
    up=Table({'k':np.arange(len(sub),dtype=np.int32),'d':np.array([x for x in sub.designation],dtype='S24')})
    r=I.run_sync("""SELECT u.k,a.designation,a.w1mpro,a.w2mpro,a.w3mpro,a.w3sigmpro,a.w3snr,a.w4mpro,a.w4sigmpro,a.w4snr,a.cc_flags,a.ext_flg,a.ph_qual,a.nb,a.k_m_2mass,a.k_msig_2mass FROM allwise_p3as_psd a, TAP_UPLOAD.u u WHERE a.designation=u.d""",uploads={'u':up},maxrec=100000)
    r=r.to_table().to_pandas(); r['source_id']=sub.source_id.values[r.k.values]; r['bp_rp']=sub.bp_rp.values[r.k.values]; out.append(r)
d=pd.concat(out); d.to_csv('_referee_audit/a1_sample.csv',index=False); print(len(d)); print(d.head())
