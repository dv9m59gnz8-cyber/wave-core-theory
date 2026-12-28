"""Replication: Measuring Hate Speech corpus (ordinal items). Ratings only; no text is used or shown."""
import pandas as pd,numpy as np,scipy.linalg as sl,scipy.sparse as sp,time
from scipy.optimize import minimize
d=pd.read_parquet('data/mhs.parquet',columns=['comment_id','annotator_id','sentiment','respect','insult','humiliate','status','dehumanize','violence','genocide','attack_defend','hatespeech'])
m=d.comment_id.astype('category').cat.codes.values; r=d.annotator_id.astype('category').cat.codes.values; M,R,N=m.max()+1,r.max()+1,len(m); n=np.bincount(m)
Z=sp.csr_matrix((np.ones(N),(m,r)),shape=(M,R)); g=np.bincount(r).astype(float); ks=np.unique(n)
C={k:(Z[n==k].T@Z[n==k]) for k in ks}; nk={k:(n==k).sum() for k in ks}
def fit(y):
    y=np.asarray(y,float); y=(y-y.mean()); sd=y.std(); y=y/sd; ty=np.bincount(m,y); ry=np.bincount(r,y); yy=y@y
    tk={k:np.asarray(Z[n==k].T@ty[n==k]) for k in ks}; qk={k:(ty[n==k]**2).sum() for k in ks}
    def obj(p,full=False):   # ratios a=vm/ve, b=vr/ve ; ve profiled ; REML for the mean
        a,b=np.exp(p); W=sp.csr_matrix((R,R)); one=g.copy(); q=yy; zy=ry.copy(); s11=float(N); s1y=0.; ld=0.
        for k in ks:
            c=a/(1+k*a); W=W+c*C[k]; one-=c*k*np.asarray(Z[n==k].sum(0)).ravel(); q-=c*qk[k]; zy-=c*tk[k]; s11-=c*k*k*nk[k]; s1y+=ty[n==k].sum()*(1-c*k); ld+=nk[k]*np.log1p(k*a)
        G=(-W).toarray().astype(np.float32); G[np.arange(R),np.arange(R)]+=(g+1/b).astype(np.float32)
        L=sl.cho_factor(G,lower=True,overwrite_a=True,check_finite=False); h=np.c_[one,zy].astype(np.float32); S=sl.cho_solve(L,h,check_finite=False).astype(float)
        A11=s11-one@S[:,0]; A1y=s1y-one@S[:,1]; Q=q-zy@S[:,1]-A1y**2/A11; ve=Q/(N-1); ld+=2*np.log(np.diag(L[0]).astype(float)).sum()+R*np.log(b)+np.log(A11)
        return (a*ve*sd**2,b*ve*sd**2,ve*sd**2) if full else (N-1)*np.log(ve)+ld
    o=minimize(obj,np.log([1.,.2]),method='Nelder-Mead',options=dict(xatol=.01,fatol=.05,initial_simplex=np.log([[1.,.2],[1.6,.2],[1.,.35]]))); return obj(o.x,True),o.nfev
if __name__=='__main__':
    out=[]
    for k in ['sentiment','respect','insult','hatespeech','humiliate','status','dehumanize','violence','attack_defend','genocide']:
        t=time.time(); v,e=fit(d[k]); s=sum(v); out.append((k,d[k].mean(),d[k].std(),*[x/s for x in v])); print(k,[round(x/s,3) for x in v],e,round(time.time()-t),flush=True); pd.DataFrame(out,columns=['item','mean','sd','message','reader','rest']).to_csv('t_mhs.csv',index=False)
