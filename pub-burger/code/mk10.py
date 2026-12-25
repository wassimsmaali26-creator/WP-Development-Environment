# explications vivantes : decor de petites formes du burger + camera qui zoome sur « a eviter » puis « a faire ». Part de s8.js
s=open('s8.js').read();h=open('index8.html').read().replace('s8.js','s10.js');open('index10.html','w').write(h)
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:80],s.count(a));s=s.replace(a,b)
R("window.seek=async(T,Tf)=>{GT=Tf??T;","let GS=0;window.seek=async(T,Tf)=>{GT=Tf??T;GS=T;")
R("await compare(GT);","await compare(GS,GT);")
R('<canvas width="1200" height="715" style="width:${CW}px;height:${CH}px"></canvas>`),x=c.getContext','<canvas width="1440" height="858" style="width:100%;height:100%"></canvas>`),x=c.getContext')
i=s.index("async function compare(T)");j=s.index("0,0,1200,715);}}",i)+len("0,0,1200,715);}}")
s=s[:i]+r'''// ---------- decor : petites formes tirees du burger, a plat, tres legeres
const CR='#fff3df',FO={
 anneau:c=>`<circle r="44" stroke="${c}" stroke-width="11" fill="none"/><circle r="29" stroke="${c}" stroke-width="3" fill="none" opacity=".55"/>`,
 graine:c=>`<path d="M0-24C13-8 14 18 0 23C-14 18-13-8 0-24Z" fill="${c}"/>`,
 tomate:c=>`<circle r="50" stroke="${c}" stroke-width="8" fill="none"/>${[0,72,144,216,288].map(a=>`<path d="M0-13C8-20 8-33 0-36C-8-33-8-20 0-13Z" fill="${c}" opacity=".8" transform="rotate(${a})"/>`).join('')}`,
 salade:c=>`<path d="M-92 0q15.300-30 30.600 0t30.600 0t30.600 0t30.600 0t30.600 0t30.600 0" stroke="${c}" stroke-width="10" stroke-linecap="round" fill="none"/>`,
 fromage:c=>`<path d="M-40 30L0-38L40 30Z" fill="${c}" stroke="${c}" stroke-width="16" stroke-linejoin="round"/>`,
 plus:c=>`<path d="M-16 0H16M0-16V16" stroke="${c}" stroke-width="6" stroke-linecap="round"/>`,
 points:c=>[0,1,2,3].map(a=>[0,1,2].map(b=>`<circle cx="${a*30-45}" cy="${b*30-30}" r="4.500" fill="${c}"/>`).join('')).join(''),
 arc:c=>`<path d="M-60 60A120 120 0 0 1 60-60" stroke="${c}" stroke-width="7" stroke-linecap="round" fill="none"/>`};
// forme, x, y, taille, profondeur (1 = suit la carte), angle, couleur, opacite, flou
const DC=[['anneau',118,440,1.15,.55,0,'#c98bd6',.85],['graine',905,424,1.15,.7,28,CR,.9],['graine',966,482,.8,.7,-34,CR,.75],['graine',856,486,.7,.7,74,CR,.6],['plus',300,410,1,.4,0,CR,.35],['points',640,428,1,.35,0,CR,.28],
 ['tomate',930,1318,1.25,.6,10,'#ff6a55',.85],['salade',205,1300,1.05,.65,-10,'#8fd06a',.85],['graine',470,1290,1,.7,-22,CR,.85],['graine',528,1338,.75,.7,40,CR,.7],['fromage',650,1392,.62,.5,16,'#ffc56b',.9],['plus',780,1262,.9,.4,0,CR,.35],
 ['arc',160,1520,1.2,.45,0,CR,.3],['points',420,1530,1.1,.35,0,CR,.26],['anneau',860,1610,.8,.5,0,'#c98bd6',.6],['graine',300,1650,.9,.6,60,CR,.6],['salade',560,1720,.8,.5,8,'#8fd06a',.5],['plus',980,1500,.9,.4,0,CR,.3],
 ['anneau',40,1010,2.6,1.35,0,'#c98bd6',.30,7],['fromage',1050,860,2.1,1.35,-18,'#ffc56b',.30,8],['graine',70,90,1,.5,-40,CR,.5],['plus',990,96,.8,.4,0,CR,.3],['graine',560,82,.7,.5,20,CR,.4]];
xo.style.background='radial-gradient(95% 62% at 50% 45%,#3a2748 0%,#271a35 48%,#170f22 100%)';
const xd=mk(st,'<div class="F" style="overflow:hidden"></div>');st.insertBefore(xd,CP[0].e);
const LU=['#ff4d3d','#2bdc72'].map(c=>mk(xd,`<div class="L" style="left:-160px;top:166px;width:1400px;height:1400px;border-radius:50%;background:radial-gradient(closest-side,${c}78,${c}36 50%,transparent)"></div>`));
const DE2=DC.map(([n,x,y,k,d,r,c,o,f])=>mk(xd,`<svg class="L" width="260" height="260" viewBox="-130 -130 260 260" style="left:-130px;top:-130px;overflow:visible${f?`;filter:blur(${f}px)`:''}">${FO[n](c)}</svg>`));
// ---------- camera : gros plan sur la carte 1, glissade, gros plan sur la carte 2, recul pour comparer
const YC=866,Y1=CY[0]+CH/2,Y2=CY[1]+CH/2,glis=x=>{const u=io3(cl(x));return u+.018*Math.sin(cl(x)*Math.PI)*(x>.5?1:0);};
const zoomP=[[1.30,1.30],[1.30,1.30],[1.30,1.30],[1.10,1.14]],PX=[[[.50,.47],[.50,.47]],[[.50,.47],[.50,.47]],[[.50,.47],[.50,.47]],[[.51,.60],[.50,.50]]];
async function compare(T,Ti){const i=Ti>=17&&Ti<33?Math.floor((Ti-17)/4):-1,v=i<0?-1:Math.min(3.999,Math.max(0,T-17-4*i)),vi=Ti-17-4*i,on=i>=0&&v>GO[0]-.1&&vi<4-1e-3;show(xo,false);if(!on){CP.forEach(c=>show(c.e,false));show(xd,false);return;}
 const s=1-sg(v,FI,3.99),en=o3(sg(v,GO[0]-.1,GO[0]+.3)),pan=glis(sg(v,1.66,2.10)),rec=io3(sg(v,3.10,3.56));
 const Z=lp(lp(1.09,1.15,sg(v,GO[0],3.1)),1,rec),F=lp(lp(Y1,Y2,pan),YC,rec);
 set(xo,{op:en*s});set(xd,{op:en*s});
 LU[0].style.opacity=(1-pan)*(1-.4*rec)+.4*rec;LU[1].style.opacity=pan*(1-.4*rec);LU[0].style.transform=`translateY(${(-340*rec-260*pan).toFixed(1)}px)`;LU[1].style.transform=`translateY(${((1-pan)*320+230*rec).toFixed(1)}px)`;
 const mir=i%2;DC.forEach(([n,x,y,k,d,r,c,o,f],q)=>{const u=v-GO[0]+.08-.018*q,a=o3(sg(u,0,.5)),ph=q*1.7+i*2.1,X=mir?1080-x:x,sx=540+(X-540)*(1+(Z-1)*d)+Math.sin(T*.7+ph)*9,sy=YC+(y-YC-(F-Y1)*d*(q<6?.16:.55))*(1+(Z-1)*d)+Math.cos(T*.6+ph)*11;
  DE2[q].style.transform=`translate(${sx.toFixed(2)}px,${sy.toFixed(2)}px) rotate(${((mir?-r:r)+Math.sin(T*.5+ph)*7+(1-a)*-40).toFixed(2)}deg) scale(${(k*(.4+.6*a)).toFixed(4)})`;DE2[q].style.opacity=o*a;});
 for(const k of[0,1]){const c=CP[k],u=v-GO[k],a=o3(sg(u,0,k?.18:.45));if(u<=0){show(c.e,false);continue;}
  const w=CW*Z,hh=CH*Z,yy=YC+((k?Y2:Y1)-F)*Z-hh/2;Object.assign(c.e.style,{left:(540-w/2).toFixed(2)+'px',top:yy.toFixed(2)+'px',width:w.toFixed(2)+'px',height:hh.toFixed(2)+'px'});set(c.e,{y:k?0:(1-a)*60,op:a*s*(k?1:1-pan*(1-rec))});
  c.tx.forEach((d,j)=>show(d,j==i));c.vo.style.opacity=0;
  // zoom dans l'image, vers le produit
  const q=io3(k?sg(v,1.95,3.08):sg(v,.72,1.70)),zi=lp(lp(1,zoomP[i][k],q),1.04,rec),[px,py]=PX[i][k],W=1440*zi,H=858*zi,ox=Math.min(0,Math.max(1440-W,720-px*W)),oy=Math.min(0,Math.max(858-H,429-py*H));
  const d=EV[i][0]+k,n=NV[d]||1,f=Math.max(0,Math.min(n-1,Math.round((vi-GO[0])*24)));c.x.drawImage(await ld(`B/${window.EXDIR||'F2/x'}/${d}/${String(f).padStart(4,'0')}.jpg`),lp(0,ox,cl((zi-1)/.04)),lp(0,oy,cl((zi-1)/.04)),W,H);}}'''+s[j:]
R("show(xc,false);if(!vol)await compare(GS,GT);else{show(xo,false);show(xc,false);}","show(xc,false);if(!vol)await compare(GS,GT);else{show(xo,false);show(xc,false);show(xd,false);}")
open('s10.js','w').write(s)
