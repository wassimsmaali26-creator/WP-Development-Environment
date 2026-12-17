# Rebond Motion pub v1 — SFX on the picture's cue frames + temporary music edit (drop on 8.0, stop on 34.0).
import json, subprocess, os, numpy as np
BANK=os.path.expanduser('~/.cache/banque-sons/sfx-kit'); OUT=os.path.dirname(os.path.abspath(__file__))
S={s['id']:s for s in json.load(open(BANK+'/sounds.json'))['sounds']}
SR=48000; DUR=42.0
def load(path,extra=[]):
    raw=subprocess.run(['ffmpeg','-v','error','-i',path,*extra,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout
    return np.frombuffer(raw,np.float32).reshape(-1,2).copy()
C=[]
def c(t,i,g=0,rate=1.0): C.append((t,i,g,rate))
# ---- S1 logo bounce
c(.40,'whoosh-slow-soft',-10); c(.45,'impact-light-firm',-5); c(.82,'swish-soft',-10)
c(1.20,'impact-light-soft',-5); c(1.42,'impact-light-soft',-11,1.08); c(1.56,'impact-light-soft',-17,1.15)
c(1.70,'zip-out-medium',-8); c(1.95,'whoosh-fast-hard',-3)
# ---- S2 feed scroll: a tick each time a card passes the centre
def camY(t):
    def kf(t,keys,eases):
        if t<=keys[0][0]: return keys[0][1]
        for i in range(1,len(keys)):
            if t<=keys[i][0]:
                a,b=keys[i-1],keys[i];x=(t-a[0])/(b[0]-a[0]);return a[1]+(b[1]-a[1])*eases[i-1](x)
        return keys[-1][1]
    return kf(t,[(1.62,0),(2.0,700),(4.15,3780)],[lambda x:x*x,lambda x:1-(1-x)**3])
last=None
for f in range(int(2.0*600),int(4.15*600)):
    t=f/600;k=int(camY(t)//600)
    if last is not None and k!=last: c(t,'click-tap-soft',-13,1.1)
    last=k
c(2.55,'pop-medium-in',-7); c(3.6,'click-snap-soft',-9)
c(4.0,'foley-card-slide',-5); c(4.02,'impact-light-soft',-12)
# ---- S3 swipe away, feed advances
c(5.95,'swipe-fast-firm',-4); c(6.35,'swipe-medium-soft',-9)
# ---- S4 tension + orb drop
c(7.0,'riser-1s-strong',-6); c(7.8,'whoosh-fast-medium',-6)
# ---- S5 drop
c(8.0,'boom-hit-strong',-2); c(8.0,'impact-deep-hard',-5); c(8.05,'shimmer-medium-sparkle',-9); c(8.12,'whoosh-medium-hard',-9)
c(10.4,'whoosh-slow-medium',-14)
# ---- S6 morphs
c(11.9,'pop-medium-in',-7)
for a,b in [(12.88,13.12),(13.86,14.1),(19.0,19.28)]:
    c(a+.12,'transform-shrink',-7); c(b,'appear-materialise',-7); c(b+.02,'swish-soft',-12)
c(12.95,'swipe-fast-soft',-13); c(13.95,'swipe-fast-soft',-13)
c(14.6,'data-bar-grow',-10); c(16.05,'click-toggle-on-medium',-6); c(17.0,'notification-message-in-soft',-8)
# ---- S7 white world opens, search bar grows from the orb
c(19.55,'whoosh-medium-soft',-6); c(20.05,'zip-in-medium',-7)
for k in range(10): c(20.55+k/13,'keyboard-letter-soft',-13,0.95+0.1*((k*7)%3)/2)
c(21.62,'click-button-firm',-4); c(21.72,'pop-large-in',-7); c(21.75,'whoosh-fast-soft',-11)
c(22.6,'transform-fill',-8); c(23.45,'shimmer-short-soft',-10)
# ---- S9
for k in range(4): c(24.0+k*.07,'keyboard-letter-soft',-16,1.2)
c(24.2,'swipe-fast-firm',-6)
for k in range(14): c(24.45+k/14,'keyboard-letter-soft',-14,0.95+0.1*((k*5)%3)/2)
for k,a in enumerate([24.6,25.1,25.6,26.1]): c(a+.05,'pop-small-in',-7,1.0+k*.06)
c(26.15,'click-latch-medium',-5); c(26.2,'notification-success-soft',-11)
# ---- S10 zoom into the phone, swipes, the thumb stops
c(28.05,'whoosh-slow-medium',-6); c(28.75,'foley-glass-touch',-10)
for a in [29.0,29.45,29.9,30.3,30.65]: c(a+.08,'swipe-fast-soft',-8)
c(30.97,'foley-card-touch',-5); c(31.2,'click-tap-medium',-10)
c(31.9,'pop-medium-in',-8); c(32.6,'pop-small-bubble',-6)
# ---- S11 end card
c(34.0,'zip-out-soft',-8); c(34.15,'whoosh-medium-medium',-6)
c(34.75,'impact-light-firm',-5); c(35.07,'swish-soft',-11); c(35.4,'impact-light-soft',-5); c(35.62,'impact-light-soft',-11,1.08); c(35.78,'impact-light-soft',-17,1.15)
c(35.42,'sting-warm-long',-7); c(35.92,'shimmer-short-bright',-12)
c(36.4,'pop-medium-in',-8)
for k in range(13): c(36.6+k/14,'keyboard-letter-soft',-15,0.95+0.1*((k*7)%3)/2)
c(40.3,'impact-light-soft',-15,1.1)
# ---- text entrances (soft, under everything)
LINES=[0.15,0.79,2.1,3.3,4.5,5.62,7.05,12.08,13.02,13.88,15.6,16.75,20.2,21.52,24.2,25.02,26.75,28.06,29.9,30.5,30.97,34.75,35.9,36.35,37.86]
busy=[t for t,_,g,_ in C if g>-8]
for t in LINES:
    if min(abs(t-b) for b in busy)>.2: c(t+.06,'swish-soft',-21)

def rs(a,rate):
    if rate==1.0: return a
    n=int(len(a)/rate);x=np.linspace(0,len(a)-1,n);return np.stack([np.interp(x,np.arange(len(a)),a[:,ch]) for ch in (0,1)],1).astype(np.float32)
cache={}
sfx=np.zeros((int(SR*(DUR+3)),2),np.float32)
for t,i,g,rate in C:
    s=S[i];a=cache.get(i)
    if a is None: a=cache[i]=load(BANK+'/'+s['file'])
    a=rs(a,rate);st=max(0,int(round((t-s['sync']['at']/rate)*SR)))
    seg=a*(10**(g/20));e=min(len(sfx),st+len(seg));sfx[st:e]+=seg[:e-st]
sfx=sfx[:int(SR*DUR)]
# ---- temporary music: house-vibez (123.05 BPM) slowed to 120 BPM, the bar at source 62.55 s lands on the drop (8.0)
src=os.path.join(OUT,'../v2/assets/house-vibez.mp3')
mus=load(src,['-af','atempo=%.6f,atrim=start=%.4f'%(120/123.046875,62.55*123.046875/120-8.036)])[:int(SR*DUR)]
mus=np.pad(mus,((0,max(0,len(sfx)-len(mus))),(0,0)))
tt=np.arange(len(mus))/SR
env=np.clip(tt/0.6,0,1)
env*=np.where((tt>=28.0)&(tt<28.95),10**(-12/20),1.0)            # one-bar break
env*=np.clip((34.0-tt)/0.05,0,1)                                    # stop on the bar
# ---- voice-over: each phrase of the user's take placed on its picture moment
VO=os.path.join(OUT,'../vo1/vo.mp3')
PH=[(0.0,1.70,0.15),(2.0,3.94,2.1),(4.58,6.18,4.4),(6.66,7.62,6.75),(7.80,8.34,8.15),(8.80,11.0,12.08),(11.52,14.04,15.12),
    (14.46,17.06,20.2),(17.46,19.22,24.2),(19.76,22.10,26.4),(22.44,24.84,29.93),(25.32,25.88,34.75),(26.28,28.66,36.0)]
v=load(VO);vo=np.zeros_like(sfx);duck=np.ones(len(sfx),np.float32)
for a,b,at in PH:
    a0=max(0,a-.06);b0=b+.16;seg=v[int(a0*SR):int(b0*SR)].copy();n=len(seg);f=int(.02*SR)
    seg[:f]*=np.linspace(0,1,f)[:,None];seg[-f*3:]*=np.linspace(1,0,f*3)[:,None]
    st=int((at-(a-a0))*SR);vo[st:st+n]+=seg[:len(vo)-st]
    d0,d1=int((at-.15)*SR),int((at+(b-a)+.3)*SR);duck[d0:d1]=np.minimum(duck[d0:d1],10**(-11/20))
k=int(.08*SR);duck=np.convolve(duck,np.ones(k)/k,mode='same').astype(np.float32)
mus=mus*env[:,None]*0.55*duck[:,None]
sfx=sfx*(0.6+0.4*duck)[:,None]
vo*=10**(9/20)
def wr(name,x):
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-c:a','pcm_s16le',os.path.join(OUT,name)],input=np.clip(x,-1,1).astype(np.float32).tobytes())
wr('out/sfx.wav',sfx); wr('out/music_tmp.wav',mus); wr('out/vo.wav',vo); wr('out/mix_raw.wav',(sfx+mus+vo)*0.6)
print(len(C),'cues')
