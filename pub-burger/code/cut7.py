# nouvelle voix : chaque phrase est posee pile sur le texte ou la carte qu'elle explique (45 s)
import numpy as np,subprocess,wave
SR=48000;h=240;w=wave.open('voix2/v.wav');x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float64)/32768
e=np.sqrt(np.convolve(x**2,np.ones(960)/960,'same'))[::h];mx=e.max()
def creux(a,b):i,j=int(a*SR/h),int(b*SR/h);return (i+int(e[i:j].argmin()))*h
# (nom, zone de coupe avant, zone de coupe apres, instant, vitesse)
Z=[('Ce burger n existe pas',(0,.02),(1.5,1.9),0.0),('Regardez',(1.5,1.9),(3.05,3.6),2.05),('Entre les tomates',(3.05,3.6),(4.6,4.92),3.24,1.06),('A travers l oignon',(4.6,4.92),(5.82,6.2),4.48),
('Autour de la salade',(5.82,6.2),(7.42,7.88),5.75),('En fait',(7.42,7.88),(8.45,8.82),8.33,1.05),('tout est en 3D',(8.45,8.82),(9.74,10.12),9.68),('Un seul cote',(9.74,10.12),(11.45,11.95),11.12),
('Lequel',(11.45,11.95),(12.36,12.9),12.66),('Aucun',(12.36,12.9),(13.28,13.56),14.28),('Vous etiez',(13.28,13.56),(14.76,15.34),15.42),
('1 eviter',(14.76,15.34),(16.9,17.26),17.3),('1 faire',(16.9,17.26),(18.18,18.76),18.95),
('2 eviter',(18.18,18.76),(20.48,20.76),21.12,1.08),('2 faire',(20.48,20.76),(23.0,23.38),22.9,1.10),
('3 eviter',(23.0,23.38),(24.95,25.2),25.2),('3 faire',(24.95,25.2),(26.76,27.32),26.92),
('4 eviter',(26.76,27.32),(28.72,29.08),29.25),('4 faire',(28.72,29.08),(30.92,31.36),30.92),
('Maintenant',(30.92,31.36),(31.92,32.15),32.92,1.06),('a vous',(31.92,32.15),(32.47,32.75),33.57),('Quel que soit',(32.47,32.75),(34.06,34.36),34.45),
('Votre decor',(34.06,34.36),(35.08,35.26),37.52),('Votre ambiance',(35.08,35.26),(35.92,36.22),38.48),('Votre histoire',(35.92,36.22),(36.95,37.36),39.74),('Rebond Motion',(36.95,37.36),(38.2,38.52),41.78),('Ecrivez-moi',(38.2,38.52),(39.1,39.235),43.52)]
o=np.zeros(45*SR);L=[]
for n,a,b,t,*v in Z:
    i,j=creux(*a),creux(*b);y=x[i:j].copy()
    q=np.sqrt(np.convolve(y**2,np.ones(480)/480,'same'));on=np.where(q>.02*q.max())[0];p0,p1=max(0,on[0]-700),min(len(y),on[-1]+2000);src=(i+p0)/SR;y=y[p0:p1]
    if v:y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f64le','-ar',str(SR),'-ac','1','-i','-','-af',f'atempo={v[0]}','-f','f64le','-'],input=y.tobytes(),capture_output=True).stdout,np.float64).copy()
    r=np.sqrt((y[np.abs(y)>.1*np.abs(y).max()]**2).mean());g=(.11/r)**.7;y*=g
    y[:240]*=np.linspace(0,1,240);y[-1400:]*=np.linspace(1,0,1400);s=int(t*SR);o[s:s+len(y)]+=y[:len(o)-s];L.append((n,t,round(t+len(y)/SR,2),round(src,2),round(20*np.log10(g),1),round(20*np.log10(e[i//h]/mx+1e-9)),round(20*np.log10(e[min(len(e)-1,j//h)]/mx+1e-9))))
for p,q in zip(L,L[1:]+[('',45)]):print(*p,'<<< CHEVAUCHE' if p[2]>q[1]+.02 else '')
o*=.9/np.abs(o).max();subprocess.run(['ffmpeg','-v','error','-y','-f','f64le','-ar',str(SR),'-ac','1','-i','-','vo7.wav'],input=o.tobytes())
import json;json.dump([(p[0],p[1],p[2]) for p in L],open('voix2/L.json','w'))
