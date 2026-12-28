"""Latent-scale version of the shares (threshold model), prevalence check, spread of reader tendencies, counts used in the paper."""
from core import *; from reml import *; from scipy.stats import norm,multivariate_normal as mvn,spearmanr; from scipy.optimize import brentq; import json
t=pd.read_csv('t1.csv'); st=json.load(open('t4_stab.json'))
def lat(p,s):   # equal-reader / equal-message correlation on the normal scale that gives covariance s*p(1-p)
    z=norm.ppf(p); f=lambda q:mvn.cdf([z,z],mean=[0,0],cov=[[1,q],[q,1]])-(p*p+s*p*(1-p)); return brentq(f,1e-6,.9995)
b=t[~t.k.isin(['val'])].copy(); b['message_latent']=[lat(p,s) for p,s in zip(b.rate,b.message)]; b['reader_latent']=[lat(p,s) for p,s in zip(b.rate,b.reader)]
b.to_csv('t7.csv',index=False); print(b[['k','rate','message','reader','message_latent','reader_latent']].round(3).to_string())
e=b[b.k.isin(EMO)]; print('rate vs share',spearmanr(e.rate,e.message),'raw vs latent',spearmanr(e.message,e.message_latent)); e=e.assign(st=e.k.map(st)); print('stability vs reader share',spearmanr(e.st,e.reader),e.st.describe())
d=load(); print('ratings',len(d),'messages',d.id.nunique(),'readers',d.rater_id.nunique(),'unclear',d.unclear.sum()); u=d[d.unclear==0]; print('kept',len(u),u.id.nunique(),u.rater_id.nunique()); c=u.rater_id.value_counts(); print(c.describe(),(c>=200).sum())
big=c[c>=200].index; m=u.id.astype('category').cat.codes.values; R=u.rater_id.astype('category'); 
for k in('neutral','neg','val','annoyance','gratitude'):
    o=Crossed(m,R.cat.codes.values); o.fit(u[k]); x=pd.Series(o.u+o.mu,index=R.cat.categories).reindex(big); print(k,x.quantile([0,.1,.5,.9,1]).round(3).to_dict())
print('ratings per message',u.groupby('id').size().value_counts().to_dict(),'labels per rating',u[EMO].sum(axis=1).value_counts(normalize=True).round(4).to_dict())
q=pd.read_parquet('data/mhs.parquet',columns=['comment_id','annotator_id']); a=q.comment_id.value_counts(); print('mhs',len(q),len(a),(a==1).sum(),a.median(),a.max(),q.annotator_id.value_counts().describe()[['min','50%','max']].to_dict())
