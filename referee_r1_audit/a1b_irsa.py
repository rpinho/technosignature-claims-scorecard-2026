import pyvo, numpy as np, pandas as pd
from astropy.table import Table
t=pd.read_csv('_referee_audit/a1_gaia.csv'); t['designation']=t.designation.astype(str).str.strip()
I=pyvo.dal.TAPService('https://irsa.ipac.caltech.edu/TAP'); out=[]
for i in range(0,len(t),2000):
    sub=t.iloc[i:i+2000].reset_index(drop=True)
    up=Table({'k':np.arange(len(sub),dtype=np.int32),'d':np.array(['J'+x.lstrip('J') for x in sub.designation],dtype='S24')})
    try:
        r=I.run_sync("SELECT u.k,a.designation,a.w1mpro,a.w2mpro,a.w3mpro,a.w3sigmpro,a.w3snr,a.w4mpro,a.w4sigmpro,a.w4snr,a.cc_flags,a.ext_flg,a.ph_qual,a.nb,a.k_m_2mass,a.k_msig_2mass FROM allwise_p3as_psd a, TAP_UPLOAD.u u WHERE a.designation=u.d",uploads={'u':up},maxrec=100000).to_table().to_pandas()
    except Exception as e: print('fail',i,str(e)[:200]); continue
    r['bp_rp']=sub.bp_rp.values[r.k.values]; out.append(r); print(i,len(r),flush=True)
pd.concat(out).to_csv('_referee_audit/a1_sample.csv',index=False)
