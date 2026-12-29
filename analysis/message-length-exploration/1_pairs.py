"""Pairs of readers per message, with the correction for added raters; saves pairs.npz and msg.csv."""
from core import *; import itertools,hashlib,zlib
from feat import *
d=load(); L=d[EMO].values.astype(bool); val=d.val.values; unc=d.unclear.values; rid=d.rater_id.values
G=d.assign(ix=np.arange(len(d))).groupby('id').ix.apply(np.array); rows=[]; ids=[]; ex=0
for m,ix in G.items():
    n=len(ix)
    if n==3: T=[tuple(ix)]
    elif n==5:
        T=[t for t in itertools.combinations(ix,3) if not any((L[a]&L[b]).any() for a,b in itertools.combinations(t,2))]
        if not T: ex+=1; continue
    else: ex+=1; continue
    W={}
    for t in T:
        p=[(a,b) for a,b in itertools.combinations(t,2) if not(unc[a] or unc[b])]
        for q in p: W[q]=W.get(q,0)+1/len(p)
    if not W: ex+=1; continue
    s=sum(W.values()); k=len(ids); ids.append(m)
    for (a,b),v in W.items(): rows.append((k,rid[a],rid[b],v/s,val[a],val[b]))
R=np.array(rows,float); tx=d.drop_duplicates('id').set_index('id').text.reindex(ids).fillna('')
half=np.array([zlib.crc32(i.encode())%2 for i in ids]); f=feats(tx); f.insert(0,'half',half); f.insert(0,'text',tx.values); f.insert(0,'id',ids)
dis=(R[:,4]!=R[:,5]); opp=R[:,4]*R[:,5]==-1; k=R[:,0].astype(int)
f['dis']=np.bincount(k,R[:,3]*dis); f['opp']=np.bincount(k,R[:,3]*opp); f['one']=f.dis-f.opp; f['mean']=np.bincount(k,R[:,3]*(R[:,4]+R[:,5])/2)
f.to_csv('msg.csv',index=False); np.savez('pairs.npz',R=R); print('messages',len(f),'excluded',ex,'half B',half.sum()); print(f.dis.mean(),f.opp.mean(),f.one.mean())
