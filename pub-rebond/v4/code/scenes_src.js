// Rebond Motion v4 — « La preuve, c'est vous ». Chaque mot fait ce qu'il dit.
// Temps des mots (voix provisoire, mesurés par Whisper) : modifier K quand la vraie voix arrive.
const K={stop:0.15,prouve:1.67,trente:2.61,scroll:3.919,aussi:5.119,photo:6.046,posee:6.246,passent:7.266,achete:8.448,ailleurs:8.968,regardez:10.008,vous:10.438,encore:10.868,oeil:12.396,suit:12.556,bouge:13.196,empecher:14.522,boisson:15.422,parfum:16.908,appli:18.487,imaginez:21.134,ici:22.34,tourne:23.381,brille:24.372,envie:25.448,client:26.626,partait:27.046,reste:28.065,fin:30.254,reste2:31.05,preuve:33.082,envoyez:34.356,produit:35.756,rebond:36.75,END:41.5};
const BLUE='#2236e0',NAVY='#1A2141';
const ST=$('stage');
const WD=mk(ST,`<div id="wd" class="L" style="width:1080px;height:1920px;transform-origin:540px 960px"></div>`);
// ---------------------------------------------------------------- backgrounds
const BGA=mk(WD,`<div id="bgA" class="bg" style="background-image:url(${BG.A})"></div>`);
const BGV=mk(WD,`<div id="bgV" class="bg" style="background-image:url(${BG.V})"></div>`);
const BGC=mk(WD,`<div id="bgC" class="bg" style="background-image:url(${BG.C})"></div>`);
const BGF=mk(WD,`<div id="bgF" class="bg" style="background-image:url(${BG.F})"></div>`);
// ---------------------------------------------------------------- feed of posed product photos (stock, Mixkit)
const PH=['p27467','p381','p44119','p50417','p2801','p51134'];
const FEED=mk(WD,`<div id="feed" class="L" style="width:1080px;height:1920px;transform-origin:540px 960px"></div>`);
const COLS=[0,1,2].map(c=>mk(FEED,`<div id="col${c}" class="L" style="width:1080px;height:1920px"></div>`));
const CARDH=820,PITCH=880;
COLS.forEach((col,c)=>{for(let i=0;i<9;i++){const p=PH[(i+c*2)%PH.length];
 mk(col,`<div id="c${c}_${i}" class="card" style="left:160px;top:${560-i*PITCH}px;width:760px;height:${CARDH}px;background:#fff">
  <div style="position:absolute;left:0;top:0;width:760px;height:760px;background:url(assets/stock/${p}.jpg) center/cover"></div>
  <div style="position:absolute;left:28px;top:772px;width:300px;height:14px;border-radius:7px;background:#e3e5ee"></div>
  <div style="position:absolute;left:28px;top:796px;width:180px;height:10px;border-radius:5px;background:#eef0f6"></div></div>`);}});
const TOPSH=mk(WD,`<div id="topsh" class="L" style="width:1080px;height:760px;background:linear-gradient(180deg,rgba(0,0,0,.78),rgba(0,0,0,.45) 55%,rgba(0,0,0,0))"></div>`);
const CART_SVG=`<svg width="150" height="150" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M3 4h2.2l2.1 11.2a1.6 1.6 0 0 0 1.6 1.3h8.6a1.6 1.6 0 0 0 1.6-1.2L21 8H6.3"/><circle cx="9.5" cy="20" r="1.4"/><circle cx="17.5" cy="20" r="1.4"/></svg>`;
const CART=mk(WD,`<div id="cart" class="L" style="width:260px;height:260px;margin:-130px 0 0 -130px;border-radius:70px;display:flex;align-items:center;justify-content:center" class="glass">${CART_SVG}</div>`);
CART.classList.add('glass');
// ---------------------------------------------------------------- 3D sequences (can, perfume, phone)
const CAN=mk(WD,`<canvas id="can" class="L" width="1080" height="1920" style="width:1080px;height:1920px;transform-origin:540px 980px"></canvas>`);
const PERF=mk(WD,`<canvas id="perf" class="L" width="1080" height="1920" style="width:1080px;height:1920px;transform-origin:540px 980px"></canvas>`);
//@PHONE
const SHOCK=mk(WD,`<div id="shock" class="L" style="left:540px;top:960px;width:10px;height:10px;margin:-5px;border-radius:50%;box-shadow:0 0 0 6px rgba(200,215,255,.9),0 0 40px 10px rgba(140,170,255,.6)"></div>`);
// ---------------------------------------------------------------- eye (stock, Mixkit 367)
const EYE=mk(WD,`<div id="eye" class="L" style="left:160px;top:520px;width:760px;height:760px;border-radius:50%;overflow:hidden;box-shadow:0 0 0 3px rgba(255,255,255,.35),0 40px 120px rgba(0,0,0,.55)"><canvas id="eyeC" width="760" height="760"></canvas></div>`);
// ---------------------------------------------------------------- "votre produit" box + silhouette
const BOX=mk(WD,`<div id="box" class="L" style="left:250px;top:560px;width:580px;height:760px">
 <svg width="580" height="760" style="position:absolute;left:0;top:0;overflow:visible"><rect id="boxR" x="3" y="3" width="574" height="754" rx="60" fill="rgba(255,255,255,.55)" stroke="${BLUE}" stroke-width="5" stroke-dasharray="22 16" pathLength="1000"/></svg>
 <div id="boxL" style="position:absolute;left:0;width:580px;top:680px;text-align:center;font:600 38px Inter;color:#4E5682">Votre produit</div>
 <div id="sil" style="position:absolute;left:190px;top:120px;width:200px;height:500px;transform-origin:100px 250px">
  <div id="silCap" style="position:absolute;left:62px;top:0;width:76px;height:90px;border-radius:18px;background:linear-gradient(90deg,#7b8196,#d7dae6 45%,#8d93a8)"></div>
  <div id="silB" style="position:absolute;left:0;top:84px;width:200px;height:416px;border-radius:60px;overflow:hidden;background:linear-gradient(90deg,#9aa0b6,#eceef6 42%,#a7adc2 70%,#8a90a6)">
   <div id="silCol" style="position:absolute;inset:0;background:linear-gradient(160deg,#ffb27a,#ff6b8b 45%,#7c4dff);opacity:0"></div>
   <div id="silSh" style="position:absolute;top:-40px;left:-120px;width:90px;height:520px;background:linear-gradient(90deg,rgba(255,255,255,0),rgba(255,255,255,.95),rgba(255,255,255,0));transform:rotate(14deg);filter:blur(4px)"></div></div></div>
 <div id="arrow" style="position:absolute;left:520px;top:-150px;font:700 90px Inter;color:${BLUE}">↓</div></div>`);
const CHECK=mk(WD,`<div id="check" class="L" style="width:120px;height:120px;margin:-60px 0 0 -60px;border-radius:50%;background:${BLUE};display:flex;align-items:center;justify-content:center;box-shadow:0 14px 40px rgba(34,54,224,.45)"><svg width="64" height="64" viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5" stroke="#fff" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></div>`);
// ---------------------------------------------------------------- chat bubble (envoyez une photo)
const CHAT=mk(WD,`<div id="chat" class="L" style="left:250px;top:640px;width:580px;height:700px;border-radius:52px 52px 14px 52px;overflow:hidden;background:#2e46ff;box-shadow:0 40px 100px rgba(10,20,90,.5)">
 <canvas id="chatC" width="560" height="560" style="position:absolute;left:10px;top:10px;border-radius:44px;background:#e9ebf3"></canvas>
 <div style="position:absolute;left:36px;top:598px;font:600 40px Inter">Voici mon produit</div>
 <div style="position:absolute;right:36px;top:652px;font:500 24px Inter;opacity:.7">Envoyé</div></div>`);
// ---------------------------------------------------------------- chrono pill (the real elapsed time)
const CHR=mk(ST,`<div id="chr" class="L" style="left:0;top:0;height:96px;padding:0 34px 0 28px;border-radius:48px;display:flex;align-items:center;gap:18px;font:700 50px Inter;font-variant-numeric:tabular-nums;transform-origin:50% 50%" class="glass"><div id="chrDot" style="width:22px;height:22px;border-radius:50%;background:#ff4d5e;box-shadow:0 0 18px #ff4d5e"></div><span id="chrT">0:00</span></div>`);
CHR.classList.add('glass');
const LOAD=mk(ST,`<div id="load" class="L" style="left:290px;top:1010px;width:500px;height:14px;border-radius:7px;background:rgba(255,255,255,.14);overflow:hidden"><div id="loadF" style="height:14px;width:0;background:linear-gradient(90deg,#7e97ff,#fff);box-shadow:0 0 20px #9fb6ff"></div></div>`);
// ---------------------------------------------------------------- logo end
const LOGO=mk(ST,`<div id="logo" class="L" style="left:0;top:820px;width:1080px;text-align:center;font:800 128px Inter;letter-spacing:-.04em"><span id="lgR" class="w">Rebond</span> <span id="lgM" class="w">Mot<span id="lgI">ı</span>on</span></div>`);
const HANDLE=mk(ST,`<div id="handle" class="pill glass" style="left:0;top:1120px"><span id="hT" style="font:600 50px Inter"></span></div>`);
const MENTION=mk(ST,`<div id="mention" class="L" style="left:0;top:1840px;width:1080px;text-align:center;font:500 24px Inter;color:rgba(255,255,255,.55)">Concept – pub non officielle</div>`);
// ---------------------------------------------------------------- orb (blue glass ball, as in the reference)
const ORB=mk(ST,`<div id="orb" class="L" style="width:120px;height:120px;margin:-60px 0 0 -60px;border-radius:50%;
 background:radial-gradient(circle at 34% 28%,#fff 0 7%,#dfe6ff 13%,#8aa0ff 32%,#3d57f0 58%,#1c2aa8 86%,#141f7a);
 box-shadow:0 0 40px 8px rgba(110,140,255,.65),0 0 140px 40px rgba(60,90,255,.28),inset -10px -14px 26px rgba(0,0,30,.45)"></div>`);
const TRAIL=[...Array(6)].map((_,i)=>mk(ST,`<div id="ot${i}" class="L" style="width:120px;height:120px;margin:-60px 0 0 -60px;border-radius:50%;background:radial-gradient(circle,rgba(140,165,255,.55),rgba(80,110,255,0) 70%)"></div>`));
// ---------------------------------------------------------------- captions: each word does what it says
// [t0,t1,html,mode,y,size,dark]
const CAPS=[
 [K.stop,1.15,'Stop.','stop',600,190],
 [1.06,2.08,'Je vous prouve','in',640,96],
 [2.1,3.55,'en 30 secondes','in',880,96],
 [K.scroll,5.05,'Vous scrollez.','scroll',300,104],
 [K.aussi,5.98,'Vos clients aussi.','echo',300,96],
 [K.photo,7.17,'Une photo posée ?','still',300,96],
 [K.passent,8.38,'Ils passent.','up',300,104],
 [K.achete,8.93,'Et ils achètent…','in',420,92],
 [K.ailleurs,9.88,'ailleurs.','right',600,150],
 [K.regardez,10.42,'Regardez.','grow',380,130],
 [K.vous,12.25,'Vous êtes <u>encore là</u>.','in',330,92],
 [K.oeil,14.34,'L’œil suit','trail',300,110],
 [K.bouge,14.38,'ce qui bouge.','shake',1470,96],
 [K.empecher,15.34,'Il ne peut pas<br>s’en empêcher.','tug',1430,84],
 [K.boisson,16.84,'Une boisson.','in',300,104],
 [K.parfum,18.43,'Un parfum.','in',300,104],
 [K.appli,20.98,'Une appli.','in',300,104],
 [K.imaginez,22.29,'Imaginez le vôtre.','focus',330,92,1],
 [K.ici,23.28,'Ici.','in',1450,110,1],
 [K.tourne,24.3,'Qui tourne.','spin',1450,104,1],
 [K.brille,25.36,'Qui brille.','shine',1450,104,1],
 [K.envie,26.55,'Qui donne envie.','color',1450,100,1],
 [K.client,27.98,'Le client qui partait…','right2',330,84,1],
 [K.reste,30.19,'reste.','land',1500,150,1],
 [K.fin,33.04,'Vous êtes resté','in',500,96],
 [K.preuve,34.3,'Preuve faite.','stamp',1340,120],
 [K.envoyez,36.69,'Envoyez une photo.','send',330,92],
];
const CAPEL=CAPS.map((c,i)=>mk(ST,`<div id="cap${i}" class="L tt" style="left:0;top:${c[4]}px;width:1080px;text-align:center;font-size:${c[5]}px;font-weight:800;${c[6]?'color:'+NAVY+';text-shadow:none':''}"><span id="cw${i}" class="w">${c[2]}</span></div>`));
// letters for "L'œil suit" (trail) and "Rebond"
(()=>{const e=$('cw'+CAPS.findIndex(c=>c[3]==='trail'));e.innerHTML=[...e.textContent].map((ch,i)=>`<span class="w" id="tl${i}">${ch}</span>`).join('');})();
// ---------------------------------------------------------------- image sequences
const CANF=[],PERFF=[],PHF=[],EYEF=[];
function loadSeq(arr,dir,n,ext='webp',pad=4,base=0){const ps=[];for(let i=0;i<n;i++){const im=new Image();im.src=`assets/${dir}/${String(i+base).padStart(pad,'0')}.${ext}`;arr.push(im);ps.push(im.decode().catch(()=>0));}return ps;}
const LOADS=[...loadSeq(CANF,'can',140),...loadSeq(PERFF,'perf',60),...loadSeq(PHF,'phone',Object.keys(window.PQ).length),...loadSeq(EYEF,'stock/eye',120,'jpg',4,1)];
function drawFrame(cv,im,{x=0,y=0,w=cv.width,h=cv.height,clear=true}={}){const g=cv.getContext('2d');if(clear)g.clearRect(0,0,cv.width,cv.height);if(im&&im.complete&&im.naturalWidth)g.drawImage(im,x,y,w,h);}
function drawBlend(cv,arr,f,o={}){const i=Math.max(0,Math.floor(f)),a=f-i,g=cv.getContext('2d');drawFrame(cv,arr[i],o);const n=arr[i+1];if(a>.001&&n&&n.complete){g.globalAlpha=a;g.drawImage(n,o.x||0,o.y||0,o.w||cv.width,o.h||cv.height);g.globalAlpha=1;}}
function vis(el,on){el.style.display=on?'':'none';}
window.ready=false;
// ---------------------------------------------------------------- caption effects
function capFx(i,t){const c=CAPS[i],el=CAPEL[i],w=$('cw'+i),[t0,t1,,mode]=c;
 if(t<t0-.02||t>t1+.02){vis(el,0);return;}vis(el,1);
 const a=seg(t,t0,t0+.28),q=o4(a),z=seg(t,t1-.2,t1);let o={x:0,y:(1-q)*40,s:1,op:q,b:(1-q)*16};
 const out={x:0,y:-30*z,op:1-z,b:14*z};
 switch(mode){
  case 'stop':o={s:1,op:1,x:(t<t0+.22?Math.sin((t-t0)*90)*14*(1-seg(t,t0,t0+.22)):0)};break;
  case 'scroll':o.y=-260*io3(seg(t,t0+.25,t1));o.b=(1-q)*16+10*seg(t,t0+.4,t1);break;
  case 'still':o={op:a>0?1:0};w.style.color='#c9ccd6';break;
  case 'up':o={y:-900*i3(seg(t,t0+.12,t0+.6)),op:1,b:20*seg(t,t0+.1,t0+.5),sy:1+.4*seg(t,t0+.1,t0+.45)};break;
  case 'right':{const m=i3(seg(t,t0+.05,t0+.55));o={x:1100*m,op:q,b:(1-q)*12+18*m,sx:1+.5*m};break;}
  case 'right2':{const m=i3(seg(t,K.partait,K.partait+.55));o.x=640*m;o.op=q*(1-m*.7);o.b+=10*m;break;}
  case 'grow':o={s:lerp(.6,1.25,o5(seg(t,t0,t1))),op:q,b:(1-q)*20};break;
  case 'echo':{o.op=q;break;}
  case 'trail':{o={op:1};[...w.children].forEach((ch,k)=>{const p=o4(seg(t,t0+k*.05,t0+k*.05+.3));const bx=orbPos(t-k*.05)||[540,340];
     set(ch,{x:(1-p)*((bx[0]-540)*.5),y:(1-p)*((bx[1]-340)*.4),op:p,b:(1-p)*10});});break;}
  case 'shake':o.x=(t>t0&&t<t0+.5)?Math.sin(t*95)*10*(1-seg(t,t0,t0+.5)):0;o.r=(t>t0&&t<t0+.5)?Math.sin(t*70)*2:0;break;
  case 'tug':{const g=kf(t,[[t0,0],[t0+.35,-70,o3],[t0+.75,0,(x)=>spr(x,1.8,.35)]]);o.x=g;break;}
  case 'focus':o.b=(1-o3(seg(t,t0,t0+.6)))*22;o.op=o3(seg(t,t0,t0+.45));o.y=0;break;
  case 'spin':{const r=seg(t,t0+.1,t0+.7);o.sx=Math.cos(io3(r)*Math.PI*2);break;}
  case 'shine':{const r=seg(t,t0+.12,t0+.6);w.style.backgroundImage=`linear-gradient(100deg,${NAVY} ${r*140-40}%,#8fa6ff ${r*140-20}%,#fff ${r*140-10}%,#8fa6ff ${r*140}%,${NAVY} ${r*140+20}%)`;w.style.webkitBackgroundClip='text';w.style.color='transparent';break;}
  case 'color':{const r=o3(seg(t,t0+.15,t0+.7));w.style.color=`rgb(${lerp(26,255,r)|0},${lerp(33,95,r)|0},${lerp(65,120,r)|0})`;o.s=1+.08*r;break;}
  case 'land':{const d=seg(t,t0,t0+.18);o={y:lerp(-60,0,o5(d)),op:d>0?1:0,sy:1-.12*Math.sin(Math.PI*seg(t,t0+.12,t0+.32)),sx:1+.08*Math.sin(Math.PI*seg(t,t0+.12,t0+.32))};break;}
  case 'stamp':{const d=seg(t,t0,t0+.14);o={s:lerp(1.9,1,o3(d)),op:d>0?1:0,r:-4};break;}
  case 'send':o.y+=-120*i3(seg(t,t0+.5,t0+1.0));break;
 }
 if(mode!=='stop'&&mode!=='land'&&mode!=='stamp'){o.op=(o.op??1)*out.op;o.y=(o.y||0)+out.y;o.b=(o.b||0)+out.b;}
 else{o.op=(o.op??1)*out.op;}
 set(w,o);
 if(mode==='echo'){const g=.3*q*(1-seg(t,t0+.25,t0+.7)),d=110+60*seg(t,t0,t0+.7);el.style.textShadow=g>.01?`0 ${-d}px 6px rgba(255,255,255,${g}),0 ${d}px 6px rgba(255,255,255,${g})`:'none';}
}
// ---------------------------------------------------------------- orb path (the attention)
let _ld=null;function logoDot(){if(_ld)return _ld;const L=document.getElementById('logo'),d=L.style.display;L.style.display='block';
 const lb=L.getBoundingClientRect(),ib=document.getElementById('lgI').getBoundingClientRect(),k=L.offsetWidth/lb.width;
 L.style.display=d;_ld=[(ib.left+ib.width/2-lb.left)*k,820+(ib.top-lb.top)*k+ib.height*k*.27];return _ld;}
function orbPos(t){
 if(t<K.stop)return [540,lerp(-200,1150,i2(seg(t,-.2,K.stop)))];
 if(t<K.scroll)return [540,1150];
 if(t<K.regardez-.5)return [900,1650];
 if(t<K.regardez)return [540,lerp(-150,960,i3(seg(t,K.regardez-.45,K.regardez)))];
 if(t<K.oeil){const cy=lerp(960,1420,o4(seg(t,K.vous,K.vous+.8)));return [540+300*Math.cos((t-K.regardez)*2.6),cy+90*Math.sin((t-K.regardez)*2.6)];}
 if(t<K.boisson-.1){const u=t-K.oeil;const zz=[[0,540,330],[.45,880,560],[.9,200,760],[1.3,900,980],[1.7,170,1180],[2.2,860,1360],[2.6,-200,1300]];
   let p=zz[0];for(let i=1;i<zz.length;i++){if(u<=zz[i][0]){const a=zz[i-1],b=zz[i],e=io3(seg(u,a[0],b[0]));return [lerp(a[1],b[1],e),lerp(a[2],b[2],e)];}}return [zz[zz.length-1][1],zz[zz.length-1][2]];}
 if(t<K.ici)return [lerp(540,540,0),lerp(-200,460,o3(seg(t,K.ici-1.2,K.ici-.6)))];
 if(t<K.ici+.25)return [540,lerp(460,900,i3(seg(t,K.ici-.05,K.ici+.2)))];
 if(t>=K.produit-.45&&t<K.produit+.1)return [lerp(-120,1200,seg(t,K.produit-.45,K.produit+.1)),990];
 if(t>=K.rebond-.3){const u=t-K.rebond;const hops=[[0,.42,240],[.42,.74,120],[.74,.96,50],[.96,1.1,14]];let y=1180;
   for(const[h0,h1,amp]of hops){if(u>=h0&&u<h1){const p=(u-h0)/(h1-h0);y=1180-amp*4*p*(1-p)*1.0;}}
   if(u<0)y=lerp(-200,1180,i2(seg(t,K.rebond-.3,K.rebond)));
   const D=logoDot();const x=lerp(300,D[0],o3(seg(u,0,1.1)));return [x,u>1.1?lerp(1180,D[1],o4(seg(u,1.1,1.5))):y];}
 return null;}
function orbOn(t){return t<K.scroll+.2||(t>K.regardez-.5&&t<K.boisson-.1)||(t>K.ici-1.2&&t<K.ici+.22)||(t>=K.produit-.45&&t<K.produit+.1)||(t>=K.rebond-.3&&t<K.END);}
// ---------------------------------------------------------------- seek
const M1=[K.parfum-.24,K.parfum],M2=[K.appli-.24,K.appli],M0=[K.imaginez-.3,K.imaginez];
const contract=(a,t)=>({s:lerp(1,.06,i3(seg(t,a[0],a[1]))),b:12*seg(t,a[0],a[1]),br:1+2.5*seg(t,a[0],a[1])});
const expand=(a,t)=>{const q=seg(t,a[1],a[1]+.75);return {s:lerp(.06,1,spr(q,1.9,.5)),b:10*(1-o3(seg(t,a[1],a[1]+.25))),br:1+2*(1-o3(seg(t,a[1],a[1]+.3)))};};
function fmt(s){s=Math.max(0,Math.floor(s));return `0:${String(s).padStart(2,'0')}`;}
window.seek=function(t){__T=t;
 // worlds
 const dark0=t<K.regardez, light=t>=K.imaginez&&t<K.fin, endB=t>=K.rebond-.1;
 vis(BGA,dark0);vis(BGV,!dark0&&!light&&!endB);vis(BGC,light);vis(BGF,endB);
 set(BGA,{s:1.05+.02*Math.sin(t*.6),y:-40*seg(t,0,K.regardez)});set(BGV,{s:1.08-.03*seg(t,K.regardez,K.imaginez)});set(BGC,{s:1.04});set(BGF,{s:1.05-.03*seg(t,K.rebond,K.END)});
 // light world arrives as a circle from the orb
 if(t>=K.imaginez-.05&&t<K.imaginez+.6){const r=o4(seg(t,K.imaginez-.05,K.imaginez+.5))*1300;BGC.style.clipPath=`circle(${r}px at 540px 960px)`;vis(BGC,1);vis(BGV,1);}else BGC.style.clipPath='none';
 if(t>=K.rebond-.1&&t<K.rebond+.5){const r=o4(seg(t,K.rebond-.1,K.rebond+.45))*1300;BGF.style.clipPath=`circle(${r}px at 540px 1180px)`;vis(BGV,1);}else BGF.style.clipPath='none';
 // stage camera: shake on stop / drop, push in on "encore là"
 let cam={s:1,x:0,y:0,r:0};
 const sh=(a,amp,d=.3)=>{if(t>=a&&t<a+d){const k=1-seg(t,a,a+d);cam.x+=Math.sin(t*97)*amp*k;cam.y+=Math.cos(t*83)*amp*k;}};
 sh(K.stop,16);sh(K.regardez,22,.4);sh(K.fin,10,.2);
 set(WD,{...cam});
 // flash
 const fl=Math.max(t>=K.regardez?1-seg(t,K.regardez,K.regardez+.25):0, t>=K.fin&&t<K.fin+.12?.35:0);$('flash').style.opacity=fl.toFixed(3);
 // ---------- feed (scroll, echo, posed photo, passes)
 const feedOn=t>=K.scroll-.15&&t<K.achete;vis(FEED,feedOn);vis(TOPSH,feedOn);
 if(feedOn){const sp=t<K.photo?seg(t,K.scroll-.15,K.scroll+.2):0;
  let off=0;{const a=K.scroll-.15;const vmax=2600;const u1=Math.min(t,K.photo)-a;off=vmax*u1*seg(u1,0,.35)*0+vmax*Math.max(0,u1-.17);}
  // decelerate into the posed photo (card 4 centred at photo time)
  const target=4*PITCH;const d=seg(t,K.photo-.45,K.photo+.05);
  const base=Math.min(off,target);const sc=t<K.photo-.45?off:lerp(off,target,o3(d));
  const scr=t>=K.photo?target:sc;
  const ech=o4(seg(t,K.aussi,K.aussi+.45))*(1-o4(seg(t,K.photo-.4,K.photo)));
  COLS.forEach((col,c)=>{const dx=(c-1)*840*ech;vis(col,c===1||ech>.01);
   set(col,{x:c===1?0:dx*1.0+(c===0?-0:0),y:scr+(c-1)*260*ech*(t<K.photo?1:0),s:1,op:c===1?1:ech});});
  set(FEED,{s:1-.55*ech,b:t<K.photo?6*seg(t,K.scroll,K.scroll+.3)*(1-seg(t,K.photo-.5,K.photo)):0});
  // the posed photo: desaturate, then passes up
  for(let i=0;i<9;i++){const el=$('c1_'+i);const g=i===4?o3(seg(t,K.posee,K.posee+.4)):0;el.style.filter=g>0?`grayscale(${g}) brightness(${1-.25*g})`:'none';}
  const up=i3(seg(t,K.passent+.05,K.passent+.5));if(up>0){set(COLS[1],{y:scr-1500*up,b:20*up});set(FEED,{s:1,b:0});}
 }
 // ---------- cart leaves "ailleurs"; later "partait… reste"
 let cartOn=false;
 if(t>=K.achete&&t<K.regardez-.4){cartOn=true;const p=spr(seg(t,K.achete,K.achete+.6),2,.55),m=i3(seg(t,K.ailleurs+.05,K.ailleurs+.5));
  set(CART,{x:540+1100*m,y:960,s:.6+.4*p,op:clamp(p*2),b:18*m,sx:1+.4*m});}
 if(t>=K.client-.3&&t<K.fin){cartOn=true;const p=spr(seg(t,K.client-.3,K.client+.3),2,.55);
  const go=i2(seg(t,K.partait,K.reste));const back=seg(t,K.reste,K.reste+.6);
  let x=lerp(780,1130,go);if(back>0)x=lerp(1130,640,spr(back,1.8,.6));
  const y=back>0?lerp(1360,1180,o4(back)):1360;
  set(CART,{x,y,s:(.55+.15*p)*(back>0?1-.25*o4(back):1),op:clamp(p*2),b:go>.05&&back===0?8*go:0});}
 vis(CART,cartOn);
 // ---------- can (drop, 'encore là' push, boisson)
 const canA=t>=K.regardez-.05&&t<K.oeil, canB=t>=K.boisson-.3&&t<M1[1];vis(CAN,canA||canB);
 if(canA){drawBlend(CAN,CANF,20*seg(t,K.regardez,K.oeil));const q=spr(seg(t,K.regardez,K.regardez+.8),1.6,.5);
   const push=o4(seg(t,K.vous,K.vous+.9));set(CAN,{s:lerp(.4,.86,q)*(1-.25*push),y:lerp(-60,0,o4(seg(t,K.regardez,K.regardez+.5)))+180*push,b:6*(1-o4(seg(t,K.regardez,K.regardez+.3)))+8*push,op:1-.55*push,f:.8});}
 if(canB){drawBlend(CAN,CANF,20+30*seg(t,K.boisson-.3,M1[1]));const o=t<M1[0]?{s:spr(seg(t,K.boisson-.3,K.boisson+.4),1.9,.5)*.74,y:110,b:8*(1-o3(seg(t,K.boisson-.3,K.boisson)))}:contract(M1,t);set(CAN,{...o,f:.8});}
 // shock ring on the drop
 if(t>=K.regardez&&t<K.regardez+.6){vis(SHOCK,1);const r=o3(seg(t,K.regardez,K.regardez+.6));set(SHOCK,{s:1+150*r,op:1-r});}else vis(SHOCK,0);
 // ---------- perfume, phone
 if(t>=M1[1]&&t<M2[1]){vis(PERF,1);const o=t<M2[0]?expand(M1,t):contract(M2,t);set(PERF,{...o,s:o.s*.84,y:70,f:1});drawFrame(PERF,PERFF[Math.min(59,Math.floor(59*seg(t,M1[1],M2[1])))]);}else vis(PERF,0);
 if(t>=M2[1]&&t<M0[1]){vis(PHONE,1);const o=t<M0[0]?expand(M2,t):contract(M0,t);
   set(PHONE,{...o,s:o.s*.9,y:45+8*Math.sin((t-M2[1])*1.3),f:1});
   const NF=PHF.length,fi=Math.min(NF-1,Math.floor((NF-1)*seg(t,M2[1],M0[1])));drawFrame($('phF'),PHF[fi]);
   $('app').style.transform=homog(AW,AH,PQ[fi].map(p=>[p[0]*1080,p[1]*1920]));
   const a0=M2[1];const tg=o4(seg(t,a0+.25,a0+.4));$('apTk').style.left=(5+38*tg)+'px';$('apTg').style.background=tg>.5?'#2f5bff':'#d9dcea';
   for(let i=0;i<4;i++){const k=spr(seg(t,a0+.35+i*.25,a0+.8+i*.25),2,.55);set($('tr'+i),{y:(1-k)*60,s:.92+.08*k,op:clamp(k*2.5)});}
   const bal=lerp(0,412.6,io4(seg(t,a0+.3,a0+1.6)));$('apBal').textContent=bal.toFixed(2).replace('.',',')+' €';
   const g=Math.min(1,bal/400);$('apGB').style.width=(g*100).toFixed(2)+'%';$('apGP').textContent=Math.round(g*100)+' %';$('apGA').textContent=Math.round(g*400)+' € / 400 €';
   const n=spr(seg(t,a0+1.6,a0+2.1),2.2,.55);set($('apOK'),{y:(1-n)*-150,s:.85+.15*n,op:clamp(n*2)});
 }else vis(PHONE,0);
 // ---------- eye follows the orb
 const eyeOn=t>=K.oeil-.3&&t<K.boisson-.2;vis(EYE,eyeOn);
 if(eyeOn){const p=o4(seg(t,K.oeil-.3,K.oeil+.2)),z=seg(t,K.boisson-.6,K.boisson-.2);
   drawFrame($('eyeC'),EYEF[Math.min(119,Math.floor((t-K.oeil+.3)*30))]);
   const op=orbPos(t)||[540,960];let dx=(op[0]-540)*.10,dy=(op[1]-900)*.06;
   // "il ne peut pas s'en empêcher": the eye pulls away, then snaps back
   const tug=kf(t,[[K.empecher,0],[K.empecher+.35,-160,o3],[K.empecher+.75,0,(x)=>spr(x,1.8,.35)]]);
   set(EYE,{x:dx+tug,y:dy+60,s:(.7+.3*p)*(1-.4*o3(z)),op:p*(1-z),b:12*(1-p)+10*z});}
 // ---------- "votre produit" box + silhouette
 const boxOn=t>=K.imaginez+.2&&t<K.fin;vis(BOX,boxOn);
 if(boxOn){const d=o3(seg(t,K.imaginez+.3,K.imaginez+1.3));$('boxR').style.strokeDashoffset=(1000*(1-d)).toFixed(1);$('boxR').setAttribute('stroke-dasharray',d<1?`${1000*d} 1000`:'22 16');
   $('boxR').style.fillOpacity=d;$('boxL').style.opacity=o3(seg(t,K.imaginez+.9,K.imaginez+1.3))*(1-seg(t,K.tourne,K.tourne+.3));
   const ar=seg(t,K.ici-.1,K.ici+.6);$('arrow').style.opacity=(Math.sin(Math.PI*ar)).toFixed(2);$('arrow').style.transform=`translateY(${-30*Math.sin(ar*Math.PI*3)}px)`;
   const sp=spr(seg(t,K.ici+.15,K.ici+.75),2,.5);const silOp=clamp(sp*2);
   const turn=seg(t,K.tourne+.1,K.tourne+.75);const shine=seg(t,K.brille+.1,K.brille+.6);const col=o3(seg(t,K.envie+.15,K.envie+.8));
   set($('sil'),{s:(.6+.4*sp)*(1+.1*col),sx:Math.cos(io3(turn)*Math.PI*2)*.999+(turn>0&&turn<1?0:0),op:silOp,y:(1-sp)*-80});
   $('silSh').style.left=(-120+400*io3(shine))+'px';$('silCol').style.opacity=col.toFixed(3);
   const shrink=o4(seg(t,K.client-.4,K.client+.2));set(BOX,{s:1-.25*shrink,y:-60*shrink});}
 // check mark when the cart stays
 if(t>=K.reste+.5&&t<K.fin){vis(CHECK,1);const k=spr(seg(t,K.reste+.5,K.reste+1.1),2.2,.5);set(CHECK,{x:720,y:1010,s:k,op:clamp(k*2)});}else vis(CHECK,0);
 // ---------- chrono: the real elapsed time
 const chrOn=t>=K.prouve-.1&&t<K.preuve+1.0;vis(CHR,chrOn);
 if(chrOn){const stopT=K.reste2;const shown=t<stopT?t:stopT;$('chrT').textContent=fmt(shown);
   $('chrDot').style.opacity=(t<stopT?(.55+.45*Math.sin(t*6.28)):1).toFixed(2);$('chrDot').style.background=t<stopT?'#ff4d5e':'#43d17a';
   const p=spr(seg(t,K.prouve-.1,K.prouve+.4),2.2,.55);
   // home: top right. "encore là": comes to centre and grows. End: centre, huge.
   const cw=CHR.offsetWidth||250;let x=1080-60-cw,y=90,s=.6+.4*p;
   const pc=o4(seg(t,K.encore-.3,K.encore+.4))*(1-o4(seg(t,K.oeil-.3,K.oeil+.1)));
   x=lerp(x,540-cw/2,pc);y=lerp(y,900,pc);s*=1+1.6*pc;
   const pe=o4(seg(t,K.fin,K.fin+.5));x=lerp(x,540-cw/2,pe);y=lerp(y,800,pe);s*=1+1.9*pe;
   const st=t>=stopT?1+.12*Math.sin(Math.PI*seg(t,stopT,stopT+.25)):1;
   const out=o3(seg(t,K.preuve+.6,K.preuve+1.0));
   set(CHR,{x,y,s:s*st,op:clamp(p*2)*(1-out),b:12*out});
   CHR.style.boxShadow=t>=K.preuve?`inset 0 0 0 ${4}px #43d17a,0 0 60px rgba(67,209,122,${.6*(1-seg(t,K.preuve,K.preuve+.8))})`:'';}
 // loading bar under "en 30 secondes"
 if(t>=K.trente-.1&&t<3.6){vis(LOAD,1);$('loadF').style.width=(100*o3(seg(t,K.trente,3.3))).toFixed(1)+'%';LOAD.style.opacity=1-seg(t,3.35,3.6);}else vis(LOAD,0);
 // ---------- chat bubble: send a photo, it comes alive
 const chOn=t>=K.envoyez-.1&&t<K.rebond-.05;vis(CHAT,chOn);
 if(chOn){const p=spr(seg(t,K.envoyez-.1,K.envoyez+.5),2,.55);const up=o4(seg(t,K.envoyez+.25,K.envoyez+.7));
   const live=t>=K.produit-.05;const cv=$('chatC');
   if(!live){const g=cv.getContext('2d');const im=new Image();if(!window.__ph){window.__ph=new Image();window.__ph.src='assets/stock/p50417.jpg';}if(__ph.complete)g.drawImage(__ph,0,0,560,560);}
   else{drawBlend(cv,CANF,25+20*seg(t,K.produit,K.rebond),{x:-110,y:-60,w:780,h:1387});}
   const out=o4(seg(t,K.rebond-.4,K.rebond-.05));
   set(CHAT,{y:(1-p)*300-120*up+40,s:(.8+.2*p)*(1-.9*out),op:clamp(p*2),b:8*out});}
 // ---------- logo end
 const lgOn=t>=K.rebond+.4;vis(LOGO,lgOn);vis(HANDLE,t>=K.rebond+1.6);
 if(lgOn){const a=o4(seg(t,K.rebond+.4,K.rebond+.8));
   const bounce=t<K.rebond+1.1?-Math.abs(Math.sin((t-K.rebond)*Math.PI/.32))*40*(1-seg(t,K.rebond,K.rebond+1.1)):0;
   set($('lgR'),{y:(1-a)*60+bounce,op:a,b:(1-a)*14});set($('lgM'),{y:(1-o4(seg(t,K.rebond+.55,K.rebond+.95)))*60,op:o4(seg(t,K.rebond+.55,K.rebond+.95))});
   const fo=seg(t,K.END-.5,K.END-.05);set(LOGO,{op:1-fo});}
 if(t>=K.rebond+1.6){const hp=spr(seg(t,K.rebond+1.6,K.rebond+2.1),2,.55);const s='Écrivez-moi · @rebondmotion';const n=Math.floor(s.length*seg(t,K.rebond+1.9,K.rebond+3.0));
   $('hT').textContent=s.slice(0,Math.max(1,n));const w=HANDLE.offsetWidth||600;set(HANDLE,{x:540-w/2,s:.8+.2*hp,op:clamp(hp*2)*(1-seg(t,K.END-.5,K.END-.05))});}
 // ---------- orb + trail
 const P=orbPos(t),on=orbOn(t)&&P;vis(ORB,on);
 if(on){let s=1,sy=1,sx=1;
   if(t>=K.stop&&t<K.stop+.25){const k=Math.sin(Math.PI*seg(t,K.stop,K.stop+.25));sy=1-.35*k;sx=1+.3*k;}
   if(t>K.stop+.25&&t<K.scroll){const hb=(t-K.stop)%1.0;s=1+.12*Math.exp(-hb*9)+.06*Math.exp(-Math.max(0,hb-.22)*9)*(hb>.22?1:0);}
   if(t>=K.rebond+1.1){s=lerp(1,.3,o4(seg(t,K.rebond+1.1,K.rebond+1.5)));}
   const fo=t>=K.END-.5?1-seg(t,K.END-.5,K.END-.05):1;
   set(ORB,{x:P[0],y:P[1],s,sx,sy,op:fo});
   TRAIL.forEach((tr,i)=>{const Q=orbPos(t-(i+1)*.025);if(!Q){vis(tr,0);return;}vis(tr,1);set(tr,{x:Q[0],y:Q[1],s:1-.1*i,op:.35*(1-i/6)*fo});});
 }else TRAIL.forEach(tr=>vis(tr,0));
 // mention while the can is on screen
 vis(MENTION,canA||canB||(t>=K.produit-.05&&t<K.rebond));
 CAPS.forEach((_,i)=>capFx(i,t));
};
Promise.all([document.fonts.ready,...LOADS]).then(()=>{window.ready=true;});
