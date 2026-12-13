import pandas as pd
pd.set_option('display.width',250,'display.max_columns',50,'display.max_rows',200,'display.max_colwidth',50)
s=pd.read_csv('out/scorecard.csv'); print(s.columns.tolist()); print(s.shape)
p=pd.read_csv('out/posthoc.csv'); print(p.columns.tolist()); print(p.to_string())
