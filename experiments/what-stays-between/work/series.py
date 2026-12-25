#!/usr/bin/env python3
"""作りものの数列（人の記録ではない）。差だけが定常（A）／個別に定常（B）／互いに無関係（C），と，共通の要因に従う場合，一方だけが追随する場合。種は固定。"""
import numpy as np
K=.2; PHI=.8
def mutual(r,n,T,K=K):       # 互いに寄せ合う：隔たり g=y-x は AR(1)（係数 1-K），足した方は酔歩
    e=r.standard_normal((2,n,T)); x=np.zeros((n,T)); y=np.zeros((n,T))
    for t in range(1,T):
        g=y[:,t-1]-x[:,t-1]; x[:,t]=x[:,t-1]+K/2*g+e[0,:,t]; y[:,t]=y[:,t-1]-K/2*g+e[1,:,t]
    return x,y
def ar(r,n,T):
    e=r.standard_normal((n,T)); x=np.zeros((n,T)); x[:,0]=e[:,0]/np.sqrt(1-PHI**2)
    for t in range(1,T): x[:,t]=PHI*x[:,t-1]+e[:,t]
    return x
def walk(r,n,T):
    e=r.standard_normal((n,T)); e[:,0]=0; return e.cumsum(1)
def follow(r,n,T,K=K):   # 一方だけが他方へ寄る：x は独りで動き，y だけが差の K 倍を縮める
    x=walk(r,n,T); y=np.zeros((n,T)); e=r.standard_normal((n,T))
    for t in range(1,T): y[:,t]=y[:,t-1]+K*(x[:,t-1]-y[:,t-1])+e[:,t]
    return x,y
def shared(r,n,T):       # 互いに作用せず，同じ第三のものに引かれる
    w=walk(r,n,T); return w+ar(r,n,T),w+ar(r,n,T)
MAKE={'差だけが定常':mutual,'個別に定常':lambda r,n,T:(ar(r,n,T),ar(r,n,T)),'互いに無関係':lambda r,n,T:(walk(r,n,T),walk(r,n,T)),'共通の要因':shared,'一方だけの追随':follow}
def corr(x,y):
    a=x-x.mean(1,keepdims=True); b=y-y.mean(1,keepdims=True); return (a*b).sum(1)/np.sqrt((a*a).sum(1)*(b*b).sum(1))
def table(N=4000,T=1201):
    out={}
    for i,(k,f) in enumerate(MAKE.items()):
        x,y=f(np.random.default_rng(100+i),N,T); g=y-x
        out[k]=dict(own=x[:,1200].std()/x[:,300].std(), gap=g[:,1200].std()/g[:,300].std(), r=float((np.abs(corr(x[:,:300],y[:,:300]))>=.5).mean()),
                    rng={w:np.ptp(g[:,300:300+w],axis=1) for w in (10,300)})
    q={w:np.quantile(out['差だけが定常']['rng'][w],.95) for w in (10,300)}
    for v in out.values(): v['in']={w:float((v['rng'][w]<=q[w]).mean()) for w in (10,300)}
    return out
def vary(ks=(.05,.5),N=4000):
    """差を縮める割合 K を変えたとき，互いに無関係な組が基準以下に収まる割合"""
    x,y=MAKE['互いに無関係'](np.random.default_rng(200),N,601); g=y-x; o={}
    for k in ks:
        a,b=mutual(np.random.default_rng(201),N,601,k); h=b-a
        o[k]={w:float((np.ptp(g[:,300:300+w],axis=1)<=np.quantile(np.ptp(h[:,300:300+w],axis=1),.95)).mean()) for w in (10,300)}
    return o
def picture():
    """図15の三組。互いに無関係の組は，初めの100で相関が0.9以上，間の幅が9以下，その後に離れ，図の幅に収まる種を，種の順に探して最初のものを使う"""
    a=mutual(np.random.default_rng(7),1,300); b=(ar(np.random.default_rng(8),1,300),ar(np.random.default_rng(9),1,300))
    for s in range(100000):
        x,y=MAKE['互いに無関係'](np.random.default_rng(s),1,300)
        g=(y-x)[0]
        if corr(x[:,:100],y[:,:100])[0]>=.9 and np.ptp(g[:100])<=9 and abs(g[-1]-g[:100].mean())>=15 and np.ptp(g)<=36 and np.ptp(np.r_[x[0],y[0]+4])<=50: break
    return [('差だけが定常',a[0][0],a[1][0]),('個別に定常',b[0][0],b[1][0]),('互いに無関係',x[0],y[0])],s
if __name__=='__main__':
    o=table()
    for k,v in o.items(): print(k,'それぞれの広がりの比（1200／300）%.2f'%v['own'],'間の広がりの比 %.2f'%v['gap'],'相関の絶対値が0.5以上 %.0f％'%(100*v['r']),'間の動く幅が「差だけが定常」の95％点以下：10区切り %.0f％，300区切り %.0f％'%(100*v['in'][10],100*v['in'][300]))
    print('縮める割合を変えた場合',vary())
    p,s=picture(); print('図のCの種',s,[ (n,round(float(corr(x[None,:100],y[None,:100])[0]),2)) for n,x,y in p])
