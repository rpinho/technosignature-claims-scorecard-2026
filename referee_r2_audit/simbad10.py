import pandas as pd, requests, io, sys
T=pd.read_csv('out/targets.csv',dtype={'gaia_dr3_id':str})
T=T[T.role=='claim']
url='https://simbad.cfa.harvard.edu/simbad/sim-tap/sync'
out=[]
for _,t in T.iterrows():
    q=f"SELECT main_id,otype,ra,dec,DISTANCE(POINT('ICRS',ra,dec),POINT('ICRS',{t.ra},{t.dec}))*3600 AS d FROM basic WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{t.ra},{t.dec},{10/3600}))=1"
    try:
        r=requests.post(url,data={'request':'doQuery','lang':'adql','format':'csv','query':q},timeout=60)
        df=pd.read_csv(io.StringIO(r.text)) if r.ok else None
    except Exception as e: df=None; print(t.target,'ERR',e)
    if df is not None:
        df['target']=t.target; out.append(df)
        print(t.target, [(a,b,round(c,1)) for a,b,c in zip(df.main_id,df.otype,df.d)])
