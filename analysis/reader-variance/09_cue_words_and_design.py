"""(1) Words that carry a label. (2) Simulated precision of a study with repeated ratings."""
from core import *; import re
d=load(); u=d[d.unclear==0]; g=u.groupby('id').agg(text=('text','first'),n=('val','size'),**{k:(k,'mean') for k in EMO}); g=g[g.n>=3]
low=g.text.str.lower(); 
for k,pat in (('gratitude',r'\bthank|\bthx\b|\bappreciat|\bgrateful'),('amusement',r'\blol|\blmao|\bhaha|\bfunny|\bhilarious|😂|🤣'),('remorse',r'\bsorry\b|\bapolog|\bregret'),('annoyance',r'\bannoy|\bstupid|\bdamn|\bfuck|\bshit|\bhate'),('anger',r'\bfuck|\bhate|\bangry|\bshit|\bdamn'),('approval',r'\bagree|\byes\b|\bright\b|\bgood\b|\btrue\b')):
    has=low.str.contains(pat); maj=g[k]>=.5; print(k,'majority messages',maj.sum(),'with cue %.3f'%has[maj].mean(),'| messages with cue',has.sum(),'mean share marking the label %.3f'%g[k][has].mean(),'without %.3f'%g[k][~has].mean())
rng=np.random.default_rng(11)
def sim(R,M,vm,vr,vi,vo,n=400):
    o=[]
    for _ in range(n):
        y=rng.normal(0,vm**.5,(1,M,1))+rng.normal(0,vr**.5,(R,1,1))+rng.normal(0,vi**.5,(R,M,1))+rng.normal(0,vo**.5,(R,M,2)); c=y.mean(2); so=((y-c[:,:,None])**2).sum()/(R*M); q=c-c.mean(0)-c.mean(1)[:,None]+c.mean(); si=(q**2).sum()/((R-1)*(M-1)); i=si-so/2; mr=M*c.mean(1).var(ddof=1); mm=R*c.mean(0).var(ddof=1); vr_=(mr-si)/M; vm_=(mm-si)/R; o.append(np.array([vm_,vr_,i,so])/(vm_+vr_+i+so))
    o=np.array(o); return o.mean(0).round(3),o.std(0).round(3)
for vi in(.10,.25,.40):
    for R,M in((40,60),(60,100),(100,100)): print('interaction',vi,'readers',R,'messages',M,'ratings',2*R*M,*sim(R,M,.50,.01,vi,.49-vi))
