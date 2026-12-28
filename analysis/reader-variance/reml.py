"""Crossed random effects y_ij = mu + m_i + r_j + e_ij, estimated by REML.
Message effects are integrated out analytically; only the reader block is inverted.
Extra readers added because of observed disagreement are ignorable for a likelihood method."""
import numpy as np, scipy.sparse as sp
from scipy.optimize import minimize
class Crossed:
    def __init__(s,m,r,wm=None):
        s.m=np.asarray(m);s.r=np.asarray(r);s.M=s.m.max()+1;s.R=s.r.max()+1;s.N=len(s.m);s.n=np.bincount(s.m,minlength=s.M)
        s.wm=np.ones(s.M) if wm is None else wm.astype(float)
        X=sp.csr_matrix((np.ones(s.N),(s.m,s.r+1)),shape=(s.M,s.R+1)).tolil(); s.X=sp.csr_matrix((np.r_[np.ones(s.N),s.n.astype(float)],(np.r_[s.m,np.arange(s.M)],np.r_[s.r+1,np.zeros(s.M,int)])),shape=(s.M,s.R+1))
        # s.X[i] = sum over ratings of message i of the design row (1, e_j)
        s.ns=[k for k in np.unique(s.n) if k>0]; s.C={}; s.cnt={}
        for k in s.ns:
            i=np.where(s.n==k)[0]; Xi=s.X[i]; s.C[k]=np.asarray((Xi.T@Xi.multiply(s.wm[i][:,None])).todense()) if s.R<3000 else (Xi.T@Xi.multiply(s.wm[i][:,None])).tocsc(); s.cnt[k]=s.wm[i].sum()
        w=s.wm[s.m]; g=np.bincount(s.r,w,s.R); D=np.zeros((s.R+1,s.R+1)); D[0,0]=w.sum(); D[0,1:]=D[1:,0]=g; D[np.arange(1,s.R+1),np.arange(1,s.R+1)]=g; s.D=D
    def fit(s,y,start=(.4,.05,.55)):
        y=np.asarray(y,float); w=s.wm[s.m]; mu=np.average(y,weights=w); y=y-mu; sd=y.std(); y=y/sd
        ty=np.bincount(s.m,y,s.M); yy=(w*y*y).sum(); Xy=np.r_[(w*y).sum(),np.bincount(s.r,w*y,s.R)]; T={k:np.asarray(s.X[s.n==k].T@(s.wm[s.n==k]*ty[s.n==k])).ravel() for k in s.ns}; Q={k:(s.wm[s.n==k]*ty[s.n==k]**2).sum() for k in s.ns}; NN=w.sum()
        def parts(vm,vr,ve):
            A=s.D/ve; b=Xy/ve; q=yy/ve; ld=NN*np.log(ve)
            for k in s.ns: c=vm/(ve*(ve+k*vm)); A=A-c*np.asarray(s.C[k]); b=b-c*T[k]; q-=c*Q[k]; ld+=s.cnt[k]*np.log1p(k*vm/ve)
            G=A.copy(); G[np.arange(1,s.R+1),np.arange(1,s.R+1)]+=1/vr; return G,b,q,ld+s.R*np.log(vr)
        def nll(p):
            vm,vr,ve=np.exp(p); G,b,q,ld=parts(vm,vr,ve); L=np.linalg.cholesky(G); z=np.linalg.solve(L,b); return .5*(ld+2*np.log(np.diag(L)).sum()+q-z@z)
        o=minimize(nll,np.log(np.array(start)),method='L-BFGS-B',bounds=[(-14,3)]*3); v=np.exp(o.x); G,b,q,ld=parts(*v); u=np.linalg.solve(G,b)
        s.u=u[1:]*sd; s.mu=mu+u[0]*sd; return v*sd*sd
