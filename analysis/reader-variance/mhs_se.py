"""Model-based standard errors for t_mhs.csv from the curvature of the restricted likelihood at the estimate."""
import pandas as pd,numpy as np,scipy.linalg as sl,scipy.sparse as sp
src=open('mhs.py').read().split('if __name__')[0].replace('float32','float64'); a=src.index('    o=minimize'); src=src[:a]+'    return obj\n'
exec(src)
t=pd.read_csv('t_mhs.csv'); out=[]
for _,z in t.iterrows():
    f=fit(d[z['item']]); p=np.log([z.message/z.rest,z.reader/z.rest]); h=np.array([.04,.15]); F=lambda i,j: f(p+h*np.array([i,j]))
    c=F(0,0); H=np.array([[(F(1,0)-2*c+F(-1,0))/h[0]**2,(F(1,1)-F(1,-1)-F(-1,1)+F(-1,-1))/(4*h[0]*h[1])],[0,(F(0,1)-2*c+F(0,-1))/h[1]**2]]); H[1,0]=H[0,1]; V=np.linalg.inv(H/2)
    a,b=np.exp(p); s=1+a+b; J=np.array([[a*(1+b),-a*b],[-a*b,b*(1+a)]])/s**2; S=J@V@J.T; out.append((z['item'],S[0,0]**.5,S[1,1]**.5)); print(out[-1],flush=True); pd.DataFrame(out,columns=['item','message_se','reader_se']).to_csv('mhs_se.csv',index=False)
