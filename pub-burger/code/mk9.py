# mix9.py = mix8.py en 45 s, plus calme : etapes de 4 s, a eviter / a faire
s=open('mix8.py').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a));s=s.replace(a,b)
R("END=37;","END=45;")
R("X=np.zeros((N+SR*12,2));used=set()","X=np.zeros((N+SR*12,2));used=set();BRUT=0\nMT=lambda t:t if BRUT or t<17 else t+8")
R("    x=real(n)[int(a*SR):int(b*SR) if b else None].copy()","    t=MT(t);x=real(n)[int(a*SR):int(b*SR) if b else None].copy()")
R("    if 3<t<8.6:db-=5.5","    if 3<t<8.6:db-=5.5\n    t=MT(t)")
R("np.interp(tt,[p for p,_ in env]","np.interp(tt,[MT(p) for p,_ in env]")
i=s.index("for k in range(12):hit(17+k*.5");j=s.index("doux(25.15,'lent'");s=s[:i]+'''BRUT=1
for i in range(4):
    T0=17+4*i;hit(T0,'uiclick',-13);doux(T0+.12,'lent',-21,(-.5,.5)[i%2],(.5,-.5)[i%2],rate=1.1,ok=1)
    doux(T0+.72,'moyen',-24,-.3,0,rate=.95,ok=1);hit(T0+.80,'bass',-19,b=.5,rate=1.0,fo=.3)      # a eviter : note basse
    doux(T0+1.85,'moyen',-22,.3,0,rate=1.1,ok=1);hit(T0+1.92,'mpop',-17,rate=1.15)                 # a faire : note claire
BRUT=0
'''+s[j:]
i=s.index("# --- les exemples : la carte");j=s.index("# --- le steak, le couloir");s=s[:i]+s[j:]
R("for k,t in enumerate((34,34.5,35)):hit(t,'mpop',-9,rate=.8+.12*k);hit(t,'bass',-13,b=.8,fo=.4);doux(t+.04,('moyen','moyen','court')[k],-20,(-.6,.6,-.3)[k],0,rate=1+.06*k)\n","")
R("hit(35.5,'boom',-7,b=2,fo=1.2);hit(35.5,'plop',-10);doux(35.54,'moyen',-20,.6,.1);hit(36,'mpop',-12,rate=1.3)","hit(35.5,'bass',-16,b=1,fo=.6)")
R("hit(9.5,'mpop',-12)","hit(9.5,'mpop',-17)");R("hit(11.5,'mpop',-11);hit(12,'mpop',-11,rate=1.12)","hit(11.5,'mpop',-16);hit(12,'mpop',-16,rate=1.12)");R("hit(25.5,'mpop',-10)","hit(25.5,'mpop',-17)")
R("put(B(2),17,25,0);put(B(1),25,26,-3,500);put(B(D-2),26,28.75,1)","put(B(2),17,25,-1);put(B(2),25,33,-1);put(B(1),33,34,-3,500);put(B(D-2),34,36.75,1)")
R("put(B(D),29,33.42,-3);put(B(0),33.5,35.44,-7,900);put(B(1),35.5,37,-5,1600)","put(B(D),37,41.42,-3);put(B(0),41.5,43.44,-7,900);put(B(1),43.5,45,-5,1600)")
R("[0,35.8,36.95]","[0,43.6,44.95]")
R("v=load('vo5.wav')","v=load('vo6.wav')");R("bus8.npz","bus9.npz");R("mix8.wav","mix9.wav",2);R("range(37)","range(45)")
open('mix9.py','w').write(s)
import wave,numpy as np
w=wave.open('vo5.wav');x=np.frombuffer(w.readframes(w.getnframes()),np.int16);S=w.getframerate();y=np.zeros(45*S,np.int16)
for a,b,d in((0,17,0),(17,18.9,17),(18.9,20.9,20.9),(20.9,22.9,24.9),(22.9,24.8,28.9),(24.8,37,32.8)):
    p=x[int(a*S):int(b*S)];y[int(d*S):int(d*S)+len(p)]=p
o=wave.open('vo6.wav','w');o.setparams((1,2,S,0,'NONE',''));o.writeframes(y.tobytes())
