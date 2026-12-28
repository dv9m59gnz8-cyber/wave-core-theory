"""Design consequences computed from t1.csv: readers needed, and what is gained by correcting for the reader."""
import pandas as pd,numpy as np,math
t=pd.read_csv('t1.csv'); m,r,e=t.message,t.reader,t.rest
t['one_reader']=m; t['three']=m/(m+(r+e)/3); t['n80']=np.ceil(4*(1-m)/m); t['n90']=np.ceil(9*(1-m)/m)
t['n80_corrected']=np.ceil(4*e/m)   # reader tendency removed
t.to_csv('t6.csv',index=False); print(t.round(3).to_string())
