const B=60/124,b=n=>n*B,END=b(56);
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
// words: T(parent,x,y,size,[words],{align,color}) ; .at(t,[times],{exit})
function T(p,x,y,size,words,{cls='',al=.5,w=700}={}){const e=mk(p,`<div class="t ${cls}" style="font-size:${size}px;font-weight:${w}">${words.map(q=>`<span>${q}</span>`).join('')}</div>`);
 e._x=x;e._y=y;e._al=al;e._sp=[...e.children];
 e.at=(t,ts,{ox=0,oy=0,s=1,op=1,dy=70,sk=0}={})=>{if(t<ts[0]-.02||op<=.003){e.style.display='none';return;}e.style.display='block';const W=e._W||(e._W=e.offsetWidth),H=e._H||(e._H=e.offsetHeight);
  e.style.transform=`translate(${(e._x-W*e._al+ox).toFixed(2)}px,${(e._y-H/2+oy).toFixed(2)}px) scale(${s})`;e.style.opacity=op;
  e._sp.forEach((q,i)=>{const u=sg(t,(ts[i]??ts[ts.length-1]),(ts[i]??ts[ts.length-1])+.26),k=o5(u);q.style.transform=`translateY(${((1-k)*dy).toFixed(1)}px) scale(${lp(.86,1,k)})`;q.style.opacity=cl(u*2.6);q.style.filter=k<.985?`blur(${((1-k)*14).toFixed(1)}px)`:'none';});};
 return e;}
const arcs=(p,col,seed)=>{const r=rng(seed);return[[-420,-300,1500],[380,-700,1500],[-900,700,1700],[300,900,1500]].map(([x,y,d],i)=>{x+=(r()-.5)*900;y+=(r()-.5)*900;d*=.75+r()*.5;const e=mk(p,`<div class="arc" style="left:${x}px;top:${y}px;width:${d}px;height:${d}px;background:radial-gradient(circle closest-side,rgba(0,0,0,0) 70%,${col}0a 80%,${col}3a 95%,${col}cc 99.2%,rgba(0,0,0,0) 100%)"></div>`);e._p=r()*6.28;return e;});};
const drift=(A,t)=>A.forEach((e,i)=>e.style.transform=`translate(${70*Math.sin(t*.55+e._p)}px,${80*Math.cos(t*.45+e._p*2)}px) rotate(${t*6*(i%2?1:-1)}deg)`);
const wipe=(e,t,t0,x,y,d=.42)=>{const u=sg(t,t0,t0+d);e.style.clipPath=u>=1?'none':`circle(${(90+2150*i2(u)*.35+2150*.65*io3(u)).toFixed(1)}px at ${x}px ${y}px)`;};

// ---------- impacts
const I1=b(2),I2=b(5),I3=b(8),I4=b(11);
const par=(t,a,c,y0,y1,h)=>{const u=sg(t,a,c);return lp(y0,y1,u)-4*h*u*(1-u);};

// ---------- A  noir : « Suivez la balle. »
const A=mk(st,`<div class="F" style="background:radial-gradient(90% 60% at 50% 45%,#12162e,#05060d 70%)"></div>`);const aA=arcs(A,'#b9c4ff',3);const Aw=mk(A,'<div class="F"></div>');
const a1=T(Aw,540,560,262,['Suivez']),a2=T(Aw,540,1262,262,[...'la'].map(c=>c).concat(['&nbsp;'],[...'balle.']));
// ---------- B  bleu : « Elle écrit. »
const BB=mk(st,`<div class="F" style="background:radial-gradient(100% 70% at 60% 30%,#4f6dff,#2743e6 45%,#1a2fbd)"></div>`);
const Bt=mk(BB,'<div class="F" style="transform-origin:0 0"></div>');const BS=[];for(let i=0;i<16;i++){const r=rng(40+i);BS.push(mk(BB,`<div class="L" style="width:${200+r()*500}px;height:${2+r()*3}px;border-radius:3px;background:linear-gradient(90deg,transparent,rgba(255,255,255,.55),transparent)"></div>`));BS[i]._y=r()*1920;BS[i]._x=r()*2600;BS[i]._v=900+r()*1600;}
const bt=mk(Bt,`<div class="t" style="font-size:360px;left:0;top:0">Elle écrit.</div>`),bu=mk(Bt,`<div class="L" style="height:14px;border-radius:7px;background:#fff"></div>`);
// ---------- C  clair : « Elle montre. »
const C=mk(st,`<div class="F" style="background:radial-gradient(90% 60% at 30% 20%,#fff,#eef0fb 55%,#d9dffa)"></div>`);
const Cw=mk(C,'<div class="F" style="perspective:1500px"></div>');
const CC=[['can',-300,-560,300,380,-7],['jar',290,-610,340,420,6],['perf',-330,560,330,430,5],['drop',310,520,310,390,-6],['candle',-20,-800,230,290,3],['g',0,800,300,240,-3],['jar',-560,-60,220,280,8],['can',560,30,220,280,-8]].map(([im,x,y,w,h,r],i)=>{const e=mk(Cw,`<div class="card" style="left:${540-w/2}px;top:${960-h/2}px;width:${w}px;height:${h}px;${im==='g'?'background:linear-gradient(135deg,#3B5BFF,#8b5cff)':im==='perf'?'background:radial-gradient(circle at 50% 40%,#3050ff,#0b1140)':`background-image:url(assets/${im}.jpg)`}">${im==='g'?'<div style="position:absolute;left:50%;top:50%;margin:-42px 0 0 -26px;border:42px solid transparent;border-left:68px solid #fff;border-right:0"></div>':''}</div>`);if(im==='perf')e._pf=1;return Object.assign(e,{_c:[x,y,r,i]});});
const c1=T(C,540,1190,164,['Elle&nbsp;','montre.'],{cls:'navy'});
// ---------- D  nuit : « Elle vend. »
const D=mk(st,`<div class="F" style="background:radial-gradient(80% 55% at 50% 60%,#1b2a86,#0a0f33 55%,#05071a)"></div>`);const aD=arcs(D,'#5b78ff',9);
const phone=(p,inner)=>mk(p,`<div class="L" style="left:220px;top:470px;width:640px;height:1330px;border-radius:104px;background:linear-gradient(120deg,#8a90a8,#2a2d3c 12%,#14161f 50%,#2d3040 88%,#a2a8c4);padding:12px;box-shadow:0 70px 160px rgba(0,0,0,.6)"><div style="position:relative;width:100%;height:100%;border-radius:92px;background:#05060b;padding:14px"><div class="scr" style="position:relative;width:100%;height:100%;border-radius:80px;overflow:hidden;background:#f4f5fb">${inner}<div style="position:absolute;left:50%;top:22px;width:176px;height:50px;margin-left:-88px;border-radius:25px;background:#000"></div></div></div></div>`);
const Dp=mk(D,'<div class="F" style="perspective:2200px;perspective-origin:50% 45%"></div>');
const ph=phone(Dp,`<div style="position:absolute;left:0;right:0;top:0;height:760px;background:radial-gradient(circle at 50% 45%,#4161ff,#1b2fc0 60%,#101c80)"></div><canvas id="pc" width="588" height="760" style="position:absolute;left:0;top:0"></canvas>
 <div style="position:absolute;left:44px;top:800px;color:#10163f;font:700 62px 'Inter Display';letter-spacing:-.03em">Nocturne</div><div style="position:absolute;left:44px;top:878px;color:#72758E;font:500 34px Inter">Eau de parfum</div>
 <div style="position:absolute;right:44px;top:815px;display:flex;gap:14px"><i style="width:44px;height:44px;border-radius:50%;background:#3B5BFF;box-shadow:0 0 0 5px #f4f5fb,0 0 0 9px #3B5BFF"></i><i style="width:44px;height:44px;border-radius:50%;background:#10163f"></i></div>
 <svg style="position:absolute;right:36px;top:92px" width="70" height="70" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="1.8"><path d="M5 8h14l-1 12H6zM9 8a3 3 0 0 1 6 0"/></svg><div id="bdg" style="position:absolute;right:22px;top:78px;width:46px;height:46px;border-radius:50%;background:#fff;color:#2743e6;font:700 30px/46px Inter;text-align:center">1</div>`);
const d1=T(D,540,320,214,['Elle&nbsp;','vend.']);
const btn=mk(ph.querySelector('.scr'),`<div class="pill" style="left:294px;top:1090px;height:124px;background:#3B5BFF;box-shadow:0 20px 50px rgba(59,91,255,.5);font-size:44px;overflow:hidden"><span>Ajouter au panier</span></div>`);btn._d='flex';
const toast=mk(D,`<div class="pill navy" style="background:#fff;box-shadow:0 30px 80px rgba(0,0,0,.45);font-size:52px;overflow:hidden"><span>Ajouté&nbsp; ✓</span></div>`);toast._d='flex';
// ---------- E  blanc : l'œil
const E=mk(st,`<div class="F" style="background:#fff"></div>`);const Eg=mk(E,`<div class="F" style="background:radial-gradient(90% 60% at 70% 20%,#fff,#eef0fb 60%,#dce2fb)"></div>`);
const Ew=mk(E,'<div class="F" style="transform-origin:540px 860px"></div>');
const eye=mk(Ew,`<svg class="F" viewBox="0 0 1080 1920"><defs><clipPath id="ec"><path id="ep"/></clipPath><radialGradient id="eg" cx=".5" cy=".45" r=".6"><stop offset=".6" stop-color="#fff"/><stop offset="1" stop-color="#c9d1f3"/></radialGradient></defs><path id="ef" fill="url(#eg)"/><g clip-path="url(#ec)"><g id="ir"><image href="assets/ball.png" x="-228" y="-228" width="456" height="456"/><circle r="88" fill="#05071a"/><circle cx="-52" cy="-62" r="30" fill="#fff"/></g></g><path id="es" fill="none" stroke="#10163f" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/><g id="el" stroke="#10163f" stroke-width="16" stroke-linecap="round"></g></svg>`);
const e1=T(Ew,540,1290,130,['Regardez-','vous.'],{cls:'navy'}),e2=T(Ew,540,1280,146,['Vous&nbsp;','la&nbsp;'],{cls:'navy'}),e3=T(Ew,540,1440,146,['suivez&nbsp;','encore.'],{cls:'navy'});e3._sp[1].style.color='#3B5BFF';
// ---------- F  nuit : votre produit à sa place
const Fz=mk(st,`<div class="F" style="background:#05071a;overflow:hidden;transform-origin:0 0"></div>`);
const Fg=mk(Fz,`<div class="F" style="background:radial-gradient(70% 50% at 50% 55%,#4a63ff,#2a38d8 35%,#161b7c 65%,#0a0c3c)"></div>`);const aF=arcs(Fz,'#8ea2ff',21);
const giant=mk(Fz,`<div class="t" style="font-size:560px;top:640px;left:0;color:rgba(255,255,255,.13)">votre produit votre produit</div>`);
const Fc=mk(Fz,`<canvas class="L" width="1080" height="1920"></canvas>`),Fpc=mk(Fz,`<canvas class="L" width="1080" height="1920"></canvas>`);
const f1=T(Fz,540,430,190,['Imaginez']),f2=T(Fz,540,430,164,['votre&nbsp;','produit']),f3=T(Fz,540,625,164,['à&nbsp;','sa&nbsp;','place.']);
// ---------- G  clair : le travail
const G=mk(st,`<div class="F" style="background:radial-gradient(90% 60% at 30% 80%,#fff,#eef0fb 55%,#d5dcfb)"></div>`);const Gw=mk(G,'<div class="F" style="perspective:1800px"></div>');
const g1=T(G,540,420,170,['Vos&nbsp;','images.'],{cls:'navy'});
const G3=['can','drop','candle'].map((im,i)=>mk(Gw,`<div class="card" style="left:360px;top:760px;width:360px;height:450px;background-image:url(assets/${im}.jpg)"></div>`));
const cutT=[0,1].map(k=>mk(G,`<div class="t navy" style="font-size:222px;clip-path:${k?'polygon(-20% 47%,120% 53%,120% 130%,-20% 130%)':'polygon(-20% -30%,120% -30%,120% 53%,-20% 47%)'}">Je coupe.</div>`));
const strip=[0,1].map(k=>{const e=mk(Gw,`<div class="L" style="left:0;top:800px;width:1080px;height:380px;clip-path:${k?'inset(-10% -20% -10% 50%)':'inset(-10% 50% -10% -20%)'}"><div style="position:absolute;left:60px;top:0;width:960px;height:380px;border-radius:44px;background:#0d1233;padding:44px 24px;display:flex;gap:14px;box-shadow:0 40px 90px rgba(10,16,70,.35);overflow:hidden">${['can','drop','candle','jar'].map(i=>`<div style="flex:1;border-radius:20px;background:url(assets/${i}.jpg) center/cover"></div>`).join('')}</div></div>`);return e;});
const g3=T(G,540,460,240,["J","'","a","n","i","m","e","."],{cls:'navy'});
const crv=mk(G,`<svg class="F" viewBox="0 0 1080 1920" fill="none"><path id="cp" stroke="#3B5BFF" stroke-width="12" stroke-linecap="round"/><path id="ch" stroke="#10163f" stroke-width="4" stroke-dasharray="4 14" stroke-linecap="round"/><g id="cn" fill="#fff" stroke="#10163f" stroke-width="7"></g></svg>`);
const g4a=T(G,540,405,150,['Je&nbsp;','cale'],{cls:'navy'}),g4b=T(G,540,580,176,['chaque&nbsp;','son.'],{cls:'navy'});g4b._sp[1].style.color='#3B5BFF';
const wav=mk(G,`<div class="L" style="left:70px;top:1000px;width:940px;height:440px;border-radius:60px;background:#0d1233;box-shadow:0 40px 90px rgba(10,16,70,.4);overflow:hidden"></div>`);const WB=[];for(let i=0;i<29;i++)WB.push(mk(wav,`<div class="L" style="left:${38+i*30}px;top:120px;width:16px;height:200px;border-radius:8px;background:#fff"></div>`));
// ---------- H  bleu : prête à poster
const H=mk(st,`<div class="F" style="background:radial-gradient(100% 70% at 60% 30%,#4f6dff,#2743e6 45%,#1a2fbd)"></div>`);const aH=arcs(H,'#c3ceff',14);const Hp=mk(H,'<div class="F" style="perspective:2200px"></div>');
const ph2=phone(Hp,`<div style="position:absolute;inset:0;background:radial-gradient(70% 50% at 50% 55%,#4a63ff,#2a38d8 35%,#161b7c 65%,#0a0c3c)"></div><canvas id="pc2" width="588" height="1278" style="position:absolute;left:0;top:0"></canvas><div class="t" id="hx" style="left:44px;top:150px;font-size:104px">Votre pub.</div><div style="position:absolute;left:44px;right:44px;bottom:60px;height:8px;border-radius:4px;background:rgba(255,255,255,.28)"><div id="hb" style="height:100%;border-radius:4px;background:#fff"></div></div>`);
const h1=T(H,540,250,146,['Prête&nbsp;','à&nbsp;','poster.']);
const pub=mk(H,`<div class="pill navy" style="background:#fff;font-size:56px;overflow:hidden;box-shadow:0 30px 80px rgba(5,10,60,.45)"><span>Publier</span></div>`);pub._d='flex';
// ---------- Z  fin
const Z=mk(st,`<div class="F" style="background:radial-gradient(80% 45% at 50% 48%,#141a3d,#07091a 60%,#05060d)"></div>`);const aZ=arcs(Z,'#4660e0',33);
const z1=mk(Z,`<div class="t" style="font-size:146px;left:0;top:0"><span>Rebond</span><span>&nbsp;Mot</span><span id="zi">ı</span><span>on</span></div>`);
const z2=T(Z,540,1100,76,['Votre&nbsp;','pub.'],{w:600}),z3=T(Z,540,1195,76,['Pas&nbsp;','celle&nbsp;','de&nbsp;','tout&nbsp;','le&nbsp;','monde.'],{w:600});z3.style.color='#a3adde';
const cta=mk(Z,`<div class="pill" style="height:128px;background:#3B5BFF;font-size:53px;overflow:hidden;box-shadow:0 20px 70px rgba(59,91,255,.55)"><span>Écrivez-moi · @rebondmotion</span></div>`);cta._d='flex';
// ---------- anneaux, balle, traînée
const FX=mk(st,'<canvas class="L" width="1080" height="1920" style="pointer-events:none"></canvas>'),fx=FX.getContext('2d');
const glow=mk(st,`<div class="L" style="width:900px;height:900px;margin:-450px 0 0 -450px;border-radius:50%;background:radial-gradient(circle,rgba(90,120,255,.55),rgba(70,100,255,.18) 35%,transparent 68%)"></div>`);
const ball=mk(st,`<img class="L" src="assets/ball.png" style="width:228px;height:228px;margin:-114px 0 0 -114px">`);
const flash=mk(st,`<div class="F" style="background:#fff"></div>`);

const PF=[];for(let i=0;i<60;i++){const im=new Image();im.src=`perf/${String(i).padStart(4,'0')}.png`;PF.push(im);}
const pf=(g,W,H,i,s,x,y,clr=true)=>{if(clr)g.clearRect(0,0,W,H);const im=PF[Math.round(cl(i,0,59))];if(im.naturalWidth){const w=756*s,h=1344*s;g.drawImage(im,x-w/2,y-h*.5,w,h);}};
const pc=document.getElementById('pc').getContext('2d'),pc2=document.getElementById('pc2').getContext('2d');
{const c=document.createElement('canvas');c.width=330;c.height=430;const e=CC.find(e=>e._pf);e.appendChild(c);e._g=c.getContext('2d');}
const $=i=>document.getElementById(i);
{let s='';for(let k=-2;k<=2;k++){}$('el').innerHTML=s;}
let BW=0,ZI=null;
const HITS=[];// [t,x,y,color]
const P=b(24),SH=b(27);           // produit révélé ; passage au travail
const Cut=15.44,An=b(34),Cale=17.39,Hh=18.55,Pr=b(41.6),Fin=b(44);
const hops=[b(36),b(37),b(38)];

function eyePath(o,dx=0){const cx=540,cy=860,w=400,u=300*o+4,l=230*o+4;return`M${cx-w} ${cy+20} C${cx-w*.55} ${cy-u*1.25},${cx+w*.45} ${cy-u*1.3},${cx+w} ${cy} C${cx+w*.5} ${cy+l*1.25},${cx-w*.5} ${cy+l*1.3},${cx-w} ${cy+20}Z`;}

// état de la balle : x,y,r, écrasement sx/sy, op
function squash(o,t,hits,vy=0){for(const h of hits){const d=t-h;if(d>-.05&&d<.3){const k=d<0?i2(1+d/.05):Math.exp(-d*16)*Math.cos(d*30);o.sy=1-.36*k;o.sx=1+.30*k;}}if(vy){const s=cl(Math.abs(vy)/5200,0,.22);o.sy*=1+s;o.sx*=1-s*.7;}}
function ballAt(t){let o={x:540,y:0,r:95,sx:1,sy:1,op:1,g:1};
 if(t<I1){const u=t/I1;o.y=lp(120,1032,u*u*.85+.15*u);o.x=lp(620,540,u);squash(o,t,[I1],t<I1-.05?1800*u:0);}
 else if(t<I2){o.y=par(t,I1,I2,1032,1080,640);squash(o,t,[I1,I2]);}
 else if(t<I3){const u=sg(t,I2+.05,3.32);// stylo
  const cam=bcam(t);const wx=lp(0,BW+70,io3(u)*.35+u*.65),hop=Math.abs(Math.sin(u*Math.PI*8))*46*(1-u*.3);
  const wy=250-hop;let X=cam.x+wx*cam.s,Y=cam.y+wy*cam.s;const m=o3(sg(t,I2,I2+.16));o.x=lp(540,X,m);o.y=lp(1080,Y,m);o.r=lp(95,62,m);
  if(t>3.32){const v=sg(t,3.32,I3);const c0=bcam(3.32);const X0=c0.x+(BW+70)*c0.s,Y0=c0.y+250*c0.s;o.x=lp(X0,540,o2(v));o.y=lp(Y0,960,v)-4*560*v*(1-v);o.r=lp(62,95,v);}
  squash(o,t,[I2,I3]);}
 else if(t<I4){const u=sg(t,I3,I4);const j=sg(t,b(9.9),I4);o.y=960+10*Math.sin(t*9);o.r=95+14*Math.exp(-(t-I3)*5);if(j>0){o.y=lp(960,1652,j)-4*620*j*(1-j);o.r=lp(95,62,j);}squash(o,t,[I3,I4]);}
 else if(t<6.42){o.x=540;o.y=1652;o.r=62;const u=sg(t,I4,I4+.09);o.op=1-u;squash(o,t,[I4]);}
 else if(t<E0+.55){const u=sg(t,6.42,E0+.32);o.r=lp(62,190,o3(u));o.y=lp(1652,860,u)-4*180*u*(1-u);o.x=540;o.op=t<6.44?0:1-sg(t,E0+.44,E0+.5);}
 else if(t<9.72)o.op=0;
 else if(t<P+.12){const u=sg(t,9.72,10.3);o.y=1080;o.r=lp(8,120,spr((t-9.72)*.9,1.7,.55));const c=sg(t,b(22),P);o.r*=1-.45*i3(c)+.12*Math.sin(t*50)*c*c*.5;o.op=1-sg(t,P,P+.08);o.r*=t>P?1+(t-P)*10:1;}
 else if(t<SH+.1){const a=(t-P)*4.1-.6;o.x=540+Math.cos(a)*430;o.y=1150+Math.sin(a)*120;o.r=lp(0,46+16*Math.sin(a),o3(sg(t,P+.05,P+.4)));o.back=Math.sin(a)<0;const m=io(sg(t,SH-.1,SH+.25));o.y=lp(o.y,700,m);}
 else if(t<Cut-.3){const a=(SH+.1-P)*4.1-.6;const m=o3(sg(t,SH+.1,SH+.5));o.x=lp(540+Math.cos(a)*430,870,m);o.y=lp(1000,730+14*Math.sin(t*5),m);o.r=lp(50,60,m);o.y-=90*Math.max(0,Math.sin(sg(t,14.0,14.35)*3.14));o.r=60;}
 else if(t<An-.12){const k=sg(t,Cut-.3,Cut+.12);const up=o2(sg(t,Cut-.3,Cut-.1)),dn=i2(sg(t,Cut-.1,Cut+.1));o.x=lp(870,540,up);o.y=lp(lp(730,260,up),1560,dn);o.r=62;o.sy=1+.5*Math.sin(dn*3.14);o.sx=1-.3*Math.sin(dn*3.14);const r=sg(t,Cut+.1,An-.12);if(r>0){o.x=lp(540,130,r);o.y=lp(1560,1500,r)-4*300*r*(1-r);}}
 else if(t<b(35.4)){const u=io(sg(t,An-.12,b(35.2)));const p=cpt(u);o.x=p[0];o.y=p[1];o.r=58;}
 else if(t<Hh+.05){const T0=b(35.4),ks=[T0,...hops,Hh+.05],xs=[950,220,540,860,540],ys=[830,920,920,920,960];for(let i=0;i<4;i++)if(t<=ks[i+1]){const u=sg(t,ks[i],ks[i+1]);o.x=lp(xs[i],xs[i+1],u);o.y=lp(ys[i],ys[i+1],u)-4*(i==3?120:210)*u*(1-u);break;}o.r=66;squash(o,t,hops);}
 else if(t<Pr+.25){const u=sg(t,Hh+.05,Hh+.6);o.y=lp(960,1480,u)-4*330*u*(1-u);o.x=lp(540,540,u);o.r=70;o.op=1-sg(t,Hh+.58,Hh+.66);squash(o,t,[Hh+.6]);}
 else{// noir : la balle tombe seule puis rebondit jusqu'au point du i
  const pts=[[Fin,540,985,0],[Fin+b(1),650,985,300],[Fin+b(1.6),730,985,110]];const [zx,zy]=ZI||[700,880];
  if(t<Fin){const u=sg(t,Pr+.55,Fin);o.x=540;o.y=lp(-160,985,i2(u));o.op=t<Pr+.55?0:1;o.r=80;squash(o,t,[Fin],t<Fin-.05?2400*u:0);}
  else if(t<Fin+b(1)){const u=sg(t,Fin,Fin+b(1));o.x=lp(540,300,u);o.y=par(t,Fin,Fin+b(1),985,860,330);o.r=lp(80,60,u);squash(o,t,[Fin,Fin+b(1)]);}
  else{const u=sg(t,Fin+b(1),Fin+b(2));o.x=lp(300,zx,u);o.y=par(t,Fin+b(1),Fin+b(2),860,zy,260);o.r=lp(60,20,i2(u));if(u>=1){const d=t-Fin-b(2);o.y-=Math.abs(Math.sin(d*9))*46*Math.exp(-d*4.5);}}
 }
 return o;}
const E0=b(13.6);
function bcam(t){// caméra du mot écrit : suit la plume, puis recule
 const u=sg(t,I2+.05,3.32),wx=lp(0,BW+70,io3(u)*.35+u*.65);const z=io(sg(t,3.2,3.62));const s=lp(1.12,900/(BW||1),z);
 return{s,x:lp(640-wx*1.12*.98,90,z)-0,y:lp(800,1035,z)};}
const C0=[130,1500],C1=[520,1500],C2=[420,760],C3=[950,830];
const cpt=u=>[0,1].map(k=>(1-u)**3*C0[k]+3*(1-u)**2*u*C1[k]+3*(1-u)*u*u*C2[k]+u**3*C3[k]);

function rings(t){fx.clearRect(0,0,1080,1920);const R=(t0,x,y,c,n=2,m=900)=>{for(let k=0;k<n;k++){const u=sg(t,t0+k*.07,t0+k*.07+.6);if(u<=0||u>=1)continue;fx.beginPath();fx.ellipse(x,y,80+m*o3(u),(80+m*o3(u))*.999,0,0,7);fx.lineWidth=16*(1-u);fx.strokeStyle=c;fx.globalAlpha=(1-u)*.8;fx.stroke();}
  const r=rng(Math.round(t0*100));for(let i=0;i<22;i++){const a=r()*6.28,v=300+r()*700,z=4+r()*9,u=sg(t,t0,t0+.45+r()*.3);if(u<=0||u>=1)continue;fx.globalAlpha=1-u;fx.fillStyle=c;fx.beginPath();fx.arc(x+Math.cos(a)*(70+v*o3(u)),y+Math.sin(a)*(70+v*o3(u))*.8+260*u*u,z*(1-u*.6),0,7);fx.fill();}};
 R(I1,540,1110,'#cdd6ff',1,600);R(I2,540,1080,'#ffffff');R(I3,540,960,'#3B5BFF');R(I4,540,1652,'#9fb2ff',2,600);R(P,540,1080,'#ffffff',3,1100);hops.forEach((h,i)=>R(h,[220,540,860][i],980,'#3B5BFF',1,240));R(Hh+.6,540,1480,'#ffffff',2,500);R(Pr,540,1480,'#ffffff',2,800);R(Fin,540,1065,'#5b78ff',3,1000);if(ZI)R(Fin+b(2),ZI[0],ZI[1],'#9fb2ff',1,160);
 fx.globalAlpha=1;}

Fz.style.zIndex=2;[FX,glow,ball].forEach(e=>e.style.zIndex=5);[Z,H].forEach(e=>e.style.zIndex=3);flash.style.zIndex=6;
window.seek=t=>{
 // A
 if(show(A,t<I2+.45)){drift(aA,t);const cy=1750*io(sg(t,I1+.22,I1+.85));const hit=t>I1?Math.exp(-(t-I1)*9)*Math.cos((t-I1)*26):0;Aw.style.transform=`translateY(${cy+hit*34}px) scale(${1+.05*t})`;Aw.style.transformOrigin='540px 1000px';
  a1.at(t,[.10]);const n=[.52,.56,.6,.62,.65,.68,.71,.74,.77];a2.at(t,n);if(t>I1)a2._sp.forEach((q,i)=>{const d=t-I1-Math.abs(i-4.2)*.022;const k=d>0?Math.exp(-d*8)*Math.sin(d*28):0;q.style.transform=`translateY(${k*(95-Math.abs(i-4.2)*12)}px) rotate(${k*(i-4.2)*3}deg) scaleY(${1-k*.22})`;});}
 // B
 if(show(BB,t>=I2&&t<I3+.45)){wipe(BB,t,I2,540,1080);const c=bcam(t);Bt.style.transform=`translate(${c.x}px,${c.y}px) scale(${c.s})`;const u=sg(t,I2+.05,3.32),wx=lp(0,BW+70,io3(u)*.35+u*.65);bt.style.clipPath=`inset(-20% ${Math.max(-60,BW-wx+6)}px -30% -10%)`;bu.style.width=Math.max(0,Math.min(wx,BW))*sg(t,3.0,3.05)+'px';const w2=o5(sg(t,3.28,3.62));bu.style.width=BW*w2+'px';bu.style.transform='translate(0,392px)';
  BS.forEach(e=>{const x=2000-((t-I2)*e._v+e._x)%3000;e.style.transform=`translate(${x}px,${e._y}px)`;e.style.opacity=.7*(1-sg(t,3.2,3.5));});}
 // C
 if(show(C,t>=I3&&t<I4+.45)){wipe(C,t,I3,540,960);const ex=i3(sg(t,b(9.9),I4+.15));Cw.style.transform=`scale(${1+.06*(t-I3)}) rotate(${(t-I3)*-2.5}deg)`;Cw.style.transformOrigin='540px 960px';
  CC.forEach(e=>{const[x,y,r,i]=e._c;const d=t-I3-.03-i*.028,k=spr(d,1.9,.55),z=ex*1300;set(e,{x:x*k*(1+ex*1.6),y:y*k*(1+ex*1.6),z:lp(-900,(i%3)*60-60,cl(k,0,1.2))+z*0,s:(1+ex*1.5)*cl(k,.05,1.3),r:r*k+(1-k)*60*(i%2?1:-1),ry:14*Math.sin(t*2+i)+(1-cl(k))*70,rx:10*Math.cos(t*1.7+i),op:cl(d*14)*(1-sg(ex,.75,1)),bl:ex*10});if(e._pf)pf(e._g,330,430,20+t*4,.36,165,205);});
  c1.at(t,[4.17,4.27],{s:1+ex*.6,oy:ex*300,op:1-sg(ex,.3,.8)});}
 // D
 if(show(D,t>=b(9.9)+.0&&t<E0+.5&&t>=I4-.2)){D.style.clipPath='none';D.style.opacity=1;if(t<I4+.4){const u=sg(t,I4-.2,I4+.16);D.style.clipPath=`inset(${lp(100,0,io3(u))}% 0 0 0 round ${lp(200,0,u)}px)`;}drift(aD,t);
  const en=o5(sg(t,I4-.22,I4+.4)),hit=t>I4?Math.exp(-(t-I4)*8)*Math.sin((t-I4)*24):0;const pr=t>5.77?Math.exp(-(t-5.77)*12)*Math.sin((t-5.77)*30):0;const zo=io3(sg(t,6.2,6.9));
  set(ph,{y:lp(1500,0,en)+hit*46+pr*14,ry:lp(-46,-13+9*Math.sin((t-5.3)*1.6),en),rx:lp(30,7,en)+hit*5,r:lp(8,1.5,en),s:lp(.9,1,en)*(1-zo*.1)});
  pf(pc,588,760,8+(t-5)*22,.56,294,400);const w=lp(124,500,spr(t-I4-.02,2.4,.6)),cb=io3(sg(t,6.22,6.42)),ww=lp(w,124,cb);btn.style.width=ww+'px';btn.style.marginLeft=-ww/2+'px';btn.style.opacity=t>I4?1-sg(t,6.42,6.46):0;btn.style.transform=`scale(${1-pr*.12+hit*.06})`;btn.firstChild.style.opacity=sg(t,I4+.12,I4+.25)*(1-sg(t,6.2,6.3));
  $('bdg').style.transform=`scale(${spr(t-5.85,2.8,.42)})`;d1.at(t,[5.60,5.72],{s:1+.04*(t-5.6),op:1-sg(t,6.4,6.6),oy:-300*i3(sg(t,6.35,6.65))});
  // le message blanc grossit et devient le plan suivant
  const a=spr(t-5.9,2.3,.6),g=io(sg(t,6.38,E0+.2));const tw=lp(330*cl(a,0,1.2),1300,g),th=lp(124*cl(a,0,1.1),2300,g);toast.style.width=tw+'px';toast.style.height=th+'px';toast.style.borderRadius=lp(62,240,g)+'px';toast.style.transform=`translate(${540-tw/2}px,${lp(lp(600,690,a),960,g)-th/2}px)`;toast.style.display=t>5.9?'flex':'none';toast.firstChild.style.opacity=sg(t,6.0,6.1)*(1-sg(t,6.38,6.46));}
 // E
 if(show(E,t>=E0+.18&&t<10.0)){const op=spr(t-E0-.24,2.2,.62);let o=cl(op,0,1.15);for(const bk of[b(15.45)]){const d=Math.abs(t-bk);if(d<.09)o*=d/.09;}
  const zi=sg(t,9.0,9.66),zs=1+i3(zi)*26+.03*(t-7);const look=(t<7.2)?[0,0]:[kf(t,[[7.15,0],[7.3,-150,o3],[7.5,-150],[7.68,-90,o3],[7.95,40,o3],[8.05,-120,o3],[8.36,-120],[8.52,130,o3],[8.95,130],[9.1,0,io3]]),kf(t,[[7.15,0],[7.3,30],[7.7,60],[8.05,85,o3],[8.95,85],[9.1,0,io3]])];
  const ix=540+look[0],iy=868+look[1]*.7;Ew.style.transformOrigin=`${ix}px ${iy}px`;Ew.style.transform=`translate(0,${lp(0,960-868,i2(zi))}px) scale(${zs})`;
  const p=eyePath(o);for(const i of['ep','ef','es'])$(i).setAttribute('d',p);$('ir').setAttribute('transform',`translate(${ix},${iy}) scale(${lp(1,.93,Math.abs(look[0])/150)},1)`);
  $('ir').children[1].setAttribute('r',88*sg(t,E0+.3,E0+.5)*(1+.1*Math.sin(t*4)));$('ir').children[2].setAttribute('r',30*sg(t,E0+.35,E0+.5)*(1-zi*3>0?1-zi*3:0));
  const x1=i3(sg(t,7.5,7.72));e1.at(t,[6.74,7.15],{ox:-1100*x1,s:1+.03*(t-6.7)});e2.at(t,[7.72,7.88],{dy:90});e3.at(t,[8.02,8.38],{dy:90});}
 // F
 const inG=io(sg(t,SH-.02,SH+.42));
 if(show(Fz,t>=9.6&&t<Cut-.05)){Fz.style.opacity=sg(t,9.6,9.68);drift(aF,t);Fg.style.opacity=lp(.0,1,Math.max(.28*sg(t,9.7,10.4),sg(t,P-.02,P+.06)));
  const pres=sg(t,P,P+.5);giant.style.opacity=o3(sg(t,P,P+.25));giant.style.transform=`translateX(${lp(300,-1500,sg(t,P,P+3.4))-500*o5(sg(t,P,P+.6))}px)`;
  const ex=i3(sg(t,P-.12,P+.06));f1.at(t,[10.30],{ox:-1200*i3(sg(t,10.62,10.8))});f2.at(t,[10.79,10.95],{oy:-700*ex});f3.at(t,[11.37,11.47,11.56],{oy:-900*ex});
  const g=Fc.getContext('2d');g.clearRect(0,0,1080,1920);if(t<P+.1){const c=sg(t,10,P);for(let k=0;k<9;k++){const sp=1.6+k*.23,a0=t*sp*(1+2.2*c*c)*2+k*.9,rr=lp(560+k*28,150+k*20,i2(c)),el=.34+.07*(k%4);g.save();g.translate(540,1080);g.rotate(k*.7);for(let j=0;j<18;j++){g.beginPath();g.ellipse(0,0,rr,rr*el,0,a0-j*.05,a0-j*.05-.055,true);g.strokeStyle=k%3?'#7f97ff':'#fff';g.globalAlpha=(1-j/18)*sg(t,9.9,10.4)*(.35+.65*c);g.lineWidth=7*(1-j/22);g.stroke();}g.restore();}g.globalAlpha=1;}
  const q=Fpc.getContext('2d');q.clearRect(0,0,1080,1920);if(t>=P){const k=spr(t-P,2.2,.55),s=lp(.35,1.72,k)*(1+.045*(t-P)),fr=lp(0,44,o3(sg(t,P,P+1.2)))+10*sg(t,P+.7,P+3.2);q.globalAlpha=cl((t-P)*16);pf(q,1080,1920,fr,s,540,lp(1040,930,cl(k,0,1.1)),false);q.globalAlpha=1;
    // reflet au sol
    const sw=sg(t,P+.25,P+1.0);if(sw>0&&sw<1){q.globalCompositeOperation='source-atop';const gx=lp(-200,1300,io3(sw));const G=q.createLinearGradient(gx-160,0,gx+160,120);G.addColorStop(0,'rgba(255,255,255,0)');G.addColorStop(.5,'rgba(255,255,255,.55)');G.addColorStop(1,'rgba(255,255,255,0)');q.fillStyle=G;q.fillRect(0,0,1080,1920);q.globalCompositeOperation='source-over';}}
  // le plan entier rétrécit en carte
  if(inG>0){const s=lp(1,.42,inG),up=0;const ex2=i3(sg(t,Cut-.42,Cut-.12));Fz.style.transform=`translate(${540-540*s+ex2*0}px,${lp(0,960-960*s+30,inG)}px) rotate(${-5*Math.sin(inG*3.14)}deg) scale(${s*(1-.6*ex2)},${s*(1-.6*ex2)})`;Fz.style.transformOrigin='0 0';Fz.style.clipPath=`inset(${lp(0,380,inG)}px ${lp(0,70,inG)}px ${lp(0,380,inG)}px ${lp(0,70,inG)}px round ${lp(0,100,inG)}px)`;if(ex2>0){const S=s*(1-.6*ex2);Fz.style.transform=`translate(${540-540*S}px,${990-960*S}px) scale(${S})`;Fz.style.opacity=1-ex2;}}else{Fz.style.transform='none';Fz.style.clipPath='none';}}
 // G
 if(show(G,t>=SH-.02&&t<Hh+.5)){const out=i3(sg(t,Cut-.42,Cut-.12));
  g1.at(t,[13.95,14.08],{oy:-900*out});
  G3.forEach((e,i)=>{const d=t-13.62-i*.12,k=spr(d,2.1,.6);const X=[-330,330,0][i],Y=[-60,-20,500][i];set(e,{x:X*k+(1-k)*0,y:lp(900,Y+18*Math.sin(t*2+i),k)+0,r:[-9,8,-3][i]*k,ry:(1-cl(k))*-60,s:.86*(1-.6*out),op:cl(d*10)*(1-out)});e.style.zIndex=i==2?3:0;});
  // coupe
  const ci=o5(sg(t,Cut-.36,Cut-.02)),cs=sg(t,Cut,Cut+.02),dd=t-Cut,sep=spr(dd,2.4,.6),co=i3(sg(t,An-.34,An-.08)),on=t>Cut-.36&&t<An;
  strip.forEach((e,k)=>{if(!show(e,on))return;const g=k?1:-1;const fall=k?i2(sg(t,Cut+.3,An))*1500:0;e.style.transformOrigin='540px 190px';e.style.transform=`translate(${lp(1200,0,ci)+(dd>0?g*46*sep:0)-(k?0:co*1200)}px,${(dd>0?g*22*sep:0)+fall}px) rotate(${dd>0?g*4.5*sep+(k?fall*.02:0):0}deg)`;});
  cutT.forEach((e,k)=>{if(!show(e,t>Cut-.2&&t<An))return;const W=e._W||(e._W=e.offsetWidth);const a=o5(sg(t,Cut-.2,Cut+.02)),g=k?1:-1;e.style.transform=`translate(${540-W/2+(dd>.05?g*26*spr(dd-.05,2.4,.55):0)}px,${330+(1-a)*90+(dd>.05?g*16*spr(dd-.05,2.4,.55):0)-co*900}px)`;e.style.opacity=a;e.style.filter=a<.98?`blur(${(1-a)*16}px)`:'none';});
  // anime
  const ao=i3(sg(t,b(35.15),b(35.5)));g3.at(t,[0,1,2,3,4,5,6,7].map(i=>An-.12+i*.035),{oy:-900*ao});g3._sp.forEach((q,i)=>{const d=t-An-.1-i*.05;if(d>0){const y=-Math.abs(Math.sin(d*7))*130*Math.exp(-d*2.4);q.style.transform=`translateY(${y}px) rotate(${y*.06*(i%2?1:-1)}deg)`;}});
  if(show(crv,t>An-.15&&t<b(35.6))){const u=io(sg(t,An-.12,b(35.2)));let p='';for(let i=0;i<=40;i++){const q=cpt(u*i/40);p+=(i?'L':'M')+q[0].toFixed(1)+' '+q[1].toFixed(1);}$('cp').setAttribute('d',p);const a=o3(sg(t,An-.12,An+.15));$('ch').setAttribute('d',`M${C0} L${lp(C0[0],C1[0],a)} ${lp(C0[1],C1[1],a)} M${C3} L${lp(C3[0],C2[0],a)} ${lp(C3[1],C2[1],a)}`);$('cn').innerHTML=[[lp(C0[0],C1[0],a),C1[1]],[lp(C3[0],C2[0],a),lp(C3[1],C2[1],a)]].map(q=>`<circle cx="${q[0]}" cy="${q[1]}" r="19"/>`).join('')+[C0,C3].map(q=>`<rect x="${q[0]-18}" y="${q[1]-18}" width="36" height="36" transform="rotate(45 ${q[0]} ${q[1]})"/>`).join('');crv.style.opacity=1-ao;crv.style.transform=`translateY(${ao*500}px)`;}
  // son
  g4a.at(t,[17.19,17.36]);g4b.at(t,[17.62,17.82],{s:1+.05*sg(t,17.8,18.6)});
  if(show(wav,t>b(35.3))){const w=spr(t-b(35.3),2,.62),h=io(sg(t,Hh,Hh+.4));wav.style.transform=`translateY(${lp(1100,0,w)}px)`;WB.forEach((e,i)=>{const n=Math.abs(Math.sin(i*1.7)*.6+Math.sin(i*.63)*.4);let a=.14+.42*n*(.7+.3*Math.sin(t*14+i));hops.forEach((q,k)=>{const d=t-q-Math.abs(i-[5,14.5,24][k])*.012;if(d>0)a+=.95*Math.exp(-d*9)*Math.exp(-(((i-[5,14.5,24][k])/5.5)**2));});e.style.transform=`scaleY(${cl(a,.06,1.75)})`;const lit=(t-b(35.6))/(Hh-b(35.6))*29;e.style.background=i<lit?'#6f8bff':'#fff';});}}
 // H
 if(show(H,t>=Hh&&t<Pr+.75)){wipe(H,t,Hh,540,960,.4);drift(aH,t);const en=o5(sg(t,Hh+.1,Hh+.7)),hit=t>Hh+.6?Math.exp(-(t-Hh-.6)*9)*Math.sin((t-Hh-.6)*26):0,pp=t>Pr?Math.exp(-(t-Pr)*12)*Math.sin((t-Pr)*30):0,up=i3(sg(t,Pr+.12,Pr+.5));
  set(ph2,{y:lp(1500,-40,en)+hit*36+pp*20-up*2400,ry:lp(50,12-9*Math.sin((t-19)*1.7),en),rx:lp(30,6,en),r:lp(-8,-1.5,en),s:.92});
  pf(pc2,588,1278,10+(t-Hh)*24,1.05,294,690);$('hb').style.width=lp(10,96,sg(t,Hh+.3,Pr+.1))+'%';$('hx').style.opacity=sg(t,Hh+.6,Hh+.75);$('hx').style.transform=`translateY(${(1-o5(sg(t,Hh+.6,Hh+.9)))*60}px)`;
  h1.at(t,[19.42,19.62,19.74],{oy:-900*up});const w=lp(140,430,spr(t-Hh-.6,2.4,.6));pub.style.display=t>Hh+.59&&up<1?'flex':'none';pub.style.width=w+'px';pub.style.height='140px';pub.style.transform=`translate(${540-w/2}px,${1410+hit*16}px) scale(${1-pp*.2+ -up})`;pub.firstChild.style.opacity=sg(t,Hh+.72,Hh+.85);}
 // Z
 if(show(Z,t>=Pr+.3)){const u=sg(t,Pr+.3,Pr+.62);Z.style.clipPath=u<1?`inset(${lp(100,0,io3(u))}% 0 0 0)`:'none';Z.style.opacity=1;drift(aZ,t*.7);aZ.forEach(e=>e.style.opacity=.55*sg(t,Fin,Fin+.5)+.0);
  const W=z1._W||(z1._W=z1.offsetWidth);const hit=t>Fin?Math.exp(-(t-Fin)*8)*Math.sin((t-Fin)*22):0;z1.style.transform=`translate(${540-W/2}px,${860}px)`;[...z1.children].forEach((q,i)=>{const t0=i?Fin+b(.95):Fin+.0;const k=o5(sg(t,t0,t0+.35));q.style.opacity=cl((t-t0)*9);q.style.transform=`translateY(${(1-k)*110+hit*12}px)`;q.style.filter=k<.985?`blur(${(1-k)*16}px)`:'none';});
  z2.at(t,[22.72,23.08]);z3.at(t,[23.69,23.81,24.0,24.16,24.36,24.44]);const c=spr(t-b(52),2.1,.62),w=lp(128,850,c);cta.style.display=t>b(52)?'flex':'none';cta.style.width=w+'px';cta.style.transform=`translate(${540-w/2}px,1330px) scale(${cl(c*1.6,0,1)*(1+.018*Math.sin((t-b(52))*6.28/b(2)))})`;cta.firstChild.style.opacity=sg(t,b(52)+.12,b(52)+.3);}
 rings(t);
 const o=ballAt(t);
 set(ball,{x:o.x,y:o.y+(1-o.sy)*o.r,s:o.r/95,sx:o.sx,sy:o.sy,op:o.back?o.op*lp(.12,1,sg(Math.abs(o.x-540),150,270)):o.op});if((t>I2+.1&&t<I3+.12)||(t>Hh+.1&&t<Pr+.3))ball.style.filter='grayscale(1) brightness(2.5) contrast(.8)';if(t>Fin+b(1.7))ball.style.filter='brightness('+lp(1,1.7,sg(t,Fin+b(1.7),Fin+b(2)))+')';const dark=t<I2||(t>9.7&&t<SH)||t>Pr+.4;set(glow,{x:o.x,y:o.y,s:o.r/95*(o.r<30?1.2:1),op:o.op*(dark?1:.45)*(.9)});
 const fl=t>=P-.03?(t<P?sg(t,P-.03,P):1-o2(sg(t,P,P+.2))):0;flash.style.opacity=fl*.85;flash.style.display=fl>0?'block':'none';
};
Promise.all([document.fonts.ready,...[...document.images,...PF].map(i=>i.decode().catch(()=>0))]).then(()=>{BB.style.display='block';BW=bt.offsetWidth;Z.style.display='block';const zi=$('zi'),W=z1.offsetWidth;z1.style.transform='none';ZI=[540-W/2+zi.offsetLeft+zi.offsetWidth/2,860+z1.offsetHeight*.235];seek(0);window.ready=true;});
