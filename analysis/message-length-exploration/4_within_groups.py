from feat import *; import json,re
f=pd.read_csv('msg.csv',keep_default_na=False); R=np.load('pairs.npz')['R']; k=R[:,0].astype(int); w=R[:,3]
def sl(d,X0=('len',),y='dis'):
    X=np.c_[np.ones(len(d)),d[list(X0)]].astype(float); yy=d[y].values.astype(float); V=np.linalg.pinv(X.T@X); c=V@X.T@yy; e=yy-X@c; se=np.sqrt(np.diag(V@((X*e[:,None]).T@(X*e[:,None]))@V)); return ' '.join(f'{x}:{100*a:.1f}({100*b:.1f})' for x,a,b in zip(X0,c[1:],se[1:]))+f' n={len(d)}'
for c in('thanks','posw','negw','question','swear','laugh','exclam'): print('length slope within',c,sl(f[f[c]==1]), 'short<=6 %.3f long>=16 %.3f'%(f.dis[(f[c]==1)&(f.len<=np.log2(6.1))].mean(),f.dis[(f[c]==1)&(f.len>=4)].mean()))
nw=(2**f.len).round(); f['sent']=[max(1,len([x for x in re.split(r'[.!?]+(?:\s|$)|\u2026',s) if re.search(r'\w',x)])) for s in f.text]; f['s2']=(f.sent>=2)*1
print(f.s2.mean()); f['lsent']=np.log2(f.sent); print('len+sentences',sl(f,('len','s2')))
for a,b in((4,6),(7,10),(11,15),(16,20),(21,30)):
    q=f[(nw>=a)&(nw<=b)]; print(a,b,'one sentence %.3f (%d) two or more %.3f (%d)'%(q.dis[q.s2==0].mean(),(q.s2==0).sum(),q.dis[q.s2==1].mean(),(q.s2==1).sum()),sl(q,('s2','len')))
# readers one by one
L=f.len.values[k]; D=(R[:,4]!=R[:,5]); rs=np.unique(R[:,1:3]); o=[]
for r in rs:
    s=(R[:,1]==r)|(R[:,2]==r); 
    if s.sum()<400: continue
    x=L[s];y=D[s];v=w[s]; xm=(v*x).sum()/v.sum(); o.append((v*(x-xm)*y).sum()/(v*(x-xm)**2).sum()*100)
o=np.array(o); print('readers',len(o),'positive',(o>0).sum(),'median',np.median(o),o.min(),o.max())
# exact label choice: no label in common
from core import EMO
d=pd.concat([pd.read_csv(f'data/go{i}.csv') for i in(1,2,3)]); d=d[d.example_very_unclear==False]; m=d.id.map(dict(zip(f.id,f.len))); d['b']=pd.cut(2**m,[0,2,4,6,8,10,15,20,30]); d['nl']=d[EMO].sum(axis=1); d['hasneu']=d.neutral; d['oneutral']=(d.neutral==1)*1; print(d.groupby('b',observed=True)[['nl','oneutral']].mean().round(3).T.to_string()); u=pd.concat([pd.read_csv(f'data/go{i}.csv',usecols=['id','example_very_unclear']) for i in(1,2,3)]); u['b']=pd.cut(2**u.id.map(dict(zip(f.id,f.len))),[0,2,4,6,8,10,15,20,30]); print('unclear',u.groupby('b',observed=True).example_very_unclear.mean().round(4).tolist())
# second corpus chance-corrected
h=pd.read_parquet('data/mhs.parquet',columns=['comment_id','sentiment','text','platform','annotator_id']); h=h[h.comment_id.map(h.groupby('comment_id').size()).between(2,100)]; h['v']=np.sign(h.sentiment-2); h['len']=h.text.str.split().str.len().clip(lower=1)
g=h.groupby('comment_id'); c=pd.DataFrame({'n':g.size(),'len':g.len.first(),'p':g.platform.first()}); 
for v in(-1,0,1): c[v]=(h.v==v).groupby(h.comment_id).sum()
for s in range(5): c['s%d'%s]=(h.sentiment==s).groupby(h.comment_id).sum()
c['dis']=1-sum(c[v]*(c[v]-1) for v in(-1,0,1))/(c.n*(c.n-1)); c['l2']=np.log2(c.len); c['opp']=2*c[-1]*c[1]/(c.n*(c.n-1)); m1=sum(s*c['s%d'%s] for s in range(5))/c.n; c['sd2']=sum((s-m1)**2*c['s%d'%s] for s in range(5))/(c.n-1)
c['b']=pd.cut(c.len,[0,4,8,15,30,60,1000]); 
for b,q in c.groupby('b',observed=True):
    p=[(q[v]/q.n).mean() for v in(-1,0,1)]; E=1-sum(x*x for x in p); print(b,len(q),'dis %.3f exp %.3f alpha %.3f opp %.3f var %.3f'%(q.dis.mean(),E,1-q.dis.mean()/E,q.opp.mean(),q.sd2.mean()),np.round(p,3))
print('slope per doubling',sl(c,('l2',))); 
for p,q in c.groupby('p'): print('platform',p,sl(q,('l2',)))
c['dis_']=c.dis-c.groupby('p').dis.transform('mean')
