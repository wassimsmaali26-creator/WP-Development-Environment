import subprocess,numpy as np
from scipy.signal import butter,sosfilt
SR=48000;END=37;N=int(SR*END);tt=np.arange(N)/SR
def load(p,af=None):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p]+(['-af',af] if af else [])+['-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
def lu(x):
    r=subprocess.run(['ffmpeg','-nostats','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','ebur128','-f','null','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stderr.decode();return float(r.split('Integrated loudness:')[1].split('I:')[1].split('LUFS')[0])
flt=lambda x,f,k,n=2:sosfilt(butter(n,f,k,fs=SR,output='sos'),x,axis=0)
R={};real=lambda n:R.setdefault(n,load(f'../sfx/real/{n}.ogg'))
X=np.zeros((N+SR*12,2));used=set()
# place l'extrait [a,b] du son n pour que son pic tombe pile sur t ; niveau = crete en dB
def hit(t,n,db,a=0,b=None,rate=1.,pre=None,fo=.05,hp=None,lp=None):
    x=real(n)[int(a*SR):int(b*SR) if b else None].copy()
    if rate!=1:i=np.arange(0,len(x)-1,rate);x=np.stack([np.interp(i,np.arange(len(x)),x[:,k]) for k in(0,1)],1)
    pk=int(np.abs(x).max(1).argmax());
    if pre is not None:s0=max(0,pk-int(pre*SR));x=x[s0:];pk-=s0
    x*=10**(db/20)/np.abs(x).max();k=min(len(x),int(fo*SR));x[-k:]*=np.linspace(1,0,k)[:,None];q=min(96,len(x));x[:q]*=np.linspace(0,1,q)[:,None]
    if hp:x=flt(x,hp,'high')
    if lp:x=flt(x,lp,'low')
    s=int(t*SR)-pk
    if s<0:x=x[-s:];s=0
    X[s:s+len(x)]+=x[:len(X)-s];used.add(n)
def bed(n,a,env,db):
    x=real(n)[int(a*SR):]
    if len(x)<N:x=np.concatenate([x]*(N//len(x)+1))
    x=x[:N]/np.sqrt((x**2).mean());X[:N]+=x*10**(db/20)*np.interp(tt,[p for p,_ in env],[v for _,v in env])[:,None];used.add(n)
C=lambda c:np.interp(c,[5.05,7.4,8.2,10.2,11,12.4,14.4],[24,26,27,28.5,29.2,30.4,33])
hit(1.0,'swoosh',-9);hit(1.02,'boom',-3,b=3.0,fo=1);hit(1.05,'splash',-9,b=.9);hit(1.1,'bass',-9,b=3,fo=1.5)
# --- le vol
hit(2.95,'whoosh15',-7,a=1.4,b=4,pre=.9,fo=1);bed('duct',4,[(2.7,0),(3.4,1),(4.6,1.2),(5.4,.8),(7.6,.8),(8.6,1.3),(9,0)],-25)
hit(3.95,'swing',-7,rate=.7);hit(4.15,'swoosh',-9,rate=.85);hit(4.2,'splash',-15,b=.9);hit(4.0,'bass',-13,b=2,fo=1)
hit(4.82,'qwoosh',-5,rate=.72);hit(4.85,'boom',-11,b=1.6,rate=1.2,fo=.8);hit(4.9,'mpop',-15,rate=.7)
hit(5.2,'swing',-5,rate=1.05);hit(5.75,'swoosh',-11,rate=.7);hit(6.45,'slide',-12,rate=.8);hit(7.1,'qwoosh',-12,rate=.6);hit(7.15,'splash',-19,b=.9,rate=1.2)
hit(8.3,'whoosh15',-7,a=1.4,b=4,pre=1.1,rate=.9,fo=1)
hit(9.0,'impact',-8,a=1.0,b=4,pre=.05,fo=1.5);hit(9.0,'boom',-6,b=2,fo=1);hit(9.5,'mpop',-10);hit(10.0,'boom',-8,b=1.2,rate=1.25,fo=.6);hit(10.7,'slide',-12)
hit(11.02,'slide',-8);hit(11.5,'mpop',-10);hit(12,'mpop',-10,rate=1.12)
for t in(12.0,12.6,13.1,13.6):hit(t+.08,'swing',-10,rate=.8+.1*(t%1))
hit(14,'hit1',-3,a=.9,b=3.5,pre=.5,fo=1);hit(14,'boom',-5,b=2,fo=1)
hit(15.3,'whoosh15',-7,a=1.4,b=4,pre=.7,fo=1);hit(15.85,'bass',-11,b=2,fo=1)
for k in range(12):hit(17+k*.5,'uiclick' if k%4 else 'key',-8 if k%4 else -5,rate=1+.03*(k%4));
for t in(17,19,21,23):hit(t+.05,'swing',-10);hit(t+.03,'boom',-16,b=.8,rate=1.5,fo=.4)
for t in(23.4,23.9,24.4):hit(t,'qwoosh',-14,rate=1.2)
hit(25.1,'qwoosh',-9);hit(25.5,'mpop',-8)
for k in range(6):hit(26+k*.5,'shutter',-6,a=0,b=.35,rate=1+.03*k);hit(26+k*.5,'swing',-9,rate=.85+.07*k)
hit(29,'slam',-4,a=.6,b=5.5,pre=1.9,fo=1.8);hit(29.2,'whoosh15',-9,a=1.4,b=4,pre=.5)
hit(29.35,'hob',-7,a=1.2,b=3.5,pre=.35,fo=1)
bed('steak2',.4,[(28.9,0),(29.4,.7),(30.2,1),(31.2,1),(32.1,0)],-21);bed('steak',3,[(29.2,0),(29.8,1),(31.3,1),(32,0)],-26)
hit(32,'qwoosh',-9,rate=.7);bed('duct',4,[(31.5,0),(32.3,1),(33.2,1.5),(33.5,0)],-25);hit(33.45,'whoosh15',-5,a=1.4,b=4.2,pre=1.5,fo=1);hit(33.5,'impact',-6,a=1.0,b=5,pre=.05,fo=2);hit(33.52,'boom',-4,b=3,fo=1.5)
for k,t in enumerate((34,34.5,35)):hit(t,'mpop',-7,rate=.8+.12*k);hit(t,'bass',-13,b=.8,fo=.4)
hit(35.5,'boom',-7,b=2,fo=1.2);hit(35.5,'plop',-9);hit(36,'mpop',-11,rate=1.3)
X=X[:N]
# musique 121 -> 120 : on cale le premier temps, puis on decoupe par mesures
m=load('../mus/132.mp3','atempo=0.9917355');mo=m.mean(1);h=240;e=np.sqrt((flt(mo,150,'low')[:len(mo)//h*h].reshape(-1,h)**2).mean(1));o=np.maximum(0,np.diff(e));per=SR*.5/h
ph=max(range(int(per)),key=lambda p:sum(o[int(round(p+k*per))] for k in range(8,110)));b0=ph*h/SR
lv=[round(float(20*np.log10(np.sqrt((m[int((b0+i*2)*SR):int((b0+i*2+2)*SR)]**2).mean())+1e-6)),1) for i in range(28)];print('phase',round(b0,3),'mesures',lv)
bar=lambda n,t0,t1:(b0+n*2,t0,t1)
Y=np.zeros((N,2))
def put(src,t0,t1,g=0,lp=None):
    x=m[int(src*SR):int((src+t1-t0)*SR)].copy()
    if lp:x=flt(x,lp,'low')
    k=int(.012*SR);x[:k]*=np.linspace(0,1,k)[:,None];x[-k:]*=np.linspace(1,0,k)[:,None];s=int(t0*SR);x=x[:N-s];Y[s:s+len(x)]+=x*10**(g/20)
D=next(i for i in range(3,20) if lv[i]>lv[0]+3.5)
B=lambda n:b0+2*n
put(B(0),0,.94,-9,300);put(B(0)+1,1,3,-3,900);put(B(1),3,5,-4,420);put(B(2),5,7,-4,650);put(B(3),7,8.92,-3,1500);put(B(0)+1,9,11,-3,1100)
put(B(2)+1.5,11,13.94,-2,1500);put(B(1),15,17,-2,700);put(B(2),17,25,0);put(B(1),25,26,-3,500);put(B(D-2),26,28.75,1)
put(B(D),29,33.42,-3);put(B(0),33.5,35.44,-7,900);put(B(1),35.5,37,-5,1600);Y*=np.interp(tt,[0,35.8,36.95],[1,1,0])[:,None]
v=load('vo5.wav');v=np.pad(v,((0,max(0,N-len(v))),(0,0)))[:N];v=flt(v,95,'high');v=v+.2*flt(v,4000,'high')
rv=np.random.default_rng(1).standard_normal((int(.35*SR),2))*np.exp(-np.arange(int(.35*SR))/(.07*SR))[:,None]
from scipy.signal import fftconvolve
w=np.stack([fftconvolve(v[:,k],rv[:,k])[:N] for k in(0,1)],1);v=v+w*.10*np.abs(v).max()/np.abs(w).max()*2
e=np.convolve(np.abs(v[:,0]),np.ones(4800)/4800,'same');dk=np.convolve(np.where(e>.012,.5,1),np.ones(9600)/9600,'same')[:,None]
v*=10**((-16-lu(v))/20);Y*=10**((-18-lu(Y))/20)*dk;X*=10**((-18-lu(X))/20)*(.55+.45*dk)
y=v+Y+X
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','acompressor=threshold=-14dB:ratio=2:attack=12:release=140,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000','mix5.wav'],input=y.astype(np.float32).tobytes())
z=load('mix5.wav');print('LUFS',lu(z),'pic',round(float(20*np.log10(np.abs(z).max())),1));print([int(round(float(20*np.log10(np.sqrt((z[int(a*SR):int((a+1)*SR)]**2).mean())+1e-9)))) for a in range(37)]);print(sorted(used))
