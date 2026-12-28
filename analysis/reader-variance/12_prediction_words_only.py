"""As 04, but the reader-specific weights use only the words and the length of the message, not the labels of the other readers."""
from core import *; from numpy.linalg import solve; import json
d=load(); d['n']=d.groupby('id').val.transform('size'); u=d[(d.unclear==0)].copy()
u['mi']=u.id.astype('category').cat.codes; u['ri']=u.rater_id.astype('category').cat.codes
E_=u[EMO].values.astype(float); n=np.bincount(u.mi); mi=u.mi.values; ri=u.ri.values
S=np.zeros((n.size,len(EMO))); np.add.at(S,mi,E_); keep=n[mi]>1; O=(S[mi]-E_)/np.maximum(n[mi]-1,1)[:,None]   # what the other readers marked
txt=u.text.fillna('').values; first=~pd.Series(mi).duplicated().values
from sklearn.feature_extraction.text import TfidfVectorizer; from sklearn.decomposition import TruncatedSVD
docs=pd.Series(txt[first],index=mi[first]).sort_index().values; X=TfidfVectorizer(min_df=5,ngram_range=(1,2),sublinear_tf=True).fit_transform(docs); T=TruncatedSVD(60,random_state=0).fit_transform(X); T=(T-T.mean(0))/T.std(0)
ln=np.log(pd.Series(docs).str.split().apply(len).clip(1).values)
rng=np.random.default_rng(1); fold=rng.integers(0,5,n.size)[mi]   # folds by message
F=np.c_[O,T[mi],ln[mi]]; F=(F-F.mean(0))/F.std(0); one=np.ones((len(F),1))
def ridge(A,y,l): p=np.eye(A.shape[1])*l; p[0,0]=1e-6; return solve(A.T@A+p,A.T@y)
def r2(y,p,k): return 1-((y-p)[k]**2).sum()/((y-y[k].mean())[k]**2).sum()
out={}
K=['val','pos','neg','amb']+EMO; rows=[]
for name in K:
    pl=name.startswith('PLACEBO'); ri=(np.random.default_rng(9).permutation(u.ri.values) if pl else u.ri.values); y=u[name.replace('PLACEBO_','')].values.astype(float); P={k:np.zeros(len(y)) for k in('msg','bias','inter')}
    A=np.c_[one,F]; A2=np.c_[one,F[:,O.shape[1]:]]
    for f in range(5):
        tr=(fold!=f)&keep; te=(fold==f)&keep; b=ridge(A[tr],y[tr],50); g=A@b; e=y-g; P['msg'][te]=g[te]
        for j in range(ri.max()+1):
            a=tr&(ri==j); q=te&(ri==j)
            if q.sum()==0: continue
            m0=e[a].sum()/(a.sum()+20) if a.sum() else 0; P['bias'][q]=g[q]+m0
            if a.sum()>=200: bj=ridge(A2[a],e[a],600); P['inter'][q]=g[q]+A2[q]@bj
            else: P['inter'][q]=g[q]+m0
    kk=keep; tot=((y-y[kk].mean())**2)*kk; e1=((y-P['msg'])**2)*kk; e2=((y-P['bias'])**2)*kk; e3=((y-P['inter'])**2)*kk; Rn=ri.max()+1
    A_=np.c_[[np.bincount(ri,x,Rn) for x in(tot,e1,e2,e3)]].T; T0,E1,E2,E3=A_.sum(0); g=np.random.default_rng(5); bs=[]
    for _ in range(2000): a=A_[g.integers(0,Rn,Rn)].sum(0); bs.append(((a[1]-a[2])/a[0],(a[2]-a[3])/a[0]))
    q=np.percentile(bs,[2.5,97.5],axis=0); out[name]=dict(r2_msg=1-E1/T0,gain_reader=(E1-E2)/T0,gain_pattern=(E2-E3)/T0,reader_lo=q[0,0],reader_hi=q[1,0],pattern_lo=q[0,1],pattern_hi=q[1,1],better=int((A_[:,3]<A_[:,2])[np.bincount(ri,kk,Rn)>=500].sum()),of=int((np.bincount(ri,kk,Rn)>=500).sum())); print(name,{k:round(v,4) for k,v in out[name].items()},flush=True)
json.dump(out,open('t3_words.json','w'),indent=1)
