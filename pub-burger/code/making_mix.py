import json,subprocess,os,numpy as np
from scipy.signal import butter,sosfilt
K=os.path.expanduser('~/.cache/banque-sons/sfx-kit/');S={s['id']:s for s in json.load(open(K+'sounds.json'))['sounds']};SR=48000;b=lambda n:n*60/124
END=36.2;N=int(SR*END);tt=np.arange(N)/SR
def load(p):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
X=np.zeros((N+SR*8,2),np.float32);cache={};used=[]
def c(t,i,g=0,r=1.):
    a=cache.setdefault(i,load(K+S[i]['file']))
    if r!=1:x=np.arange(0,len(a)-1,r);a=np.stack([np.interp(x,np.arange(len(a)),a[:,k]) for k in(0,1)],1)
    s=max(0,int((t-S[i]['sync']['at']/r)*SR));X[s:s+len(a)]+=a*10**(g/20);used.append(i)
def lu(x):
    r=subprocess.run(['ffmpeg','-nostats','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','ebur128','-f','null','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stderr.decode();return float(r.split('Integrated loudness:')[1].split('I:')[1].split('LUFS')[0])
R=np.random.default_rng(4);J=1.35;F=lambda ct:ct-5.0+24.35
c(.0,'bass-rumble-long',-10);c(.95,'reverse-whoosh-medium-strong',-7);c(J,'boom-hit-strong',-2);c(J+.02,'whoosh-medium-hard',-5);c(J+.05,'props-splash',-12);c(J+.1,'shimmer-long-soft',-13);c(J+.5,'bass-sub-drop-long',-8)
for k in range(9):c(J+.12+k*.09,'foley-fabric-touch' if k%2 else 'pop-small-out',-14,.8+.07*k)
c(3.75,'whoosh-slow-medium',-6);c(5.75,'impact-medium-soft',-8)
c(6.4,'digital-scan-clear',-9);c(6.75,'pop-medium-in',-9);c(8.2,'swish-medium',-9);c(8.35,'pop-medium-in',-9,1.12);c(9.6,'swish-soft',-9)
c(10.2,'whoosh-slow-hard',-3);c(10.7,'impact-heavy-soft',-6);c(12.4,'pop-large-in',-8)
for k,t in enumerate((12.7,14.35,15.95,17.55)):c(t-.05,'click-toggle-on-firm',-5);c(t,'whoosh-fast-medium',-8);c(t+.1,'tone-step-%d'%(k+1),-9)
c(13.5,'swish-soft',-9);c(14.8,'transform-fill',-12);c(16.1,'digital-power-up',-11);c(18.0,'data-progress-long',-13);c(19.7,'tone-ding-mid',-10)
c(20.1,'whoosh-fast-soft',-8);c(20.75,'pop-large-bubble',-6)
for k in range(5):c(22.75+.27*k,'pop-medium-in',-7,.9+.08*k);c(22.75+.27*k,'click-snap-soft',-9)
c(24.35,'riser-1s-strong',-8);c(24.4,'whoosh-medium-hard',-3);c(24.75,'boom-hit-medium',-5)
c(F(8.0),'whoosh-slow-medium',-4);c(F(9.6),'riser-2s-soft',-10);c(F(10.45),'whoosh-medium-hard',-5)
for k in range(10):c(F(11.35+.07*k),'click-latch-firm',-7,.9+.03*k)
c(F(11.4),'cinematic-slam-big',-5)
for k,u in enumerate((.2,.6,1.0)):c(F(11.9)+u,'impact-light-firm',-9,1+.08*k)
c(F(12.4),'cinematic-drum-big',-3);c(F(12.4),'bass-sub-drop-long',-8);c(34.55,'pop-large-in',-7);c(34.65,'shimmer-short-soft',-11)
X=X[:N]
# gresillement : souffle filtre + milliers de petits eclats ; conduit ; neon
f=lambda x,a,z:sosfilt(butter(2,[a,z],'band',fs=SR,output='sos'),x,axis=0)
env=lambda p:np.interp(tt,[a for a,_ in p],[v for _,v in p])[:,None]
w=R.standard_normal((N,2));sl=np.repeat(np.interp(np.arange(N)/SR,np.arange(0,END+1,.05),.6+.4*R.random(int((END+1)/.05)+1)[:len(np.arange(0,END+1,.05))])[:,None],2,1)
siz=f(w,3200,11000)*.10*sl;cr=np.zeros((N,2));n=int(END*170);p=R.integers(0,N-400,n);amp=R.pareto(2.2,n)*.05;d=np.exp(-np.arange(300)/45)
for a,b_,q in zip(p,amp,R.random(n)):cr[a:a+300]+=(R.standard_normal(300)*d*min(b_,.8))[:,None]*[[1-q*.6,.4+q*.6]]
siz=siz+f(cr,1500,9000)*1.2;siz*=env([(24.3,0),(24.9,.5),(25.3,1),(F(7.5),1),(F(8.4),0)])*1.1
air=f(w[::-1],120,900)*env([(F(7.8),0),(F(8.6),.12),(F(9.8),.34),(F(10.4),0)])
bz=np.sign(np.sin(2*np.pi*100*tt))*.5+np.sin(2*np.pi*200*tt)*.4;bz=f(np.stack([bz,bz],1),180,2600)*env([(F(11.35),0),(F(11.4),.05),(F(12.2),.018),(34.6,.012),(36,0)])
amb=f(w,150,700)*env([(0,.02),(9.7,.02),(10.4,0),(36,0)])
m=load('../mus/623.mp3');s0=24.4-15.48;pad=int(s0*SR);m=np.concatenate([np.zeros((pad,2),np.float32),m])[:N];m*=env([(0,0),(s0,0),(s0+.6,1),(24.0,.9),(24.38,.25),(24.4,1.1),(F(10.3),1),(34.6,.9),(36.1,0)])
v=load('vo.wav');v=np.pad(v,((0,max(0,N-len(v))),(0,0)))[:N];v=sosfilt(butter(2,85,'high',fs=SR,output='sos'),v,axis=0)
e=np.convolve(np.abs(v[:,0]),np.ones(4800)/4800,'same');dk=np.convolve(np.where(e>.012,.58,1),np.ones(7200)/7200,'same')[:,None]
v*=10**((-15.5-lu(v))/20);m*=10**((-21-lu(m))/20)*dk;X*=10**((-19-lu(X))/20)*(.4+.6*dk)
y=v+m+X+(siz+air+bz+amb)*(.5+.5*dk)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','acompressor=threshold=-16dB:ratio=2:attack=8:release=120,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000','mix.wav'],input=y.astype(np.float32).tobytes())
z=load('mix.wav');print(lu(z),len(used),'cues');print([round(20*np.log10(np.sqrt((z[int(a*SR):int((a+1)*SR)]**2).mean())+1e-9),1) for a in range(36)])
print('gres',20*np.log10(np.abs(siz).max()),20*np.log10(np.sqrt((siz[26*SR:27*SR]**2).mean())))
