const END=35;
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
const IM={},ld=src=>IM[src]||(IM[src]=new Promise((ok,ko)=>{const i=new Image();i.onload=()=>ok(i);i.onerror=()=>ko(new Error('manque '+src));i.src=src;}));
const HI=window.HIRES?1:2,frk=(d,k,a,z)=>{k=Math.min(z,Math.max(a,Math.round(k*24)));k-=k%HI;return ld(`B/${d}/${String(k).padStart(4,'0')}.jpg`);};
const lin=x=>x,Q=.5,bump=t=>Math.exp(-9*(((t+1e-6)%Q)));
const Cs=t=>kf(t,[[24,5.05],[26,7.4,lin],[27,8.2,lin],[28.6,10.1,lin],[29.8,11.0,lin],[31,12.4,lin],[33.6,14.4,lin]]);
const cimg=t=>{const c=Cs(t);return Math.round(c*24)<186?frk('prev',c,118,184):Math.round(c*24)<=252?frk('c2',c,186,252):frk('c',c,254,346);};
const mkc=(p,s)=>{const c=mk(p,`<canvas width="1080" height="1920" style="${s}"></canvas>`),x=c.getContext('2d');x.imageSmoothingQuality='high';return[c,x];};
// ---------- le bureau et son PC
const RM=mk(st,'<div class="F" style="transform-origin:0 0"></div>');mk(RM,'<img src="B/pc/bureau.jpg" style="position:absolute;width:1080px;height:1920px">');
const UW=1632,UH=960,VX=576,VY=66,VW=480,VH=853;let M=null;
const ui=mk(RM,`<div class="L" style="width:${UW}px;height:${UH}px;transform-origin:0 0;overflow:hidden;background:radial-gradient(60% 80% at 50% 45%,#1d2a7a,#0a0e2c 60%,#060818)"></div>`);
const pan=(x,w,h)=>mk(ui,`<div class="g" style="border-radius:34px;left:${x}px;top:120px;width:${w}px;height:${h}px;backdrop-filter:none"></div>`);
mk(ui,'<div class="L" style="left:34px;top:26px;display:flex;gap:12px"><i style="width:20px;height:20px;border-radius:10px;background:#ff6a5e"></i><i style="width:20px;height:20px;border-radius:10px;background:#ffc04a"></i><i style="width:20px;height:20px;border-radius:10px;background:#3fd07a"></i></div>');
const ttl=mk(ui,'<div class="L" style="top:18px;width:100%;text-align:center;font-weight:600;font-size:28px;opacity:.9">Votre pub</div>');
const PL=pan(90,410,700),PR_=pan(1130,440,700);
const rows=[['Pain','#e09a45'],['Salade','#6fb53a'],['Oignon','#b0418f'],['Tomate','#e8452c'],['Cheddar','#f5a21d'],['Steak','#7a3b20']].map(([n,c],i)=>mk(PL,`<div class="p" style="position:absolute;left:22px;top:${26+i*110}px;width:362px;height:96px;border-radius:26px;justify-content:flex-start;gap:22px;padding-left:24px;font-size:40px"><i style="width:48px;height:48px;border-radius:24px;background:radial-gradient(circle at 32% 28%,#fff8,${c} 45%,#0006)"></i>${n}</div>`));
const pg=[0,1].map(()=>mk(PR_,'<div class="L" style="width:440px;height:700px"></div>'));
const sw=['#e2a04a','#5fae2f','#a8348a','#e23c25','#f7a51f','#5e2a17'].map((c,i)=>mk(pg[0],`<div class="L" style="left:${36+(i%2)*192}px;top:${30+(i/2|0)*216}px;width:176px;height:176px;border-radius:88px;background:radial-gradient(circle at 34% 26%,#fff 0,#fff9 7%,${c} 34%,#000c 125%);box-shadow:0 14px 30px #0008"></div>`));
const sli=['Chaleur','Contre-jour','Ombres'].map((n,i)=>{const e=mk(pg[1],`<div class="L" style="left:34px;top:${56+i*206}px;width:372px"><div style="font-size:40px;font-weight:600">${n}</div><div style="position:relative;margin-top:34px;height:16px;border-radius:8px;background:#fff3"><i style="position:absolute;height:16px;border-radius:8px;background:linear-gradient(90deg,#6f86ff,#ffb35c)"></i><b style="position:absolute;top:-20px;width:56px;height:56px;border-radius:28px;background:#fff;box-shadow:0 0 30px #ffb35c"></b></div></div>`);return[e.querySelector('i'),e.querySelector('b')];});
const [cv,cx]=mkc(ui,`position:absolute;left:${VX}px;top:${VY}px;width:${VW}px;height:${VH}px;border-radius:22px;box-shadow:0 0 0 3px #ffffff40,0 20px 60px #000a`);
const cur=mk(ui,'<div class="L"><div class="L" style="left:-45px;top:-45px;width:90px;height:90px;border-radius:45px;border:6px solid #fff"></div><svg width="58" height="70" viewBox="0 0 20 24" style="position:absolute;left:0;top:0;filter:drop-shadow(0 5px 8px #000a)"><path d="M1 1v18l5-4.5 3.2 7.5 3.4-1.5L9.400 13H16z" fill="#fff" stroke="#111" stroke-width="1.2"/></svg></div>');
const tint=mk(RM,'<div class="F" style="mix-blend-mode:soft-light"></div>');RM.insertBefore(tint,ui);
const [fc,fx]=mkc(st,'position:absolute;left:0;top:0;transform-origin:50% 50%'),flash=mk(st,'<div class="F" style="background:#fff"></div>');
// homographie : ecran 1632x960 vers ses 4 coins dans l'image
function homo(P){const A=[],B=[];[[0,0],[UW,0],[UW,UH],[0,UH]].forEach(([x,y],i)=>{const[u,v]=P[i];A.push([x,y,1,0,0,0,-u*x,-u*y]);B.push(u);A.push([0,0,0,x,y,1,-v*x,-v*y]);B.push(v);});
 for(let i=0;i<8;i++){let p=i;for(let r=i;r<8;r++)if(Math.abs(A[r][i])>Math.abs(A[p][i]))p=r;[A[i],A[p]]=[A[p],A[i]];[B[i],B[p]]=[B[p],B[i]];for(let r=0;r<8;r++)if(r!=i){const f=A[r][i]/A[i][i];for(let c=i;c<8;c++)A[r][c]-=f*A[i][c];B[r]-=f*B[i];}}return B.map((b,i)=>b/A[i][i]);}
const mp=(u,v)=>{const w=M[6]*u+M[7]*v+1;return[(M[0]*u+M[1]*v+M[2])/w,(M[3]*u+M[4]*v+M[5])/w];};
// ---------- lumiere blanche au bout du conduit + signature
const WH=mk(st,'<div class="F"></div>'),WG=mk(WH,'<div class="F"></div>'),WT=mk(WH,'<div class="F" style="color:#0D0F1B"></div>');
const wl=[['Rebond',28.5,690],['Motion',29,890]].map(([w,a,y])=>[mk(WT,`<div class="t" style="top:${y}px;font-size:236px;font-weight:700;color:#121a4a;text-shadow:none;letter-spacing:-.055em">${w}</div>`),a]);
const wb=mk(WT,'<div class="L" style="width:92px;height:92px;border-radius:46px;background:radial-gradient(circle at 34% 28%,#a9b8ff,#3B5BFF 45%,#1c33c4)"></div>'),wsh=mk(WT,'<div class="L" style="width:120px;height:20px;border-radius:50%;background:#0d0f1b;filter:blur(9px)"></div>'),wt3=mk(WT,'<div class="t" style="top:1240px;font-size:62px;font-weight:600;letter-spacing:-.02em;text-shadow:none">Votre pub, comme au cinéma.</div>');
const wu=mk(WT,'<div class="L" style="left:170px;top:1160px;width:740px;height:13px;border-radius:9px;transform-origin:0 50%;background:linear-gradient(90deg,#3B5BFF,#8fa3ff)"></div>');
const DE=[['<div class="L" style="width:120px;height:120px;border-radius:60px;background:radial-gradient(circle at 32% 26%,#fff,#9fd0ff 30%,#7a7cff 70%,#5a45d8)"></div>',110,330,28.6,0],['<div class="L" style="width:130px;height:130px;border-radius:34px;background:linear-gradient(150deg,#7f97ff,#2f49dc);box-shadow:0 26px 50px #3b5bff55"></div>',830,300,28.8,1],['<div class="L" style="width:170px;height:170px;border-radius:85px;background:radial-gradient(circle at 34% 28%,#dfe6ff,#8f9cff)"></div>',800,1470,29,2],
['<div class="p L" style="width:116px;height:116px;border-radius:58px;background:#fff;box-shadow:0 20px 50px #3b5bff44"><svg width="46" height="50" viewBox="0 0 12 13"><path d="M2 1.500L11 6.500L2 11.500z" fill="#2f49dc" stroke="#2f49dc" stroke-width="2" stroke-linejoin="round"/></svg></div>',150,1450,29.2,3]].map(([h,...q])=>{const e=mk(WT,h);if(h.includes('class="p'))e._d='flex';return[e,...q];});
function white(t){if(!show(WH,t>26.7&&t<30.5))return;const g=sg(t,26.7,28.4),R=40+2300*g**3.2,o=sg(t,30,30.45),a=t<28.5?`radial-gradient(circle ${R.toFixed(0)}px at 540px 957px,#fff 0,#fff ${(100*lp(.12,.8,g)).toFixed(0)}%,rgba(255,255,255,0) 100%)`:'#fff';
 WG.style.background=t<28.5?a:`radial-gradient(60% 34% at ${22+6*Math.sin(t*1.5)}% 24%,#c9d2ff,transparent),radial-gradient(55% 32% at ${82-6*Math.sin(t*1.2)}% 78%,#cfd0ff,transparent),radial-gradient(40% 22% at 70% 12%,#dfe6ff,transparent),#fff`;WG.style.opacity=t<28.5?sg(t,26.7,27.1):1;WH.style.webkitMaskImage=o>0?`radial-gradient(circle at 540px 760px,transparent ${(o*o*1900).toFixed(0)}px,#000 ${(o*o*1900+160).toFixed(0)}px)`:'none';
 show(WT,t>=28.45);DE.forEach(([e,x,y,a,k])=>{const u=t-a;set(e,{x:x+16*Math.sin(t*1.7+k),y:y+20*Math.cos(t*1.4+k*2),r:12*Math.sin(t*1.1+k),s:u>0?spr(u,2.2,.5):0,op:u>0?1:0,bl:k==2?5:0});});
 {const g=o5(sg(t,29.16,29.55));wu.style.transform=`scaleX(${g})`;}wl.forEach(([e,a])=>{const u=t-a;set(e,{y:(1-o5(sg(u,0,.3)))*90,s:(u>0?lp(1.5,1,o5(sg(u,0,.28))):1)*(1+.018*bump(t)),op:cl(u*9),bl:(1-o5(sg(u,0,.25)))*18});});
 const q=(t-28.5)/.5,h=Math.abs(Math.sin(Math.PI*q)),hh=330*h*Math.exp(-Math.max(0,q-1)*.45),x=lp(170,868,sg(t,28.5,30));const sq=h<.12?1-.28*(1-h/.12):1;set(wb,{x:x-46,y:598-hh,sx:2-sq,sy:sq,op:sg(t,28.5,28.56)});set(wsh,{x:x-60,y:684,op:.28*(1-h*.7),s:1-.4*h});
 const u=t-29.5;set(wt3,{y:(1-o5(sg(u,0,.3)))*50,op:cl(u*7)});}
// ---------- separation, etiquettes, etapes
const dv=mk(st,'<div class="L" style="width:6px;height:1920px;background:linear-gradient(#fff0,#fff 12%,#fff 88%,#fff0);box-shadow:0 0 34px 6px #5f78ff"></div>');
const kn=mk(st,'<div class="g p" style="width:128px;height:128px;font-size:46px;letter-spacing:.1em">‹›</div>');
const lb=['Celui-ci ?','Celui-là ?'].map(x=>mk(st,`<div class="g p" style="width:330px;height:104px;font-size:48px;background:#fff;backdrop-filter:none;color:#141b45;text-shadow:none;border:0;box-shadow:0 18px 50px rgba(6,10,40,.45);font-weight:700">${x}</div>`));
const CO=[['Tomate',3.5,800,430,620,215],['Cheddar',4,430,930,60,700],['Steak',4.5,800,1250,700,1020],['Pain',5,430,1590,70,1400]].map(([n,t,x,y,px,py])=>{const w=n.length*31+90,ln=mk(st,`<svg class="F" viewBox="0 0 1080 1920"><path d="M${x} ${y}L${px+w/2} ${py+50}" stroke="#fff" stroke-width="4" pathLength="1" stroke-dasharray="1"/><circle cx="${x}" cy="${y}" r="13" fill="#fff"/><circle cx="${x}" cy="${y}" r="13" fill="none" stroke="#fff" stroke-width="4"/></svg>`);return{t,ln,p:mk(st,`<div class="g p" style="left:${px}px;top:${py}px;width:${w}px;height:100px;font-size:50px;background:#fff;backdrop-filter:none;color:#141b45;text-shadow:none;border:0;box-shadow:0 18px 50px rgba(6,10,40,.45);font-weight:700">${n}</div>`)};});
const NM=['Forme','Matière','Lumière','Caméra'],TS=[12,14,16,18],SW=226;
const seg=mk(st,`<div class="g" style="left:${540-SW*2-14}px;top:1400px;width:${SW*4+28}px;height:118px"></div>`),blob=mk(seg,`<div class="g" style="left:12px;top:10px;height:96px;width:${SW}px;background:linear-gradient(160deg,#8ea0ff,#3B5BFF 60%,#6d8bff)"></div>`),sl=NM.map((n,i)=>mk(seg,`<div class="p" style="position:absolute;left:${13+i*SW}px;top:0;width:${SW}px;height:116px;font-size:44px">${n}</div>`));
const cta=mk(st,'<div class="p" style="position:absolute;left:0;top:1440px;width:1080px;height:120px;gap:30px;font-size:58px">Écrivez-moi<div class="p" style="height:112px;padding:0 42px;border-radius:60px;font-size:54px;background:#fff;backdrop-filter:none;color:#141b45;text-shadow:none;border:0;box-shadow:0 18px 50px rgba(6,10,40,.45);font-weight:700">@rebondmotion</div></div>');
const PD=['parfum','basket','bague','sac','lunettes','casque'],PC=['#ff9a3c','#a6ff3c','#5a7dff','#ff5a8a','#ffb03c','#3cc8ff'];
const SH=mk(st,'<div class="L" style="top:1080px;width:1080px;height:840px;background:linear-gradient(transparent,rgba(3,4,12,.72) 45%,rgba(3,4,12,.8))"></div>');
const TX=[[-.3,1.9,250,150,[['Ce',-.3],['burger',-.3]],[["n'existe",.5],['pas.',.75]]],
[3,5.4,1640,0,[['',3]]],
[5.5,6,1330,190,[['Tout',5.5],['est',5.62]],[['en',5.74],['3D.',5.86]]],
[7.5,8.95,1440,130,[['Lequel',7.5],['est',7.75],['vrai',8],['?',8.25]]],
[9,9.95,780,300,[['Aucun.',9]]],
[10.5,11.95,250,118,[['Vous',10.5],['étiez',10.7]],[['sur',11],['un',11.1],['écran.',11.25]]],
[20,20.98,250,130,[['Maintenant,',20]],[['à',20.5],['vous.',20.6]]],
[21.5,23.98,1440,118,[['Quel',21.5],['que',21.62],['soit',21.75]],[['votre',22],['produit.',22.25]]],
[24.5,25.45,1400,140,[['Votre',24.5],['décor.',24.75]]],[25.5,26.45,1400,140,[['Votre',25.5],['ambiance.',25.75]]],[26.5,27.6,1400,140,[['Votre',26.5],['histoire.',26.75]]]].filter(x=>x[3]).map(([a,z,y,s,...L],id)=>{
 const e=mk(st,`<div class="t" style="top:${y}px;font-size:${s}px;font-weight:600"><svg width="0" height="0" style="position:absolute"><filter id="mb${id}" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="0 0"/></filter></svg>${L.map(l=>`<div class="ln" style="position:relative;display:block"><div style="display:inline-block;position:relative;white-space:pre">${l.map(w=>`<span>${w[0]}</span>`).join(' ')}</div></div>`).join('')}</div>`);
 const gb=e.querySelector('feGaussianBlur'),R=[...e.querySelectorAll('.ln')].map((d,li)=>({b:d.firstChild,S:[...d.querySelectorAll('span')],q:L[li],last:li==L.length-1}));
 const K=R[R.length-1],key=K.S[K.q.length-1].textContent=='?'?K.S[K.q.length-2]:K.S[K.q.length-1],kt=K.q[K.S.indexOf(key)][1];
 key.innerHTML=`<em style="font-style:normal;background:linear-gradient(100deg,#e3e8ff,#8fa3ff 60%,#7088ff);-webkit-background-clip:text;color:transparent;padding:0 .06em .12em 0;margin:0 -.06em -.12em 0;display:inline-block">${key.textContent}</em>`;key.style.position='relative';key.style.textShadow='none';key.firstChild.style.filter='drop-shadow(0 4px 18px rgba(0,0,0,.55))';
 const ul=mk(key,'<div style="position:absolute;left:0;bottom:-.1em;height:.055em;border-radius:1em;width:100%;transform-origin:0 50%;background:linear-gradient(90deg,#5f78ff,#c9d3ff);box-shadow:0 0 22px #5f78ffaa"></div>'),dot=mk(key,'<div style="position:absolute;bottom:-.165em;width:.18em;height:.18em;margin-left:-.09em;border-radius:1em;background:#fff;box-shadow:0 0 26px #8fa3ff"></div>');
 const edge=(l,t)=>{const W=l.W||(l.W=l.b.offsetWidth),E=l.E||(l.E=l.S.map(n=>n.offsetLeft+n.offsetWidth));let v=E[0];for(let k=1;k<E.length;k++)v=lp(v,E[k],o5(sg(t,l.q[k][1]-.04,l.q[k][1]+.3)));return(W-v)/2;};
 return t=>{if(!show(e,t>a-.02&&t<z))return;const x=sg(t,z-.16,z);e.style.opacity=1-x;let vm=0;
  R.forEach(l=>{const o=edge(l,t),v=(edge(l,t+.012)-edge(l,t-.012))/.024;vm=Math.max(vm,Math.abs(v));l.b.style.transform=`translateX(${(o+4*Math.sin(t*1.3)-520*i3(x)).toFixed(1)}px)`;
   l.S.forEach((n,k)=>{const u=sg(t,l.q[k][1],l.q[k][1]+.3),h=o5(u);n.style.opacity=cl(u*3.2);n.style.transform=`translate(${((1-h)*46).toFixed(1)}px,${((1-h)*18).toFixed(1)}px)`;n.style.filter=h<.985?`blur(${((1-h)*15).toFixed(1)}px)`:'none';if(n!==key){const c=sg(t,l.q[k][1]+.1,l.q[k][1]+.36);n.style.color=`rgb(${lp(111,255,c)|0},${lp(134,255,c)|0},255)`;}});});
  const sb=Math.min(16,vm*.011+x*22);gb.setAttribute('stdDeviation',`${sb.toFixed(1)} 0`);e.style.filter=sb>.5?`url(#mb${id})`:'none';
  const g=o5(sg(t,kt+.14,kt+.5));ul.style.transform=`scaleX(${g})`;ul.style.opacity=g>0?1:0;dot.style.left=g*100+'%';dot.style.opacity=g>0?1-sg(t,kt+.8,kt+1.1):0;};});
let PT=null;const full=i=>cx.drawImage(i,0,0,1080,1920),clip=(x,y,w,h,f)=>{cx.save();cx.beginPath();cx.rect(x,y,w,h);cx.clip();f();cx.restore();};
const line=y=>{if(y<=0||y>=1920)return;const g=cx.createLinearGradient(0,y-60,0,y+60);g.addColorStop(0,'#6f86ff00');g.addColorStop(.5,'#cdd6ff');g.addColorStop(1,'#6f86ff00');cx.fillStyle=g;cx.fillRect(0,y-60,1080,120);};
const wy=(t,a,d=.38)=>1920*(1-io3(sg(t,a,a+d)));
const CK=[[10,816,492,0,540,960],[10.85,816,480,1,540,940],[11.9,816,480,1.08,540,930],[12.35,570,475,2.4,540,800],[13.9,580,475,2.5,540,800],[14.35,1075,475,2.36,540,800],[15.9,1070,475,2.44,540,800],[16.35,1075,475,2.4,540,800],[17.9,1060,475,2.5,540,800],[18.35,816,492,2.95,540,780],[19.85,816,492,3.1,540,780],[20.4,816,480,1.02,540,940],[20.95,816,480,1.1,540,940],[21.4,816,492,2.3,540,800],[23.9,816,492,3.2,540,800],[24.35,816,492,0,540,960]];
window.seek=async t=>{
 if(!M){const k=await(await fetch('B/pc/coins.json')).json();M=homo(k.map(([a,b])=>[a*1080,b*1920]));const[m0,m1,m2,m3,m4,m5,m6,m7]=M;ui.style.transform=`matrix3d(${m0},${m3},0,${m6},${m1},${m4},0,${m7},0,0,1,0,${m2},${m5},0,1)`;await ld('B/pc/bureau.jpg');}
 const Zf=1080/(mp(VX+VW,492)[0]-mp(VX,492)[0]);
 // --- image du film
 const s=t+.35;
 if(t<12.4)full(await frk('a',s,0,418));
 const dx=kf(t,[[6,0],[6.4,560,o5],[7,560],[7.3,800,o5],[7.5,800],[7.85,300,o5],[8,300],[8.4,700,o5],[8.5,700],[8.9,540,o5],[9,540],[9.12,-20,i2]]);
 if(t>6&&t<9.12){const f=await frk('a_fil2',s,150,338);clip(0,0,dx,1920,()=>full(f));}
 for(const[d,a,b,z0,z1,sc]of[['a_fil2',12,13.4,150,338,s],['a_forme',13,14.4,310,350,s],['a_mat',14,16.4,338,388,s],['a',16,18.4,0,418,lp(16.35,17.45,sg(t,16,18.4))]])if(t>=a&&t<b){const f=await frk(d,sc,z0,z1),y=wy(t,a);clip(0,y,1080,1920,()=>full(f));line(y);}
 if(t>=18&&t<20.4){const v=await ld('B/v2/0000.jpg');PT=PT||await(await fetch('B/path.json')).json();const y=wy(t,18);clip(0,y,1080,1920,()=>{const z=1.02+.03*(t-18);cx.save();cx.translate(540,960);cx.scale(z,z);cx.translate(-540,-960);full(v);
   const P=PT.map(([a,b])=>[a*1080,(1-b)*1920]),C=[];for(let i=0;i<P.length-1;i++){const g=j=>P[Math.max(0,Math.min(P.length-1,j))];for(let k=0;k<24;k++){const u=k/24,[a,b,c,d]=[g(i-1),g(i),g(i+1),g(i+2)];C.push([0,1].map(m=>.5*(2*b[m]+(c[m]-a[m])*u+(2*a[m]-5*b[m]+4*c[m]-d[m])*u*u+(3*b[m]-a[m]-3*c[m]+d[m])*u**3)));}}
   const h=kf(t,[[18.3,0],[18.5,.22,o3],[18.9,.3],[19,.5,o3],[19.4,.72],[19.5,.85,o3],[19.8,1]]),n=Math.max(2,Math.floor(C.length*h));for(const[w,c]of[[26,'rgba(255,150,60,.25)'],[9,'#ffb35c']]){cx.beginPath();C.slice(0,n).forEach(p=>cx.lineTo(...p));cx.strokeStyle=c;cx.lineWidth=w;cx.lineJoin=cx.lineCap='round';cx.stroke();}
   cx.beginPath();cx.arc(...C[n-1],22+16*bump(t),0,7);cx.fillStyle='#fff';cx.shadowColor='#ffb35c';cx.shadowBlur=50;cx.fill();cx.shadowBlur=0;cx.restore();});line(y);}
 if(t>=20&&t<21.3){const f=await ld('B/a/0418.jpg'),y=wy(t,20);clip(0,y,1080,1920,()=>{cx.filter=`blur(${lp(0,30,sg(t,20.3,20.9))}px)`;cx.drawImage(f,-60,-106,1200,2132);cx.filter='none';});line(y);}
 for(let i=0;i<6;i++){const a=21+i*Q;if(t>=a&&t<a+Q+.3){const f=await ld(`B/prod/${PD[i]}.jpg`),y=wy(t,a,.2),z=1.16-.13*o3(sg(t,a,a+.6));clip(0,y,1080,1920,()=>{cx.save();cx.translate(540,960);cx.scale(z,z);cx.rotate(.03*(1-o3(sg(t,a,a+.4)))*(i%2?1:-1));cx.drawImage(f,-540,-960,1080,1920);cx.restore();});line(y);}}
 if(t>=24){const f=await cimg(t),y=wy(t,24,.25);clip(0,y,1080,1920,()=>full(f));line(y);}
 // --- camera
 const inR=t>10&&t<24.35;show(RM,inR);
 if(inR){const g=j=>kf(t,CK.map(k=>[k[0],j==3&&!k[3]?Zf:k[j]]));let Z=Math.exp(kf(t,CK.map(k=>[k[0],Math.log(k[3]||Zf)])));Z*=1+.014*bump(t)*(Z<4);const[a,b]=mp(g(1),g(2));RM.style.transform=`translate(${(g(4)-a*Z).toFixed(2)}px,${(g(5)-b*Z).toFixed(2)}px) scale(${Z.toFixed(5)})`;
  const act=t<12?0:Math.floor((t-12)/Q)%6;rows.forEach((e,i)=>{const on=t>=12&&t<14&&i==(act+(0))%6;e.style.background=on?'linear-gradient(160deg,#8ea0ff,#3B5BFF)':'#ffffff10';e.style.transform=`scale(${on?1+.06*bump(t):1})`;});
  const pi=t<15.95?0:1;pg.forEach((e,i)=>e.style.opacity=i==pi?1:0);const sa=Math.floor((t-14)/Q)+0;sw.forEach((e,i)=>{const on=t>=14&&t<16&&i<=sa;e.style.outline=on&&i==sa?'8px solid #fff':'none';e.style.transform=`scale(${t<14?.9:on?1+(i==sa?.1*bump(t):0):.8})`;e.style.opacity=on||t<14?1:.45;});
  sli.forEach(([a,b],i)=>{const v=lp([.15,.1,.2][i],[.85,.92,.7][i],o5(sg(t,16+i*Q,16.35+i*Q)));a.style.width=v*372+'px';b.style.left=v*372-28+'px';});
  const cp=[[11.6,900,700],[12,300,190],[12.5,300,300],[13,300,410],[13.5,300,520],[14,1254,240],[14.5,1446,240],[15,1254,456],[15.5,1446,456],[16,1480,265],[16.5,1500,470],[17,1420,676],[17.5,1000,560],[18,760,700],[19,900,300],[20,816,480]];const ci=j=>{let k=cp.findIndex(p=>p[0]>t+.0);if(k<0)return cp[cp.length-1][j];if(!k)return cp[0][j];return lp(cp[k-1][j],cp[k][j],io3(sg(t,cp[k][0]-.3,cp[k][0])));};
  cur.style.transform=`translate(${ci(1)}px,${ci(2)}px)`;cur.style.display=t<20.9?'block':'none';const cc=(t%Q);cur.children[0].style.opacity=t>=12&&t<18?1-sg(cc,0,.28):0;cur.children[0].style.transform=`scale(${.3+1.2*o3(sg(cc,0,.28))})`;
  const pk=Math.floor((t-21)/Q);tint.style.background=t>=21&&t<24.1?PC[Math.min(5,pk)]:'transparent';tint.style.opacity=t>=21?.55+.45*bump(t):0;}
 // --- plein cadre
 const fo=t<=10?1:t<10.5?1-sg(t,10,10.12):sg(t,24.27,24.35);if(show(fc,fo>.003)){fx.drawImage(cv,0,0);fc.style.opacity=fo;const hit=[1,3.5,4,4.5,5,5.5,6,7,7.5,8,8.5,9,24.5,25,25.5,26,26.5,27,27.5,28,30.1,31,31.5,32,32.5,33,33.5].reduce((m,h)=>t>=h?Math.max(m,Math.exp(-9*(t-h))):m,0);const sk=t<2?Math.exp(-5*Math.abs(t-1.02))*(t>1):0;fc.style.transform=`translate(${(16*sk*Math.sin(t*90)).toFixed(1)}px,${(16*sk*Math.cos(t*77)).toFixed(1)}px) scale(${(1.012+.03*hit).toFixed(4)})`;}
 const fl=[[1,.45],[6,.3],[9,.75],[13,.12],[16,.3],[24.02,.4],[31,.15]].reduce((m,[h,a])=>t>=h?Math.max(m,a*Math.exp(-11*(t-h))):m,0);flash.style.opacity=fl;flash.style.display=fl>.004?'block':'none';
 // --- habillage
 CO.forEach((c,i)=>{const u=t-c.t,op=u>0?1-sg(t,5.4,5.5):0;c.ln.style.display=c.p.style.display=op?'block':'none';if(!op)return;c.p.style.display='flex';c.ln.style.opacity=op;c.ln.children[0].style.strokeDashoffset=1-o3(sg(u,0,.18));c.ln.children[2].setAttribute('r',13+50*((u*1.6)%1));c.ln.children[2].style.opacity=1-((u*1.6)%1);c.p.style.opacity=op;c.p.style.transform=`scale(${spr(u-.06,2.8,.5)})`;});
 const so=t>6&&t<9.1?1:0;kn._d='flex';set(dv,{x:dx-3,op:so});set(kn,{x:dx-64,y:896,op:so,s:spr(t-6.05)*(1+.12*bump(t))});
 lb.forEach((e,i)=>{e._d='flex';const a=[6.5,7][i],u=t-a;set(e,{x:i?Math.min(720,dx+36):Math.max(30,dx-366),y:i?300:430,s:u>0?spr(u,2.8,.5):0,op:u>0&&t<9?1:0});});
 set(seg,{y:(1-spr(t-11.9,2,.62))*200,op:t>11.9?1-sg(t,19.85,20):0});let p=0,sp=0;for(let i=1;i<4;i++){const a=sg(t,TS[i]-.06,TS[i]+.3);p+=spr(t-TS[i]+.06,2.3,.6);sp+=Math.sin(a*Math.PI);}
 blob.style.transform=`translateX(${p*SW}px) scale(${1+.28*sp},${1-.16*sp})`;sl.forEach((e,i)=>e.style.opacity=lp(.62,1,cl(1-Math.abs(p-i))));
 cta._d='flex';const cu=t-32.5;set(cta,{s:cu>0?spr(cu,2,.5)*(1+.02*bump(t)):0,op:cu>0?1:0});
 SH.style.opacity=Math.max(sg(t,5.4,5.5)*(1-sg(t,5.95,6.05)),sg(t,7.4,7.5)*(1-sg(t,8.95,9)),sg(t,26.45,26.6)*(1-sg(t,27.45,27.6)));
 TX.forEach(f=>f(t));white(t);
};
document.fonts.load('700 40px "Inter Display"').then(()=>window.ready=true);
