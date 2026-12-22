import subprocess,numpy as np
from scipy.signal import butter,sosfilt
SR=48000;END=35;N=int(SR*END);tt=np.arange(N)/SR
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
hit(2.2,'slide',-14);hit(3.2,'qwoosh',-12)
for k in range(4):hit(3.5+k*.5,'mpop',-9,rate=1+.09*k);hit(3.5+k*.5,'uiclick',-14)
hit(5.5,'boom',-9,b=1.2,rate=1.25,fo=.6);hit(6.02,'slide',-8);hit(6.5,'mpop',-10);hit(7,'mpop',-10,rate=1.12)
for t in(7.0,7.6,8.1,8.6):hit(t+.08,'swing',-10,rate=.8+.1*(t%1))
hit(9,'hit1',-3,a=.9,b=3.5,pre=.5,fo=1);hit(9,'boom',-5,b=2,fo=1)
hit(10.3,'whoosh15',-7,a=1.4,b=4,pre=.7,fo=1);hit(10.85,'bass',-11,b=2,fo=1)
for k in range(12):hit(12+k*.5,'uiclick' if k%4 else 'key',-8 if k%4 else -5,rate=1+.03*(k%4));
for t in(12,14,16,18):hit(t+.05,'swing',-10);hit(t+.03,'boom',-16,b=.8,rate=1.5,fo=.4)
for t in(18.4,18.9,19.4):hit(t,'qwoosh',-14,rate=1.2)
hit(20.1,'qwoosh',-9);hit(20.5,'mpop',-8)
for k in range(6):hit(21+k*.5,'shutter',-6,a=0,b=.35,rate=1+.03*k);hit(21+k*.5,'swing',-9,rate=.85+.07*k)
hit(24.0,'slam',-4,a=.6,b=5.5,pre=1.9,fo=1.8);hit(24.2,'whoosh15',-9,a=1.4,b=4,pre=.5)
hit(24.35,'hob',-7,a=1.2,b=3.5,pre=.35,fo=1)
bed('steak2',.4,[(23.9,0),(24.4,.7),(25.2,1),(26.2,1),(27.1,0)],-21);bed('steak',3,[(24.2,0),(24.8,1),(26.3,1),(27.0,0)],-26)
hit(27.0,'qwoosh',-9,rate=.7);bed('duct',4,[(26.5,0),(27.3,1),(28.2,1.5),(28.5,0)],-25);hit(28.45,'whoosh15',-5,a=1.4,b=4.2,pre=1.5,fo=1);hit(28.5,'impact',-6,a=1.0,b=5,pre=.05,fo=2);hit(28.52,'boom',-4,b=3,fo=1.5)
for k,t in enumerate((29,29.5,30)):hit(t,'mpop',-7,rate=.8+.12*k);hit(t,'bass',-13,b=.8,fo=.4)
hit(30.1,'qwoosh',-8)
bed('neon2',.2,[(30.0,0),(30.2,1),(31,.6),(34.3,.35),(34.9,0)],-31);hit(30.2,'neon',-8,a=.2,b=1.4,fo=.3)
hit(31.0,'boom',-4,b=3,fo=1.6);hit(31.02,'bass',-9,b=2.6,fo=1.4);hit(32.5,'mpop',-8);hit(32.52,'uiclick',-12)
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
put(B(0),0,.94,-9,300);put(B(0)+1,1,5.5,-3,900);put(B(2)+1.5,6,8.94,-2,1500);put(B(1),10,12,-2,700);put(B(2),12,20,0);put(B(1),20,21,-3,500);put(B(D-2),21,23.75,1)
put(B(D),24,28.42,-3);put(B(0),28.5,30.4,-8,600);put(B(D+4),31,35,-5,2200);Y*=np.interp(tt,[0,33,34.9],[1,1,0])[:,None]
v=load('vo2.wav');v=np.pad(v,((0,max(0,N-len(v))),(0,0)))[:N];v=flt(v,95,'high');v=v+.35*flt(v,3500,'high')
rv=np.random.default_rng(1).standard_normal((int(.35*SR),2))*np.exp(-np.arange(int(.35*SR))/(.07*SR))[:,None]
from scipy.signal import fftconvolve
w=np.stack([fftconvolve(v[:,k],rv[:,k])[:N] for k in(0,1)],1);v=v+w*.10*np.abs(v).max()/np.abs(w).max()*2
e=np.convolve(np.abs(v[:,0]),np.ones(4800)/4800,'same');dk=np.convolve(np.where(e>.012,.5,1),np.ones(9600)/9600,'same')[:,None]
v*=10**((-16-lu(v))/20);Y*=10**((-18-lu(Y))/20)*dk;X*=10**((-18-lu(X))/20)*(.55+.45*dk)
y=v+Y+X
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','acompressor=threshold=-14dB:ratio=2:attack=12:release=140,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000','mix2.wav'],input=y.astype(np.float32).tobytes())
z=load('mix2.wav');print('LUFS',lu(z),'pic',round(float(20*np.log10(np.abs(z).max())),1));print([int(round(float(20*np.log10(np.sqrt((z[int(a*SR):int((a+1)*SR)]**2).mean())+1e-9)))) for a in range(35)]);print(sorted(used))
