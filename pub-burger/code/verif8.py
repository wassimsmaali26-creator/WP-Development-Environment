import numpy as np
from scipy.signal import butter,sosfiltfilt
Z=np.load('bus8.npz',allow_pickle=True);SR=48000;s=butter(3,[300,5000],'band',fs=SR,output='sos')
B={k:sosfiltfilt(s,Z[k],axis=0) for k in 'vYXW'}
db=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
o=[]
for t,n in sorted(map(tuple,Z['ev'])):
    a,b=max(0,int((t-.07)*SR)),int((t+.07)*SR);w=B['W'][a:b];r=B['v'][a:b]+B['Y'][a:b]+B['X'][a:b]
    o.append((round(t,2),n,round(db(w)-db(r),1),'VOIX' if db(B['v'][a:b])>-32 else '',round(db(w[:,0])-db(w[:,1]),0)))
for i in range(0,len(o),4):print('  '.join(f'{x[0]:5.2f} {x[1]:7s}{x[2]:+5.1f} g/d{x[4]:+3.0f} {x[3]:4s}|' for x in o[i:i+4]))
