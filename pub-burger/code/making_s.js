const END=36.2;
const cl=(x,a=0,c=1)=>Math.min(c,Math.max(a,x)),lp=(a,c,t)=>a+(c-a)*t,sg=(t,a,c)=>cl((t-a)/(c-a));
const o3=x=>1-(1-x)**3,o5=x=>1-(1-x)**5,i3=x=>x**3,i2=x=>x*x,o2=x=>1-(1-x)**2,io=x=>x<.5?8*x**4:1-(-2*x+2)**4/2,io3=x=>x<.5?4*x**3:1-(-2*x+2)**3/2;
const spr=(x,f=2.6,z=.5)=>{if(x<=0)return 0;const w=6.2832*f,s=Math.sqrt(1-z*z);return 1-Math.exp(-z*w*x)*(Math.cos(w*s*x)+z/s*Math.sin(w*s*x));};
const rng=a=>()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296;};
// kf: [[t,v,ease]...]
const kf=(t,k)=>{if(t<=k[0][0])return k[0][1];for(let i=1;i<k.length;i++)if(t<=k[i][0])return lp(k[i-1][1],k[i][1],(k[i][2]||io)(sg(t,k[i-1][0],k[i][0])));return k[k.length-1][1];};
const mk=(p,h)=>{const d=document.createElement('div');d.innerHTML=h.trim();const e=d.firstChild;p.appendChild(e);return e;};
const st=document.getElementById('st');
function set(e,o){const{x=0,y=0,s=1,sx=1,sy=1,r=0,rx=0,ry=0,z=0,op=1,bl=0}=o;
 if(op<=.003){e.style.display='none';return;}e.style.display=e._d||'block';
 e.style.transform=`translate3d(${x.toFixed(2)}px,${y.toFixed(2)}px,${z}px) rotateX(${rx.toFixed(3)}deg) rotateY(${ry.toFixed(3)}deg) rotate(${r.toFixed(3)}deg) scale(${(s*sx).toFixed(4)},${(s*sy).toFixed(4)})`;
 e.style.opacity=op;e.style.filter=bl>.2?`blur(${bl.toFixed(1)}px)`:'none';}
const show=(e,v)=>{e.style.display=v?'block':'none';return v;};
// ---------- images calculees
const IM={},ld=src=>IM[src]||(IM[src]=new Promise((ok,ko)=>{const i=new Image();i.onload=()=>ok(i);i.onerror=()=>ko(new Error('manque '+src));i.src=src;}));
const HI=window.HIRES?1:2,fr=(d,t,a,z)=>{let k=Math.min(z,Math.max(a,Math.round(t*24)));k-=k%HI;return ld(`B/${d}/${String(k).padStart(4,'0')}.jpg`);};
const CT=t=>t-24.35+5.0;
const beau=t=>t<21?fr('a',t,0,418):null;
const cimg=t=>{const c=CT(t),k=Math.round(c*24);return k<198?fr('prev',c,118,196):fr('c',c,198,346);};
// ---------- monde bleu nuit
const W=mk(st,'<div class="F" style="background:radial-gradient(70% 45% at 50% 42%,#1c2a7c,#0b1033 48%,#04050d 85%)"></div>');
const wc=mk(W,'<canvas width="1080" height="1920" class="L"></canvas>'),wx=wc.getContext('2d');
function waves(t){wx.clearRect(0,0,1080,1920);wx.globalCompositeOperation='lighter';for(let q=0;q<2;q++)for(let i=0;i<13;i++){wx.beginPath();const y0=q?1560:330;for(let x=-20;x<=1100;x+=14)wx.lineTo(x,y0+Math.sin(x*.0042+t*.9+i*.23+q*2)*(80+i*5)*Math.sin(x*.0021+i*.12+t*.35)+i*5);wx.strokeStyle=i%4==0?'rgba(150,140,255,.55)':'rgba(92,80,235,.24)';wx.lineWidth=i%4==0?2.5:7;wx.stroke();}wx.globalCompositeOperation='source-over';}
// ---------- fenetre = l'ecran
const PV=mk(st,'<div class="F" style="perspective:1900px"></div>'),IW=630,IH=1120;
const win=mk(PV,`<div class="L" style="left:${540-IW/2}px;top:${848-IH/2}px;width:${IW}px;height:${IH}px;transform-style:preserve-3d"></div>`);
const fram=mk(win,`<div class="g" style="left:-26px;top:-92px;width:${IW+52}px;height:${IH+168}px;border-radius:56px"></div>`);
mk(fram,'<div class="L" style="left:34px;top:36px;display:flex;gap:12px"><i style="width:18px;height:18px;border-radius:9px;background:#ff6a5e"></i><i style="width:18px;height:18px;border-radius:9px;background:#ffc04a"></i><i style="width:18px;height:18px;border-radius:9px;background:#3fd07a"></i></div>');
mk(fram,`<div class="L" style="left:0;top:28px;width:100%;text-align:center;font-weight:600;font-size:27px;letter-spacing:-.01em;opacity:.92">Votre pub</div>`);
const bar=mk(fram,`<div class="L" style="left:40px;top:${IH+124}px;width:${IW-28}px;height:10px;border-radius:5px;background:rgba(255,255,255,.2)"><i style="position:absolute;left:0;top:0;height:10px;border-radius:5px;background:#6f86ff;width:0"></i><b style="position:absolute;top:-9px;width:28px;height:28px;border-radius:14px;background:#fff;box-shadow:0 0 22px #6f86ff"></b></div>`);
const scr=mk(win,`<div class="L" style="width:${IW}px;height:${IH}px;overflow:hidden;background:#05060f"></div>`);
const cv=mk(scr,`<canvas width="1080" height="1920" style="width:100%;height:100%"></canvas>`),cx=cv.getContext('2d');cx.imageSmoothingQuality='high';
// trait de separation
const dv=mk(st,'<div class="L" style="width:5px;height:1920px;background:linear-gradient(#fff0,#fff 12%,#fff 88%,#fff0);box-shadow:0 0 34px 6px #5f78ff"></div>');
const kn=mk(st,'<div class="g p" style="width:128px;height:128px;font-size:46px;letter-spacing:.1em">‹›</div>');
const lb=[['Modèle brut',0],['Résultat final',1]].map(([x])=>mk(st,`<div class="g p" style="width:360px;height:96px;font-size:44px">${x}</div>`));
// etapes
const NM=['Forme','Matière','Lumière','Caméra'],TS=[12.7,14.35,15.95,17.55],SW=226;
const seg=mk(st,`<div class="g" style="left:${540-SW*2-14}px;top:1512px;width:${SW*4+28}px;height:118px"></div>`);
const blob=mk(seg,`<div class="g" style="left:12px;top:10px;height:96px;width:${SW}px;background:linear-gradient(160deg,#8ea0ff,#3B5BFF 60%,#6d8bff)"></div>`);
const sl=NM.map((n,i)=>mk(seg,`<div class="p" style="position:absolute;left:${13+i*SW}px;top:0;width:${SW}px;height:116px;font-size:44px">${n}</div>`));
// emplacement produit
const slot=mk(scr,`<div class="g" style="left:${IW/2-190}px;top:${IH/2-240}px;width:380px;height:480px;border-radius:56px"></div>`);
const slt=mk(slot,'<div class="p" style="position:absolute;inset:0;flex-direction:column;font-size:46px;gap:18px"><div style="font-size:110px;font-weight:300;line-height:1">+</div>Votre produit</div>');
const PR=['perf','can','jar','drop','candle'].map(n=>mk(slot,`<div class="L" style="inset:16px;width:auto;height:auto;right:16px;bottom:16px;border-radius:42px;background:url(AS/${n}.${n=="perf"?"png":"jpg"}) center/cover"></div>`));
const cta=mk(st,'<div class="g p" style="left:140px;top:1500px;width:800px;height:132px;font-size:52px">Écrivez-moi · @rebondmotion</div>');
const SH=mk(st,'<div class="L" style="top:1080px;width:1080px;height:840px;background:linear-gradient(transparent,rgba(3,4,12,.72) 45%,rgba(3,4,12,.8))"></div>');
// textes : [debut, fin, y, taille, lignes de mots avec temps]
const TX=[[.12,1.32,330,150,[['Regardez',.12],['bien',.5]],[['ce',.85],['burger.',.97]]],
[2.15,3.4,1420,170,[['Il',2.15],["n'existe",2.3],['pas.',2.75]]],
[3.65,6.3,1390,132,[['Tout',3.65],['a',4.75],['été',4.85]],[['modélisé',5.05],['en',5.6],['3D.',5.75]]],
[8.25,9.75,1450,96,[['Ce',8.7],['que',8.8],['voient',8.95]],[['vos',9.2],['clients.',9.4]]],
[10.55,12.5,1545,104,[['Vous',10.55],['voulez',10.72],['voir',11.0]],[['les',11.25],['coulisses',11.35],['?',11.7]]],
[20.1,22.55,1545,100,[['Mettez',20.75],['votre',21.0],['produit',21.2]],[['à',21.55],['la',21.62],['place.',21.75]]],
[22.75,24.45,1545,100,[['Ce',23.15],['que',23.25],['vos',23.35],['clients',23.5]],[['vont',23.85],['voir.',24.05]]]].map(([a,z,y,s,...L])=>{const e=mk(st,`<div class="t" style="top:${y}px;font-size:${s}px">${L.map(l=>'<div>'+l.map(w=>`<span>${w[0]}</span>`).join(' ')+'</div>').join('')}</div>`),q=L.flat(),S=[...e.querySelectorAll('span')];
 return t=>{if(!show(e,t>a-.02&&t<z))return;const x=sg(t,z-.2,z);e.style.opacity=1-x;e.style.transform=`translateY(${-60*i2(x)}px)`;S.forEach((n,i)=>{const u=sg(t,q[i][1],q[i][1]+.26),k=o5(u);n.style.opacity=cl(u*2.6);n.style.transform=`translateY(${((1-k)*70).toFixed(1)}px) scale(${lp(.86,1,k)})`;n.style.filter=k<.985?`blur(${((1-k)*14).toFixed(1)}px)`:'none';});};});
let PT=null;
const full=i=>cx.drawImage(i,0,0,1080,1920);
const clip=(x,y,w,h,f)=>{cx.save();cx.beginPath();cx.rect(x,y,w,h);cx.clip();f();cx.restore();};
const line=y=>{if(y<=0||y>=1920)return;const g=cx.createLinearGradient(0,y-60,0,y+60);g.addColorStop(0,'#6f86ff00');g.addColorStop(.5,'#cdd6ff');g.addColorStop(1,'#6f86ff00');cx.fillStyle=g;cx.fillRect(0,y-60,1080,120);};
window.seek=async t=>{
 // --- contenu de l'ecran
 const T1=12.55,T2=13.45,T3=14.3,T4=15.9,T5=17.5,D=.45;
 if(t<T1+D)full(await beau(t));
 const dx=kf(t,[[6.35,0],[7.15,560,o5],[8.1,500,io3],[8.7,330,io3],[9.35,300,io3],[9.75,-20,i3]]);
 if(t>6.35&&t<9.8&&dx>0){const f=await fr('a_fil2',t,150,338);clip(0,0,dx,1920,()=>full(f));}
 for(const[d,a,b,z0,z1]of[['a_fil2',T1,T2+D,150,338],['a_forme',T2,T3+D,310,350],['a_mat',T3,T4+D,338,388],['a',T4,T5+D,0,418]])if(t>=a&&t<b){const f=await fr(d,t,z0,z1),y=1920*(1-io3(sg(t,a,a+D)));clip(0,y,1080,1920,()=>full(f));line(y);}
 if(t>=T5&&t<20.4){const v=await ld('B/v2/0000.jpg');PT=PT||await(await fetch('B/path.json')).json();const y=1920*(1-io3(sg(t,T5,T5+D)));clip(0,y,1080,1920,()=>{const s=1.02+.03*(t-T5);cx.save();cx.translate(540,960);cx.scale(s,s);cx.translate(-540,-960);full(v);
   const P=PT.map(([a,b])=>[a*1080,(1-b)*1920]),C=[];for(let i=0;i<P.length-1;i++){const g=j=>P[Math.max(0,Math.min(P.length-1,j))];for(let k=0;k<24;k++){const u=k/24,[a,b,c,d]=[g(i-1),g(i),g(i+1),g(i+2)];C.push([0,1].map(m=>.5*(2*b[m]+(c[m]-a[m])*u+(2*a[m]-5*b[m]+4*c[m]-d[m])*u*u+(3*b[m]-a[m]-3*c[m]+d[m])*u**3)));}}
   const n=Math.max(2,Math.floor(C.length*io3(sg(t,T5+.35,19.7))));for(const[w,c]of[[26,'rgba(255,150,60,.25)'],[9,'#ffb35c']]){cx.beginPath();C.slice(0,n).forEach(p=>cx.lineTo(...p));cx.strokeStyle=c;cx.lineWidth=w;cx.lineJoin=cx.lineCap='round';cx.stroke();}
   cx.beginPath();cx.arc(...C[n-1],22,0,7);cx.fillStyle='#fff';cx.shadowColor='#ffb35c';cx.shadowBlur=50;cx.fill();cx.shadowBlur=0;cx.restore();});line(y);}
 if(t>=20&&t<24.3){const f=await ld('B/a/0418.jpg'),y=1920*(1-io3(sg(t,20,20.45)));clip(0,y,1080,1920,()=>{cx.filter=`blur(${lp(0,26,sg(t,20.3,20.9))}px) brightness(.75)`;cx.drawImage(f,-60,-106,1200,2132);cx.filter='none';});line(y);}
 if(t>=24.05){const f=await cimg(t),y=1920*(1-io3(sg(t,24.05,24.35)));clip(0,y,1080,1920,()=>full(f));line(y);}
 // --- ecran : plein cadre <-> fenetre
 const z=Math.min(1-io(sg(t,9.75,10.75)),1)+io(sg(t,24.2,24.95)),k=lp(1,1080/IW,z),fl=1-z;
 const kick=TS.reduce((s,a,i)=>s+(i%2?-1:1)*(t>a?Math.exp(-(t-a)*3.2)*Math.sin((t-a)*7):0),0);
 win.style.transform=`translate3d(0,${(lp(0,112,z)+10*Math.sin(t*1.1)*fl).toFixed(2)}px,0) rotateX(${(3*Math.sin(t*.7)*fl).toFixed(3)}deg) rotateY(${((7*Math.sin(t*.62+.6)+11*kick)*fl).toFixed(3)}deg) scale(${k.toFixed(5)})`;
 scr.style.borderRadius=lp(30,0,z)+'px';fram.style.display=z>.985?'none':'block';fram.style.opacity=cl(fl*2.2);
 if(show(W,z<1))waves(t);const bp=sg(t,10,24.6);bar.children[0].style.width=bp*100+'%';bar.children[1].style.left=`calc(${bp*100}% - 14px)`;
 // --- separation
 kn._d='flex';const so=sg(t,6.35,6.6)*(1-sg(t,9.55,9.75));set(dv,{x:dx-2,op:so});set(kn,{x:dx-64,y:896,op:so,s:spr(t-6.4)});
 lb.forEach((e,i)=>{e._d='flex';const a=[6.75,8.35][i],u=t-a;set(e,{x:i?Math.min(680,dx+40):Math.max(40,dx-400),y:i?300:420,s:u>0?spr(u):0,op:u>0?1-sg(t,9.3,9.55):0});});
 // --- etapes
 const si=spr(t-12.35,2,.62),sx=1-sg(t,19.85,20.05);set(seg,{y:(1-si)*200,op:t>12.35?sx:0});
 let p=0,sp=0;for(let i=1;i<4;i++){const a=sg(t,TS[i]-.12,TS[i]+.3);p+=spr(t-TS[i]+.12,2.1,.6);sp+=Math.sin(a*Math.PI);}
 blob.style.transform=`translateX(${p*SW}px) scale(${1+.28*sp},${1-.16*sp})`;blob.style.opacity=sg(t,12.6,12.75);sl.forEach((e,i)=>e.style.opacity=lp(.62,1,cl(1-Math.abs(p-i))));
 // --- votre produit
 const u=t-20.75;slot.style.display=u>0&&t<24.4?'block':'none';if(u>0){const n=Math.floor((t-22.75)/.27),bt=t>22.75?spr((t-22.75)%.27,3,.5):1;slot.style.transform=`scale(${spr(u,2,.45)*(t>22.75&&n<5?lp(.93,1,bt):1)}) rotate(${3*Math.sin(t*1.7)}deg)`;PR.forEach((e,i)=>e.style.opacity=t>22.75&&Math.min(4,n)==i?1:0);}
 cta._d='flex';const cu=t-34.55;set(cta,{s:cu>0?spr(cu,2,.5):0,op:cu>0?1:0});
 SH.style.opacity=Math.max(sg(t,3.5,3.9)*(1-sg(t,6.1,6.4)),sg(t,8.5,8.9)*(1-sg(t,9.6,9.9)));
 TX.forEach(f=>f(t));
};
Promise.all([document.fonts.load('700 40px "Inter Display"')]).then(()=>window.ready=true);
