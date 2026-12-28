"""Checks: recovery under the adaptive design (binary data), sensitivity, bootstrap of the pattern part."""
from core import *; from reml import *; import json
d=load(); u=d[d.unclear==0].reset_index(drop=True); m=u.id.astype('category').cat.codes.values; r=u.rater_id.astype('category').cat.codes.values; M,R=m.max()+1,r.max()+1
sh=lambda v:np.round(v/v.sum(),3)
# 1. simulation: three raters each, two more when no pair agrees; binary "feels negative"
g=np.random.default_rng(3); p=np.bincount(r)/len(r); rec=[]
for s in range(20):
    a=g.normal(0,1.1,M); b=g.normal(0,.35,R); J=np.array([g.choice(R,5,replace=False,p=p) for _ in range(6000)])[g.integers(0,6000,M)]
    y=((a[:,None]+b[J]+g.normal(0,1.2,(M,5)))>.9).astype(float); 
    # truth by a balanced design with many ratings
    if s==0: pass
    val=y+0; lab=np.where(y==1,1,g.integers(2,6,(M,5)))   # different non-target labels, so "no shared label" can occur
    s3=lab[:,:3]; none=(s3[:,0]!=s3[:,1])&(s3[:,0]!=s3[:,2])&(s3[:,1]!=s3[:,2]); k=np.where(none,5,3)
    mm=np.repeat(np.arange(M),5); jj=J.ravel(); yy=y.ravel(); inn=(np.tile(np.arange(5),M)<np.repeat(k,5)); inn3=np.tile(np.arange(5),M)<3
    f=lambda sel:(lambda c:sh(c.fit(yy[sel])))(Crossed(mm[sel],jj[sel]))
    mom=lambda sel:(lambda x:np.array(x)/sum(x))(vc(yy[sel],mm[sel],jj[sel]))
    rec.append([f(inn3),f(np.ones(len(yy),bool)),f(inn),mom(inn)])
A=np.array(rec); print('sim share five',none.mean()); 
for n,k in zip(['first three, REML','all five for all, REML (target)','adaptive, REML','adaptive, pairwise moments'],range(4)): print(n,A[:,k].mean(0).round(3),A[:,k].std(0).round(3))
# 2. sensitivity
c=Crossed(m,r); base={k:sh(c.fit(u[k])) for k in('val','neg','neutral','anger')}; print('base',base)
def sub(q,n):
    w=u[q]; cc=Crossed(w.id.astype('category').cat.codes.values,w.rater_id.astype('category').cat.codes.values); print(n,len(w),{k:sh(cc.fit(w[k])) for k in base})
nr=u.groupby('rater_id').id.transform('size'); sub(nr>=1000,'readers with >=1000'); card=u[EMO].sum(axis=1); mc=card.groupby(u.rater_id).transform('mean'); print('widest markers',card.groupby(u.rater_id).mean().sort_values().tail(3).round(2).to_dict()); sub(mc<1.6,'without very wide markers'); sub(card==1,'single-label ratings only')
rs=np.random.default_rng(0); h=rs.permutation(R)
