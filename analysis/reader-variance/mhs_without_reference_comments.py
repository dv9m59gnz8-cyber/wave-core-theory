"""Second corpus without the comments that were rated by more than 100 annotators."""
import sys,json
s=open('mhs.py').read().split("if __name__")[0].split('\n'); i=[j for j,l in enumerate(s) if l.startswith('d=pd.read')][0]; s.insert(i+1,"n_=d.groupby('comment_id').comment_id.transform('size'); print('removed ratings',(n_>100).sum(),'comments',d[n_>100].comment_id.nunique()); d=d[n_<=100].reset_index(drop=True)"); exec('\n'.join(s))
for k in sys.argv[1:]: v,e=fit(d[k]); s=sum(v); json.dump(dict(item=k,message=v[0]/s,reader=v[1]/s,rest=v[2]/s),open(f'noref_{k}.json','w')); print(k,[round(float(x/s),3) for x in v],flush=True)
