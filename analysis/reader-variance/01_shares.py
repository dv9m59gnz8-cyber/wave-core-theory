from core import *; from reml import *; import time
d=load(); u=d[d.unclear==0]; m=u.id.astype('category').cat.codes.values; r=u.rater_id.astype('category').cat.codes.values
t=time.time(); c=Crossed(m,r); print('prep',time.time()-t)
g=np.random.default_rng(0); y=np.sqrt(.3)*g.normal(size=c.M)[m]+np.sqrt(.1)*g.normal(size=c.R)[r]+np.sqrt(.6)*g.normal(size=len(m)); t=time.time(); print('sim',c.fit(y).round(3),time.time()-t)
rows=[]
for k in ['val','pos','neg','amb']+EMO:
    v=c.fit(u[k]); rows.append((k,u[k].mean(),*(v/v.sum()),c.u.std())); 
T=pd.DataFrame(rows,columns=['k','rate','message','reader','rest','sd_reader']); T.to_csv('t1.csv',index=False); print(T.round(3).to_string())
