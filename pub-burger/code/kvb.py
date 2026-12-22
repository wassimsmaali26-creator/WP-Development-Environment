import json,wave,numpy as np
from kvo import say
L=[("Regardez bien ce burger.",.1,1.0),("Il n'existe pas.",2.15,.92),("Tout ce que vous voyez a été modélisé en 3D.",3.65,1.0),
("D'un côté, le modèle brut.",6.5,1.0),("De l'autre, ce que voient vos clients.",8.25,1.02),
("Vous voulez voir les coulisses ?",10.55,1.0),("D'abord, la forme.",12.7,1.0),("Puis, la matière.",14.35,1.0),("Ensuite, la lumière.",15.95,1.0),("Et la caméra, comme au cinéma.",17.55,1.0),
("Maintenant, mettez votre produit à la place.",20.1,.98),("Imaginez ce que vos clients vont voir.",22.75,1.0),("Réalisé par Rebond Motion.",32.5,.95),("Écrivez-moi.",34.6,.95)]
b=np.zeros(24000*37,np.float32);o=[]
for t,T,s in L:
    x=say(t,s);x/=np.abs(x).max();i=int(T*24000);b[i:i+len(x)]+=x;o.append(dict(txt=t,t=T,end=round(T+len(x)/24000,2)))
for p,q in zip(o,o[1:]+[dict(t=37)]):print(p,'OVERLAP' if q['t']<p['end'] else '')
json.dump(o,open('making/lines.json','w'),ensure_ascii=False)
w=wave.open('making/vo.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(24000);w.writeframes((np.clip(b*.85,-1,1)*32767).astype(np.int16).tobytes());w.close()
