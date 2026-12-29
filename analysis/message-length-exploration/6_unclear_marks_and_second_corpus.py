from feat import *; from core import EMO,load; import json,itertools
f=pd.read_csv('msg.csv',keep_default_na=False); ed=[0,2,4,6,8,10,15,20,30]; o={}
d=load(); L=d[EMO].values.astype(bool); wl=d.text.fillna('').str.split().str.len().clip(lower=1).values; b=np.digitize(wl,ed[1:],right=True); u=d.unclear.values.astype(float); rid=d.rater_id.values
def df(s): return u[s&(b<=1)].mean()-u[s&(b>=6)].mean()
al=np.ones(len(d),bool); e=df(al); J=np.array([df(rid!=r) for r in np.unique(rid)]); n=len(J); print('unclear short(1-4) %.4f long(16+) %.4f diff %.4f se %.4f'%(u[b<=1].mean(),u[b>=6].mean(),e,((n-1)/n*((J-J.mean())**2).sum())**.5), (b<=1).sum(),(b>=6).sum())
g=pd.DataFrame(dict(r=rid,u=u,s=b<=1,l=b>=6)); 
top=g.groupby('r').u.sum().sort_values(ascending=False); print('marks by top3 raters',top.iloc[:3].sum()/top.sum()); 
q=~np.isin(rid,top.index[:3]); print('without them short %.4f long %.4f'%(u[q&(b<=1)].mean(),u[q&(b>=6)].mean()))
# label sharing and naive check
val=d.val.values; G=d.assign(ix=np.arange(len(d))).groupby('id').ix.apply(np.array); keep=dict(zip(f.id,range(len(f)))); sh=[[] for _ in range(9)]; nv=[]
for m,ix in G.items():
    ok=ix[u[ix]==0]
    if len(ok)>=2: p=list(itertools.combinations(ok,2)); nv.append((wl[ix[0]],np.mean([val[a]!=val[c] for a,c in p])))
    if m not in keep: continue
    T=[tuple(ix)] if len(ix)==3 else [t for t in itertools.combinations(ix,3) if not any((L[a]&L[c]).any() for a,c in itertools.combinations(t,2))]
    v=[np.mean([not (L[a]&L[c]).any() for a,c in itertools.combinations(t,2) if not(u[a] or u[c])]) for t in T if sum(u[list(t)])<2]
    if v: sh[b[ix[0]]].append(np.mean(v))
print('pairs with no label in common',[round(np.mean(x),3) for x in sh])
nv=np.array(nv); q=np.digitize(nv[:,0],ed[1:],right=True); print('all messages, uncorrected',len(nv),[round(nv[q==j,1].mean(),3) for j in range(8)])
# second corpus with SE by 40 groups of messages (few ratings per reader)
h=pd.read_parquet('data/mhs.parquet',columns=['comment_id','sentiment','text','platform','annotator_id']); n=h.groupby('comment_id').size(); h=h[h.comment_id.map(n).between(2,100)]; h['v']=np.sign(h.sentiment-2); h['len']=h.text.str.split().str.len().clip(lower=1); g=h.groupby('comment_id'); c=pd.DataFrame({'n':g.size(),'len':g.len.first()})
for v in(-1,0,1): c[v]=(h.v==v).groupby(h.comment_id).sum()
c['dis']=1-sum(c[v]*(c[v]-1) for v in(-1,0,1))/(c.n*(c.n-1)); c['opp']=2*c[-1]*c[1]/(c.n*(c.n-1)); E=[4,8,15,30,60,10**6]; c['b']=np.digitize(c.len,E,right=True); c['g']=np.random.default_rng(1).integers(0,40,len(c))
def s(q):
    r=[]
    for j in range(6):
        x=q[q.b==j]; p=[(x[v]/x.n).mean() for v in(-1,0,1)]; r+=[x.dis.mean(),x.opp.mean(),1-x.dis.mean()/(1-sum(a*a for a in p))]
    l=np.log2(q.len); r.append(np.polyfit(l,q.dis,1)[0]); return np.array(r)
e=s(c); J=np.array([s(c[c.g!=i]) for i in range(40)]); se=(39/40*((J-J.mean(0))**2).sum(0))**.5
print('mhs comments',len(c),'ratings',len(h),'readers',h.annotator_id.nunique(),'max len',c.len.max(),'slope',e[-1].round(4),se[-1].round(4)); M=[dict(n=int((c.b==j).sum()),dis=e[3*j],dis_se=se[3*j],opp=e[3*j+1],opp_se=se[3*j+1],alpha=e[3*j+2],alpha_se=se[3*j+2]) for j in range(6)]; [print({a:round(float(x),3) for a,x in z.items()}) for z in M]
r=json.load(open('res.json')); r['mhs']=M; r['mhs_slope']=(e[-1],se[-1]); json.dump(r,open('res.json','w'),default=float)
import statistics; print('median words',np.median(wl),wl.max(), 'GoEmo five nonconform excluded')
print(G.apply(len).value_counts().to_dict())
