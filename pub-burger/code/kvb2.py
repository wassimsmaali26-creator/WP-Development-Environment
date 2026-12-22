import json,wave,numpy as np
from kvo import say
L=[("Ce burger n'existe pas.",.0,1.08),("Regardez de plus près.",2.2,1.05),("Tout est en 3D.",5.13,1.08),("Un seul côté est vrai.",6.15,1.12),("Lequel ?",7.75,1.0),("Aucun.",9.0,.95),
("Vous étiez sur un écran.",10.4,1.05),("D'abord, la forme.",12.05,1.05),("Puis, la matière.",14.05,1.05),("Ensuite, la lumière.",16.05,1.05),("Et la caméra.",18.05,1.05),("Maintenant, à vous.",19.95,1.0),("Quel que soit votre produit.",21.5,1.05),
("Votre décor.",24.5,1.05),("Votre ambiance.",25.5,1.05),("Votre histoire.",26.5,1.02),("Rebond Motion.",28.55,.95),("Écrivez-moi.",32.6,1.0)]
b=np.zeros(24000*35,np.float32);o=[]
for t,T,s in L:
    x=say(t,s);x/=np.abs(x).max();i=int(T*24000);b[i:i+len(x)]+=x;o.append(dict(txt=t,t=T,end=round(T+len(x)/24000,2)))
for p,q in zip(o,o[1:]+[dict(t=35)]):print(p,'OVERLAP' if q['t']<p['end'] else '')
json.dump(o,open('making/lines2.json','w'),ensure_ascii=False)
w=wave.open('making/vo2.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(24000);w.writeframes((np.clip(b*.85,-1,1)*32767).astype(np.int16).tobytes());w.close()
