"""Rank correlation of reader tendencies between halves; estimates that do not use the added ratings or the normal model; standard deviations of reader effects in points."""
from core import *; from reml import *; import json,itertools
d=load(); u=d[d.unclear==0].copy(); t=u.drop_duplicates('id').id.sort_values().values; rng=np.random.default_rng(2); u['h']=u.id.map(dict(zip(t,rng.integers(0,2,len(t))))); big=u.rater_id.value_counts(); big=big[big>=200].index; o={}
for k in ['val']+EMO:
    es=[]
    for h in(0,1):
        w=u[u.h==h]; R=w.rater_id.astype('category'); c=Crossed(w.id.astype('category').cat.codes.values,R.cat.codes.values); c.fit(w[k]); es.append(pd.Series(c.u,index=R.cat.categories).reindex(big))
    o[k]=dict(pearson=es[0].corr(es[1]),spearman=es[0].corr(es[1],'spearman'))
q=pd.DataFrame(o).T; q.to_csv('t10.csv'); print(q.round(2).T.to_string()); print('median',q.iloc[1:].median().round(3).to_dict(),'min',q.iloc[1:].min().round(3).to_dict())
L=d[EMO].values.astype(bool); d['ix']=np.arange(len(d)); g=np.random.default_rng(4); keep=[]; drop=0
for i,ix in d.groupby('id').ix.apply(np.array).items():
    if len(ix)==3: keep+=list(ix)
    elif len(ix)==5:
        S=[t for t in itertools.combinations(ix,3) if not any((L[a]&L[b]).any() for a,b in itertools.combinations(t,2))]
        if S: keep+=list(S[g.integers(len(S))])
        else: drop+=1
f=d.iloc[keep]; f=f[f.unclear==0]; m=f.id.astype('category').cat.codes.values; r=f.rater_id.astype('category').cat.codes.values
for k in('val','neg','neutral','annoyance','gratitude'):
    v=Crossed(m,r).fit(f[k]); print('first three, REML',k,(v/v.sum()).round(3)); y=f[k].values-f[k].mean(); V=y.var(); n=np.bincount(m); s=np.bincount(m,y); sq=np.bincount(m,y*y); cm=((s**2-sq).sum())/(n*(n-1)).sum(); nr=np.bincount(r); S=np.bincount(r,y); Q=np.bincount(r,y*y); cr=((S**2-Q)[nr>1].sum())/(nr*(nr-1)).sum(); w=nr>=200; mu=S[w]/nr[w]; print('   pairs, no normal model: message %.3f  reader (all pairs) %.3f  reader (equal weight per reader) %.3f'%(cm/V,cr/V,(mu.var(ddof=1)-(V/nr[w]).mean())/V))
