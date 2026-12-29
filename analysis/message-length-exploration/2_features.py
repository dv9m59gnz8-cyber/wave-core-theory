import sys; from feat import *
import json
f=pd.read_csv('msg.csv',keep_default_na=False); R=np.load('pairs.npz')['R']; k=R[:,0].astype(int); X0=['len']+[a for a,_,_ in F]+['posw','negw','both']
Y=np.c_[R[:,4]!=R[:,5],R[:,4]*R[:,5]==-1]; Y=np.c_[Y,Y[:,0]&~Y[:,1]].astype(float); X=np.c_[np.ones(len(f)),f[X0].values.astype(float)]; h=f.half.values
def est(sel,wp):  # sel: message mask; wp: pair weights
    wm=np.bincount(k,wp,len(f)); ok=sel&(wm>0); y=np.stack([np.bincount(k,wp*Y[:,j],len(f)) for j in range(3)],1)[ok]/wm[ok][:,None]; A=X[ok]; return np.linalg.solve(A.T@A,A.T@y)
def full(sel):
    b=est(sel,R[:,3]); rs=np.unique(R[:,1:3]); J=np.array([est(sel,R[:,3]*(R[:,1]!=r)*(R[:,2]!=r)) for r in rs]); n=len(J); v=(n-1)/n*((J-J.mean(0))**2).sum(0)
    g=np.random.default_rng(3).integers(0,40,len(f)); J=np.array([est(sel&(g!=q),R[:,3]) for q in range(40)]); v+=39/40*((J-J.mean(0))**2).sum(0); return b,v**.5
o={}
for nm,s in(('A',h==0),('B',h==1),('all',h>=0)): o[nm]=full(s)
T=pd.DataFrame({'f':X0,'n':[int(f[c].sum()) if c!='len' else len(f) for c in X0]})
for nm in o:
    for j,q in enumerate(('dis','opp','one')): T[f'{q}_{nm}']=100*o[nm][0][1:,j]; T[f'{q}_{nm}_se']=100*o[nm][1][1:,j]
T['raw']=[100*(f.dis[f[c]==1].mean()-f.dis[f[c]==0].mean()) if c!='len' else np.nan for c in X0]; T['rate']=[100*f.dis[f[c]==1].mean() if c!='len' else np.nan for c in X0]
T.to_csv('coef.csv',index=False); print(T[['f','n','dis_A','dis_B','dis_B_se','opp_B','opp_B_se','one_B','one_B_se','raw','rate']].round(1).to_string())
q=pd.cut(2**f.len,[0,2,4,6,8,10,15,20,30,99]); print(f.groupby(q,observed=True)[['dis','opp','one']].agg(['mean','size']).round(3).to_string())
