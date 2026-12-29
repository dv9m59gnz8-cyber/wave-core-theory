"""Is the length result an artefact? chance correction, neutral base rate, labels, subsets, forum, prediction."""
from feat import *; from core import EMO; import itertools
f=pd.read_csv('msg.csv',keep_default_na=False); R=np.load('pairs.npz')['R']; k=R[:,0].astype(int); w=R[:,3]; nw=(2**f.len).round().astype(int); B=[0,2,4,6,8,10,15,20,30]; b=pd.cut(nw,B,labels=False); f['b']=b
print('bin n dis expected alpha(nominal) p- p0 p+  dis among pairs with >=1 direction')
for j in range(8):
    s=(b[k]==j).values if hasattr(b[k],'values') else b[k]==j; a=R[s]; W=a[:,3]; p=np.array([(W*((a[:,4]==v)*1.0+(a[:,5]==v)*1.0)/2).sum() for v in(-1,0,1)])/W.sum(); D=(W*(a[:,4]!=a[:,5])).sum()/W.sum(); E=1-(p**2).sum(); nz=(a[:,4]!=0)|(a[:,5]!=0); print(B[j]+1,B[j+1],(b==j).sum(),round(D,3),round(E,3),round(1-D/E,3),p.round(3),round((W*(a[:,4]!=a[:,5])*nz).sum()/(W*nz).sum(),3), 'opp|both dir',round((W*(a[:,4]*a[:,5]==-1)).sum()/(W*(a[:,4]*a[:,5]!=0)).sum(),3))
cue=f[['question','exclam','emoji','laugh','thanks','apology','swear','caps','ellipsis','contrast','neg','hedge','posw','negw','both']].sum(axis=1)==0
print('no cue at all'); print(f[cue].groupby('b')[['dis','opp','one']].mean().round(3).assign(n=f[cue].groupby('b').size()).to_string())
def sl(d,extra=()):
    X=np.c_[np.ones(len(d)),d.len,d[[c for c in extra]]].astype(float); y=d.dis.values; c=np.linalg.solve(X.T@X,X.T@y); e=y-X@c; V=np.linalg.inv(X.T@X); se=np.sqrt(np.diag(V@((X*e[:,None]).T@(X*e[:,None]))@V)); return (100*c[1]).round(2),(100*se[1]).round(2)
print('slope per doubling: alone',sl(f),'no cue',sl(f[cue]))
import pandas as pd
raw=pd.concat([pd.read_csv(f'data/go{i}.csv',usecols=['id','subreddit','author']) for i in(1,2,3)]).drop_duplicates('id'); f=f.merge(raw,on='id')
for g in('subreddit','author'):
    q=f[f.groupby(g).id.transform('size')>1].copy(); q['dis']-=q.groupby(g).dis.transform('mean'); q['len']-=q.groupby(g).len.transform('mean'); print('within',g,len(q),q[g].nunique(),sl(q))
from sklearn.feature_extraction.text import TfidfVectorizer; from sklearn.linear_model import Ridge; from sklearn.model_selection import KFold
y=f.dis.values; X0=[c for c in ['len','question','exclam','emoji','laugh','thanks','apology','swear','caps','ellipsis','stop','contrast','neg','you','hedge','posw','negw','both']]
S=f[X0].values.astype(float); P=np.zeros((len(f),3))
for tr,te in KFold(5,shuffle=True,random_state=0).split(y):
    P[te,0]=Ridge(1).fit(S[tr][:,:1],y[tr]).predict(S[te][:,:1]); P[te,1]=Ridge(1).fit(S[tr],y[tr]).predict(S[te])
    v=TfidfVectorizer(min_df=5,ngram_range=(1,2),sublinear_tf=True); A=v.fit_transform(f.text.iloc[tr]); P[te,2]=P[te,1]+Ridge(20).fit(A,y[tr]-Ridge(1).fit(S[tr],y[tr]).predict(S[tr])).predict(v.transform(f.text.iloc[te]))
print('cv R2 length / features / +words',[round(1-((y-P[:,j])**2).sum()/((y-y.mean())**2).sum(),4) for j in range(3)])
for j in(1,2):
    q=pd.qcut(P[:,j],10,labels=False,duplicates='drop'); print('decile mean dis',f.groupby(q).dis.mean().round(3).tolist())
