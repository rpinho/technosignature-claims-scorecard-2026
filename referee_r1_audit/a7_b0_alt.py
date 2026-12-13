# Referee: alternative B0 from the authors' cached AllWISE/2MASS values: (i) W1-anchored photosphere, (ii) Ks error propagated, (iii) combined W3+W4 chi
import json, math, numpy as np, pandas as pd
P=pd.read_csv('out/photcal.csv'); x=(P.bp_rp_lo+P.bp_rp_hi)/2
T=pd.read_csv('out/targets.csv',dtype={'gaia_dr3_id':str}).set_index('target')
F0={'w3':31.674,'w4':8.363}
def col(b,k): Q=P.dropna(subset=[k]); return float(np.interp(b,(Q.bp_rp_lo+Q.bp_rp_hi)/2,Q[k]))
rows=[]
for n in ['Hephaistos-%s'%c for c in 'ABCDEFGHIJ']+['chief-4','chief-1','chief-3','Hestia-1']:
    R=json.load(open(f'out/cache/{n}.json')); ir=R['ir']; tm=R['tmass']; bprp=float(T.loc[n,'bp_rp'])
    d={'target':n,'bp_rp':round(bprp,2)}
    for b in ['w3','w4']:
        m,sg=ir[f'{b}mpro'],ir[f'{b}sigmpro']; fo=F0[b]*10**(-0.4*m); so=fo*sg*math.log(10)/2.5
        for lab,mag,emag in [('Ks',tm['k_m']-col(bprp,'ks'+b),tm['k_msigcom']),('W1',ir['w1mpro']-col(bprp,'w1'+b),ir['w1sigmpro'])]:
            fp=F0[b]*10**(-0.4*mag); sp=fp*(emag or 0)*math.log(10)/2.5
            d[f'chi_{b}_{lab}']=round((fo-fp)/math.sqrt(so**2+sp**2+(0.05*fp)**2),1)
    d['w3snr']=ir['w3snr']; d['w4snr']=ir['w4snr']; d['phq']=ir['ph_qual']
    d['chi_comb_Ks']=round(math.sqrt(max(d['chi_w3_Ks'],0)**2+max(d['chi_w4_Ks'],0)**2),1)
    rows.append(d)
print(pd.DataFrame(rows).to_string(index=False))
