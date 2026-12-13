import pandas as pd, json, glob
b=pd.read_csv('out/b2_radius_sensitivity.csv'); print(b.columns.tolist())
print(b.target.str[:2].value_counts().to_dict())
c3=b[b.target.str.startswith('C3')]
for c in b.columns:
    if 'w3' in c.lower() or 'n_' in c.lower() or 'rad' in c.lower(): print(c, c3[c].head(3).tolist())
for f in sorted(glob.glob('out/neowise/C4*.json'))+['out/neowise/ELG-1.json','out/neowise/Hestia-2.json','out/neowise/CoRoT-102631100.json','out/neowise/ELG-4.json','out/neowise/Hestia-1.json','out/neowise/C1-V488_Per.json']:
    try: d=json.load(open(f)); print(f,{k:(v if not isinstance(v,(list,dict)) else '...') for k,v in d.items()})
    except Exception as e: print(f,e)
