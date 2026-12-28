"""Which triples are admissible as the first three raters; agreement figures corrected for the added raters."""
from core import *; import itertools
d=load(); u=d; L=u[EMO].values.astype(bool); u=u.assign(ix=np.arange(len(u))); G=u.groupby('id').ix.apply(np.array); n=G.apply(len); val=u.val.values; unc=u.unclear.values
five=G[n==5]; adm=0; tot=0; res={}
def pairs(ix):   # same, opposite, one of the two zero
    ix=np.asarray(ix); a=val[ix]; out=np.zeros(4)
    for i,j in itertools.combinations(range(len(ix)),2):
        if unc[ix[i]]|unc[ix[j]]: continue
        out[3]+=1; out[0]+=a[i]==a[j]; out[1]+=a[i]*a[j]==-1; out[2]+=(a[i]==0)!=(a[j]==0)
    return out
rows=[]; naive=[]
for i in five:
    S=[t for t in itertools.combinations(i,3) if not any((L[a]&L[b]).any() for a,b in itertools.combinations(t,2))]
    adm+=len(S)>0; tot+=1; naive.append(pairs(i)); rows.append(np.mean([pairs(t) for t in S],axis=0) if S else np.full(4,np.nan))
print('five-rated',tot,'with an admissible first triple',adm/tot)
three=G[n==3]; no3=np.mean([not any((L[a]&L[b]).any() for a,b in itertools.combinations(t,2)) for t in three]); print('three-rated with no shared label (should be ~0)',no3)
f=lambda X:(lambda X:np.nanmean(X[:,:3]/np.where(X[:,3:]>0,X[:,3:],np.nan),axis=0))(np.array(X))
p3=f([pairs(i) for i in three]); p5=f(rows); pn=f(naive); w=len(three)/(len(three)+len(five)); print('3-rated',p3,'5 corrected',p5,'5 naive',pn); print('population same / opposite / one neutral',w*p3+(1-w)*p5,'naive',w*p3+(1-w)*pn); 
print('share five',1-w, n.value_counts().to_dict())
