"""Final numbers with standard errors: jackknife over readers + over 40 groups of messages."""
from feat import *; from core import EMO; import json
f=pd.read_csv('msg.csv',keep_default_na=False); R=np.load('pairs.npz')['R']; k=R[:,0].astype(int); N=len(f); nw=(2**f.len).round().astype(int).values; edges=[0,2,4,6,8,10,15,20,30]; b=np.digitize(nw,edges[1:],right=True); y=R[:,4]!=R[:,5]; op=R[:,4]*R[:,5]==-1; l=f.len.values
def st(sel,wp):
    wm=np.bincount(k,wp,N); ok=sel&(wm>0); d=np.where(ok,np.bincount(k,wp*y,N)/np.maximum(wm,1e-9),0); o=np.where(ok,np.bincount(k,wp*op,N)/np.maximum(wm,1e-9),0)
    pr=[np.where(ok,np.bincount(k,wp*((R[:,4]==v)*.5+(R[:,5]==v)*.5),N)/np.maximum(wm,1e-9),0) for v in(-1,0,1)]; out=[]
    for j in range(8):
        s=ok&(b==j); D=d[s].mean(); p=[q[s].mean() for q in pr]; E=1-sum(x*x for x in p); out+=[D,o[s].mean(),1-D/E]
    x=l[ok]; g=((x-x.mean())*d[ok]).sum()/((x-x.mean())**2).sum(); return np.array(out+[g,d[ok].mean(),out[2]-out[23]])
def se(sel):
    e=st(sel,R[:,3]); rs=np.unique(R[:,1:3]); J=np.array([st(sel,R[:,3]*(R[:,1]!=r)*(R[:,2]!=r)) for r in rs]); n=len(J); v=(n-1)/n*((J-J.mean(0))**2).sum(0); g=np.random.default_rng(3).integers(0,40,N); J=np.array([st(sel&(g!=q),R[:,3]) for q in range(40)]); return e,(v+39/40*((J-J.mean(0))**2).sum(0))**.5
al=np.ones(N,bool); res={}
for nm,s in(('all',al),('A',(f.half==0).values),('B',(f.half==1).values)):
    e,q=se(s); res[nm]=dict(bins=[dict(n=int((s&(b==j)).sum()),dis=e[3*j],dis_se=q[3*j],opp=e[3*j+1],opp_se=q[3*j+1],alpha=e[3*j+2],alpha_se=q[3*j+2]) for j in range(8)],slope=(e[24],q[24]),mean=(e[25],q[25]),dalpha=(e[26],q[26])); print(nm,'slope',e[24].round(4),q[24].round(4),'mean',e[25].round(4),q[25].round(4),'alpha diff',e[26].round(3),q[26].round(3)); 
for z in res['all']['bins']: print({a:round(v,3) for a,v in z.items()})
print('A',[round(z['dis'],3) for z in res['A']['bins']]);print('B',[round(z['dis'],3) for z in res['B']['bins']])
# only messages with three ratings; no shared label
d=pd.concat([pd.read_csv(f'data/go{i}.csv') for i in(1,2,3)],ignore_index=True); txt=d.drop_duplicates('id').set_index('id').text.fillna(''); wl=txt.str.split().str.len().clip(lower=1); d['b']=np.digitize(d.id.map(wl),edges[1:],right=True); d['u']=d.example_very_unclear.astype(float)
def unc(x): return x.groupby('b').u.mean().reindex(range(8)).values
e=unc(d); rs=d.rater_id.unique(); J=np.array([unc(d[d.rater_id!=r]) for r in rs]); n=len(rs); v=(n-1)/n*((J-J.mean(0))**2).sum(0); res['unclear']=[(a,s) for a,s in zip(e,v**.5)]; print('unclear',[(round(a*100,2),round(s*100,2)) for a,s in res['unclear']],'raters',(d.groupby('rater_id').u.sum()>0).sum())
x=d.assign(short=(d.b<=1)*1,long=(d.b>=6)*1); q=x.groupby('rater_id').apply(lambda t:pd.Series(dict(s=t.u[t.short==1].mean(),l=t.u[t.long==1].mean(),n=len(t),m=t.u.sum()))); q=q[(q.n>=200)&(q.m>0)]; print('raters with marks',len(q),'more often for short',(q.s>q.l).sum(),'less',(q.s<q.l).sum()); t=[ (d.u[d.b<=1].mean(),d.u[d.b>=6].mean())]; print(t)
n5=d.groupby('id').size(); f['five']=f.id.map(n5)==5; print('share five-rated by bin',f.groupby(b).five.mean().round(3).tolist())
L=d[EMO].values.astype(bool)
json.dump(res,open('res.json','w'),default=float)
