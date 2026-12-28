"""Same reader, identical text under two comment numbers. Pairs of ratings by one reader are compared with pairs by two readers of the same texts."""
from core import *; import itertools
d=load(); u=d[d.unclear==0].copy(); u['tx']=u.text.str.strip(); k=u.groupby('tx').id.nunique(); w=u[u.tx.isin(k[k>1].index)].copy(); print('texts repeated',w.tx.nunique(),'ratings',len(w))
rows=[]
for tx,g in w.groupby('tx'):
    v=g.val.values; r=g.rater_id.values; i=g.id.values; L=g[EMO].values
    for a,b in itertools.combinations(range(len(g)),2):
        if i[a]==i[b]: continue            # both kinds of pair cross two comment numbers
        rows.append((tx,r[a]==r[b],v[a]==v[b],v[a]*v[b],v[a],v[b],(L[a]==L[b]).all(),(L[a]&L[b]).any(),len(tx.split()),r[a]))
p=pd.DataFrame(rows,columns=['tx','same','agree','prod','a','b','lab','anylab','n','r']); s=p[p.same]; print('same-reader pairs',len(s),'texts',s.tx.nunique(),'readers',s.r.nunique(),'words median',s.n.median())
q=p[~p.same].groupby('tx').agg(agree=('agree','mean'),lab=('lab','mean'),anylab=('anylab','mean'),sq=('a',lambda x:((x-p.loc[x.index,'b'])**2).mean()))
s=s.assign(sq=(s.a-s.b)**2); z=s.join(q,on='tx',rsuffix='_o',how='inner'); print('pairs with other-reader pairs',len(z),z.tx.nunique()); 
print('same valence within reader %.3f between readers %.3f'%(z.agree.mean(),z.agree_o.mean())); print('identical labels',z.lab.mean(),z.lab_o.mean(),'any shared',z.anylab.mean(),z.anylab_o.mean()); print('mean squared difference',z.sq.mean(),z.sq_o.mean(),'ratio',z.sq.mean()/z.sq_o.mean())
g=np.random.default_rng(0); T=z.tx.unique(); G={t:x for t,x in z.groupby('tx')}; B=[]
for _ in range(4000):
    x=pd.concat([G[t] for t in g.choice(T,len(T))]) if _<1500 else None
    if x is None: break
    B.append((x.agree.mean()-x.agree_o.mean(),x.sq.mean()/x.sq_o.mean()))
print('95%',np.percentile(B,[2.5,97.5],axis=0)); print('pairs from thanks',z.tx.str.lower().str.contains('thank').sum()); y=z[~z.tx.str.lower().str.contains('thank')]; print('without thanks',len(y),y.agree.mean(),y.agree_o.mean(),y.sq.mean()/y.sq_o.mean())
