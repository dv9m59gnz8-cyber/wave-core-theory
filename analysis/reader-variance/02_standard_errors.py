"""Standard errors for the variance shares: delete-one-reader jackknife and delete-a-group-of-messages jackknife (40 groups).
Resampling readers with replacement is not used: a reader drawn twice supplies identical ratings of the same message and inflates agreement."""
from core import *; from reml import *; import time
d=load(); u=d[d.unclear==0]; m=u.id.astype('category').cat.codes.values; r=u.rater_id.astype('category').cat.codes.values; K=['val','pos','neg','amb']+EMO; Y=u[K].values.astype(float)
def shares(ix):
    c=Crossed(np.unique(m[ix],return_inverse=True)[1],np.unique(r[ix],return_inverse=True)[1]); o=[]
    for a in range(len(K)): v=c.fit(Y[ix,a]); o.append(v/v.sum())
    return np.array(o)
full=shares(np.arange(len(m))); g=np.random.default_rng(1).integers(0,40,m.max()+1); t=time.time()
Jr=np.array([shares(np.where(r!=j)[0]) for j in range(r.max()+1)]); print(time.time()-t,flush=True); Jm=np.array([shares(np.where(g[m]!=j)[0]) for j in range(40)])
v=lambda J:(len(J)-1)/len(J)*((J-J.mean(0))**2).sum(0); se=np.sqrt(v(Jr)+v(Jm)); np.savez('jack.npz',Jr=Jr,Jm=Jm)
o=pd.DataFrame(dict(k=K)); 
for i,n in enumerate(['message','reader','rest']): o[n]=full[:,i]; o[n+'_se']=se[:,i]; o[n+'_se_readers']=np.sqrt(v(Jr))[:,i]
o.to_csv('jack.csv',index=False); print(o.round(3).to_string())
