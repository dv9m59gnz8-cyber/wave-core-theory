"""Message features (ending mark, length) and disagreement; reader stability; readers needed."""
from core import *; from reml import *; import re,json
d=load(); u=d[d.unclear==0].copy(); g=u.groupby('id'); t=g.agg(text=('text','first'),n=('val','size'),val=('val','mean'),neg=('neg','mean'),pos=('pos','mean'),neu=('neutral','mean'),ann=('annoyance','mean'),app=('approval','mean'))
s=t.text.str.strip(); t['words']=s.str.split().apply(len)
def end(x):
    if re.search(r'\?[\s"\')]*$',x): return '?'
    if re.search(r'![\s"\')]*$',x): return '!'
    if re.search(r'(\.\.+|…)[\s"\')]*$',x): return '...'
    if re.search(r'\.[\s"\')]*$',x): return '.'
    if re.search(r'[A-Za-z0-9\]]$',x): return 'none'
    return 'other'
t['end']=s.apply(end); print(t.groupby('end')[['val','neg','pos','neu','words']].mean().round(3).join(t.end.value_counts()).to_string())
# five raters = the first three shared no label : a design-based index of disagreement
t['split']=(t.n>=4).astype(int)
import numpy as np
def ols(y,X):   # standard errors robust to unequal variances
    b=np.linalg.lstsq(X,y,rcond=None)[0]; e=y-X@b; A=np.linalg.inv(X.T@X); V=A@(X.T*(e**2))@X@A; return b,np.sqrt(np.diag(V))
q=t[t.end.isin(['.','none'])&(t.words<=30)].copy(); q['p']=(q.end=='.')*1.
W=np.column_stack([np.ones(len(q)),q.p]+[(q.words==k)*1. for k in sorted(q.words.unique())[1:]])
sub=u.drop_duplicates('id').set_index('id').subreddit.reindex(q.index); 
for lab,f in (('all',q.words>0),('<=6 words',q.words<=6),('>=15 words',q.words>=15)):
    for k in ('val','neg','pos','neu','split'):
        z=W[f.values]; z=z[:,(z!=0).any(0)]; b,se=ols(q[k].values[f.values],z); 
        y=q[k][f]; gm=lambda v:v-v.groupby(sub[f].values).transform('mean'); Zs=pd.DataFrame(z[:,1:],index=y.index); Zd=np.column_stack([gm(Zs[c]) for c in Zs]); b2,s2=ols(gm(y).values,Zd)
        print(lab,k,'n',f.sum(),'period-none %.3f (%.3f)'%(b[1],se[1]),' within subreddit %.3f (%.3f)'%(b2[0],s2[0]))
print(t.groupby(pd.cut(t.words,[0,4,8,12,16,20,40]))[['split']].agg(['mean','size']).round(3))
# stability of reader tendencies: two random halves of the messages
rng=np.random.default_rng(2); u['h']=u.id.map(dict(zip(t.index,rng.integers(0,2,len(t))))); m=u.id.astype('category').cat.codes.values; 
big=u.rater_id.value_counts(); big=big[big>=200].index; rows={}
for k in ['val','neutral']+EMO[:-1]:
    es=[]
    for h in(0,1):
        w=u[u.h==h]; c=Crossed(w.id.astype('category').cat.codes.values,w.rater_id.astype('category').cat.codes.values); c.fit(w[k]); es.append(pd.Series(c.u,index=w.rater_id.astype('category').cat.categories).reindex(big))
    rows[k]=np.corrcoef(es[0],es[1])[0,1]
print(len(big),pd.Series(rows).round(2).to_dict()); json.dump(rows,open('t4_stab.json','w'))
