import pandas as pd,numpy as np,json,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#bbbbbb','text.color':'#191919','axes.labelcolor':'#191919','xtick.color':'#444','ytick.color':'#191919','svg.fonttype':'path','axes.titlesize':10})
B,O,A,G='#257de0','#f47230','#00b894','#d9d9d9'
NM={'val':'VALENCE (−1, 0, +1)','pos':'ANY POSITIVE LABEL','neg':'ANY NEGATIVE LABEL','amb':'ANY AMBIGUOUS LABEL','love':'affection*'}; nm=lambda k:NM.get(k,k)
import os; os.makedirs('fig',exist_ok=True)
def save(f,n): f.savefig(f'fig/{n}.svg',bbox_inches='tight'); f.savefig(f'fig/{n}.png',dpi=200,bbox_inches='tight',facecolor='white'); plt.close(f)
t=pd.read_csv('jack.csv'); e=t[~t.k.isin(['val','pos','neg','amb'])].sort_values('message'); g=t[t.k.isin(['val','pos','neg','amb'])].iloc[::-1]
q=pd.concat([e,g]); y=np.r_[np.arange(len(e)),len(e)+.8+np.arange(4)]
f,a=plt.subplots(figsize=(7,7.6)); 
a.barh(y,q.message,color=B,height=.72,label='Message',edgecolor='white',lw=1.2); a.barh(y,q.reader,left=q.message,color=O,height=.72,label='Reader tendency',edgecolor='white',lw=.8); a.barh(y,q.rest,left=q.message+q.reader,color=G,height=.72,label='Rest: this reader with this message, and noise',edgecolor='white',lw=1.2)
for i,(m,r) in zip(y,zip(q.message,q.reader)): a.text(m-.01 if m>.12 else m-.005,i,f'{m:.2f}'.lstrip('0'),ha='right',va='center',color='white',fontsize=7.5); a.text(1.012,i,f'{r:.3f}'.lstrip('0'),va='center',fontsize=7.5)
a.text(1.012,y[-1]+1,'reader',fontsize=7.5,va='center'); a.set_yticks(y,[nm(k) for k in q.k],fontsize=8.5); a.set_xlim(0,1); a.set_ylim(-.6,y[-1]+1.4); a.set_xlabel('Share of the variance between single ratings'); a.legend(loc='upper center',bbox_to_anchor=(.45,-.07),ncol=3,frameon=False,fontsize=8.5); a.tick_params(length=0); a.spines['left'].set_visible(False); save(f,'fig1')
st=json.load(open('t4_stab.json')); e=t[t.k.isin(st)&(t.k!='val')]; f,a=plt.subplots(figsize=(6.2,3.9)); x=[st[k] for k in e.k]; a.scatter(x,e.reader*100,s=34,color=B,edgecolor='white',lw=1.2,zorder=3)
v=t[t.k=='val'].iloc[0]; a.scatter([st['val']],[v.reader*100],s=52,color=O,edgecolor='white',lw=1.2,zorder=4)
off={'neutral':(-7,0,'right'),'embarrassment':(-7,3,'right'),'approval':(-7,0,'right'),'relief':(7,0,'left'),'gratitude':(0,9,'center')}
for k,(dx,dy,h) in off.items(): z=e[e.k==k].iloc[0]; a.annotate(k,(st[k],z.reader*100),(dx,dy),textcoords='offset points',ha=h,va='center',fontsize=8.5)
a.annotate('valence',(st['val'],v.reader*100),(0,-10),textcoords='offset points',fontsize=8.5,ha='center',va='center',weight='bold'); a.set_xlim(.74,1.005); a.set_ylim(-.6,12); a.grid(axis='y',color='#eeeeee',zorder=0); a.set_xlabel('Agreement of the same reader’s tendency across two halves of the messages (r)'); a.set_ylabel('Variance due to the reader (%)'); a.tick_params(length=0); save(f,'fig2')
f,a=plt.subplots(figsize=(6.2,3.9)); n=np.arange(1,41); m=t.set_index('k').message
for k,c,lab in (('gratitude',B,'gratitude'),('val','#191919','valence'),('anger',A,'anger'),('annoyance',O,'annoyance')): s=m[k]; w=n*s/(n*s+1-s); a.plot(n,w,color=c,lw=2); a.text(40.6,w[-1]+(-.004 if k=='val' else .026 if k=='gratitude' else -.026 if k=='anger' else 0),lab,va='center',fontsize=9); i=np.argmax(w>=.8); a.plot(n[i],w[i],'o',color=c,ms=7,mec='white',mew=1.2); a.annotate(str(n[i]),(n[i],w[i]),(0,8),textcoords='offset points',ha='center',fontsize=8.5)
a.axhline(.8,color='#999',lw=.8,ls=(0,(4,3))); a.set_xlim(0,40.5); a.set_ylim(0,1); a.set_xlabel('Number of readers averaged'); a.set_ylabel('Reliability of the average'); a.grid(axis='y',color='#eeeeee'); a.tick_params(length=0); save(f,'fig4')
p=json.load(open('t3.json')); ks=[k for k in e.k]; ks=sorted(ks,key=lambda k:p[k]['gain_pattern']); f,a=plt.subplots(figsize=(6.4,6.6)); y=np.arange(len(ks)+3); L=['PLACEBO_curiosity','PLACEBO_neutral','PLACEBO_val']+ks
for i,k in enumerate(L):
    z=p[k]; c=G if k[0]=='P' and k.startswith('PLA') else B; c='#8a8a8a' if c==G else c; a.plot([z['pattern_lo']*100,z['pattern_hi']*100],[i,i],color=c,lw=2,solid_capstyle='round'); a.plot(z['gain_pattern']*100,i,'o',color=c,ms=7,mec='white',mew=1.2)
a.axvline(0,color='#999',lw=.9); a.set_yticks(y,[('identities shuffled: '+nm(k[8:]).replace('VALENCE (−1, 0, +1)','valence')) if k.startswith('PLA') else nm(k) for k in L],fontsize=8.5); a.set_xlabel('Gain in out-of-sample explained variance from reader-specific weights\n(percentage points, 95% interval over readers)'); a.grid(axis='x',color='#eeeeee'); a.tick_params(length=0); a.spines['left'].set_visible(False); save(f,'fig3')
