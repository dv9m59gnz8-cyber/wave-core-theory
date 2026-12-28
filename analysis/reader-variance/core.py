import pandas as pd,numpy as np
POS='admiration amusement approval caring desire excitement gratitude joy love optimism pride relief'.split()
NEG='anger annoyance disappointment disapproval disgust embarrassment fear grief nervousness remorse sadness'.split()
AMB='confusion curiosity realization surprise'.split(); EMO=sorted(POS+NEG+AMB)+['neutral']
def load():
    d=pd.concat([pd.read_csv(f'data/go{i}.csv') for i in(1,2,3)],ignore_index=True)
    d['pos']=d[POS].max(axis=1); d['neg']=d[NEG].max(axis=1); d['amb']=d[AMB].max(axis=1); d['val']=d.pos-d.neg; d['unclear']=d.example_very_unclear.astype(int); return d
def vc(y,m,r,wm=None,wr=None):
    """Three variances from average squared differences over pairs. m: message, r: reader (from 0). Used only for comparison."""
    y=np.asarray(y,float); w=np.ones(len(y)) if wm is None else wm[m]*wr[r]
    def within(g,pairw):   # weighted sum of squared differences and number of pairs within groups
        s0=np.bincount(g,w); s1=np.bincount(g,w*y); s2=np.bincount(g,w*y*y); ww=np.bincount(g,w*w)
        n=s0**2-ww; ss=2*(s0*s2-s1**2); return ss,n
    a,n1=within(m,0); b,n2=within(r,0); S0=w.sum();S1=(w*y).sum();S2=(w*y*y).sum(); W2=(w*w).sum()
    # all pairs have the same weight
    dm=a.sum()/n1.sum()/2; dr=b.sum()/n2.sum()/2; allss=2*(S0*S2-S1**2); alln=S0**2-W2
    db=(allss-a.sum()-b.sum())/(alln-n1.sum()-n2.sum())/2
    vr=db-dr*1.0; vm=db-dm; ve=db-vr-vm
    return vm,vr,ve   # message, reader, rest
