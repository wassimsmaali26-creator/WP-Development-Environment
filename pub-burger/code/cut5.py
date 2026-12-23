import numpy as np,subprocess,json
SR=48000;P='/tmp/claude-0/s/569028874983/scratchpad/'
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',P+'voix/v.wav','-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).copy()
h=240;e=np.sqrt(np.convolve(x**2,np.ones(1200)/1200,'same'))[::h]
st=[0,1.72,3.18,4.52,6.12,6.94,7.76,9.30,10.96,12.60,14.18,15.38,16.76,18.24,19.24,20.44,21.66,22.88];en=[1.35,2.9,3.95,5.85,6.65,7.35,8.8,10.6,12.1,13.9,14.95,16.5,17.85,18.95,20.0,21.1,22.4,23.5]
T=[0,2.05,9.55]+[t+5 for t in(6.2,7.75,9.0,10.42,12.05,14.05,16.05,18.05,19.95,21.5,24.42,25.46,26.55,28.5,30.55)]
cut=[0]
for a,b in zip(en,st[1:]):
    i,j=int((a-.05)*SR/h),int((b+.06)*SR/h);cut.append((i+int(np.argmin(e[i:j])))*h)
cut.append(len(x));o=np.zeros(37*SR);L=[]
for k,t in enumerate(T):
    y=x[cut[k]:cut[k+1]].copy();q=np.sqrt(np.convolve(y**2,np.ones(480)/480,'same'));on=np.where(q>.02*q.max()*1.6)[0];a=max(0,on[0]-900);b=min(len(y),on[-1]+2400);y=y[a:b];r=np.sqrt((y[np.abs(y)>.1*np.abs(y).max()]**2).mean());y*=min(3.,.11/r)
    n=300;y[:n]*=np.linspace(0,1,n);y[-1800:]*=np.linspace(1,0,1800);i=int(t*SR);o[i:i+len(y)]+=y[:len(o)-i];L.append((t,round(t+len(y)/SR,2),round((cut[k]+a)/SR,2)))
for p,q in zip(L,L[1:]+[(37,)]):print(p,'CHEVAUCHE' if p[1]>q[0]+.03 else '')
o*=.9/np.abs(o).max();subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-',P+'making/vo5.wav'],input=o.astype(np.float32).tobytes())
