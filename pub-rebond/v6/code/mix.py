import json,subprocess,os,numpy as np
from scipy.signal import butter,sosfilt
K=os.path.expanduser('~/.cache/banque-sons/sfx-kit/');S={s['id']:s for s in json.load(open(K+'sounds.json'))['sounds']};SR=48000;b=lambda n:n*60/124
END=b(56);N=int(SR*END);tt=np.arange(N)/SR
def load(p):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
X=np.zeros((N+SR*8,2),np.float32);cache={};used=[]
def c(t,i,g=0,r=1.):
    a=cache.setdefault(i,load(K+S[i]['file']))
    if r!=1:x=np.arange(0,len(a)-1,r);a=np.stack([np.interp(x,np.arange(len(a)),a[:,k]) for k in(0,1)],1)
    s=max(0,int((t-S[i]['sync']['at']/r)*SR));X[s:s+len(a)]+=a*10**(g/20);used.append(i)
I=[b(2),b(5),b(8),b(11)];P=b(24);Cut=15.44;Pr=b(41.6);F=b(44)
c(.12,'whoosh-medium-soft',-6);c(.10,'pop-medium-in',-10);c(.6,'whoosh-fast-soft',-9)
for k,t in enumerate(I): c(t,'impact-medium-firm',-3,1+.06*k);c(t,'bass-808-short',-7,1+.06*k);c(t,'pop-medium-bubble',-10,1+.08*k)
c(I[1]+.2,'whoosh-fast-medium',-8)
for j in range(8): c(I[1]+.08+j*.105,'keyboard-letter-soft',-9,.95+.04*(j%3))
c(3.3,'swish-medium',-8);c(3.5,'move-zoom-out',-10)
for j in range(6): c(I[2]+.08+j*.05,'pop-small-in',-13,.9+.07*j)
c(4.27,'whoosh-fast-soft',-10);c(5.15,'whoosh-medium-medium',-5);c(I[3]+.12,'transform-stretch',-12)
c(5.77,'click-button-firm',-4);c(5.95,'notification-success-soft',-9);c(6.5,'whoosh-medium-medium',-5);c(6.44,'pop-medium-out',-9)
c(6.95,'pop-large-bubble',-8);c(7.3,'swish-soft',-11);c(7.6,'whoosh-fast-soft',-9);c(b(15.45),'click-snap-soft',-9)
c(8.05,'swish-soft',-10);c(8.45,'swish-medium',-9);c(9.45,'whoosh-slow-medium',-3);c(9.6,'bass-sub-drop-short',-7)
c(10.3,'pop-medium-in',-10);c(10.79,'whoosh-fast-soft',-9);c(11.4,'pop-small-in',-11);c(P,'riser-2s-strong',-7)
c(P,'boom-hit-strong',-1);c(P,'bass-sub-drop-medium',-5);c(P+.02,'shimmer-long-sparkle',-9);c(P+.6,'whoosh-slow-soft',-9)
c(b(27)+.18,'whoosh-medium-medium',-5)
for j in range(3): c(13.72+j*.12,'foley-card-slide',-5,1+.06*j);c(13.8+j*.12,'pop-small-in',-12,1+.1*j)
c(Cut-.26,'whoosh-fast-medium',-6);c(Cut,'props-scissors',-3);c(Cut,'impact-light-hard',-6);c(Cut+.4,'faller-1s-soft',-14)
for j in range(7): c(b(34)-.08+j*.04,'pop-small-bubble',-13,.85+.08*j)
c(b(34)+.4,'move-spring',-8);c(b(35.45),'whoosh-fast-medium',-7)
for k,j in enumerate((36,37,38)): c(b(j),'tone-step-%d'%(1+2*k),-5);c(b(j),'impact-light-soft',-7,1+.08*k)
c(18.62,'whoosh-medium-medium',-5);c(19.15,'impact-medium-soft',-6);c(19.16,'pop-large-in',-9);c(19.74,'pop-small-in',-12)
c(Pr,'click-button-firm',-3);c(Pr+.05,'notification-message-out-clear',-8);c(Pr+.35,'whoosh-medium-hard',-6)
c(F,'cinematic-drum-big',-3);c(F,'bass-sub-drop-long',-7);c(b(45),'impact-light-firm',-5,1.05);c(b(45),'pop-medium-bubble',-9);c(b(46),'tone-ding-mid',-7);c(b(46),'click-snap-soft',-9);c(b(46.5),'click-tap-soft',-13)
c(22.74,'pop-small-in',-14);c(23.71,'whoosh-fast-soft',-13);c(b(52)+.05,'pop-large-in',-7);c(b(52)+.1,'shimmer-short-soft',-10)
X=X[:N]
m=load('../mus/623.mp3');o=int(b(8)*SR);m=m[o:o+N]
w=np.interp(tt,[0,P-.02,P,99],[1,1,0,0])[:,None];lpf=sosfilt(butter(2,900,fs=SR,output='sos'),m,axis=0)
m=m*(1-w)+(lpf*.8+m*.2)*w
g=np.interp(tt,[0,.25,P-.35,P-.3,P-.01,P,b(41.9),b(42.05),F-.01,F,END-1.6,END],[.0,1,1,.35,.35,1.25,1.25,0,0,1.1,1,0]);m=m*g[:,None]
v=load('vo.wav');v=np.pad(v,((0,max(0,N-len(v))),(0,0)))[:N];v=sosfilt(butter(2,85,'high',fs=SR,output='sos'),v,axis=0)
def lu(x):
    r=subprocess.run(['ffmpeg','-nostats','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','ebur128','-f','null','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stderr.decode();return float(r.split('Integrated loudness:')[1].split('I:')[1].split('LUFS')[0])
e=np.convolve(np.abs(v[:,0]),np.ones(4800)/4800,'same');d=np.convolve(np.where(e>.012,.62,1),np.ones(7200)/7200,'same')[:,None]
v*=10**((-15.5-lu(v))/20);m*=10**((-20.5-lu(m))/20)*d;X*=10**((-19-lu(X))/20)*(.35+.65*d)
y=v+m+X
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','acompressor=threshold=-16dB:ratio=2:attack=8:release=120,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000','mix.wav'],input=y.astype(np.float32).tobytes())
print(lu(load('mix.wav')),len(used),'cues')
