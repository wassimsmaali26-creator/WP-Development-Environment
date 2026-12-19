// Rebond Motion v5 — « La pub ratée ». Brief : pub-rebond/v5/BRIEF_v5.md
// K = temps des mots (voix provisoire, Whisper). Recaler quand la vraie voix arrive.
const K={scroll:.15,pub1:1.26,pub2:1.82,pub3:2.28,logo:3.02,promo:3.98,photo:4.86,resultat:5.92,personne:6.8,arrete:7.42,
 avouez:8.2,sauf:10.56,ici:10.92,accroche:11.78,avant:12.46,image:13.7,bouge:14.32,message:15.08,vous:16.36,
 et:17.04,pouce:17.6,arrete2:17.94,rebond:19.44,votre:20.48,pas:21.5,END:25.5};
const BLUE='#3B5BFF',GREY='#72758E';
const ST=$('stage');
const WD=mk(ST,`<div id="wd" class="L" style="width:1080px;height:1920px;transform-origin:540px 960px"></div>`);
const BGD=mk(WD,`<div id="bgd" class="L" style="width:1080px;height:1920px;background:radial-gradient(120% 70% at 50% 45%,#1a1c24,#0b0c10)"></div>`);
const BGN=mk(WD,`<div id="bgn" class="bg" style="background-image:url(${BG.V})"></div>`);
// ---------------------------------------------------------------- the bad ads (fictitious brands)
const BAD=[
 {n:'DUPONT &amp; FILS',s:'Leader depuis 1998',ph:'handshake',bg:'#d9d6cf'},
 {n:'MAISON LEBLANC',s:'Qualité · Service · Prix',ph:'office',bg:'#cfd3d6',promo:1},
 {n:'GARAGE MARTIN',s:'Votre partenaire de confiance',ph:'contract',bg:'#d6d2c8'}];
function badAd(b,id,w=860){const k=w/860;return `<div id="${id}" class="L" style="width:${w}px;height:${1180*k}px;background:${b.bg};border-radius:${18*k}px;overflow:hidden;box-shadow:0 ${20*k}px ${60*k}px rgba(0,0,0,.5);filter:saturate(.35)">
 <div style="position:absolute;left:0;top:0;width:100%;height:${300*k}px;display:flex;flex-direction:column;align-items:center;justify-content:center;background:#24324f">
  <div class="bl" style="font:900 ${84*k}px 'Arial Black',Impact,sans-serif;color:#f4f1e8;letter-spacing:.01em;text-shadow:${3*k}px ${3*k}px 0 #000">${b.n}</div></div>
 <div style="position:absolute;left:0;top:${300*k}px;width:100%;height:${620*k}px;background:url(assets/stock/${b.ph}.jpg) center/cover"></div>
 <div style="position:absolute;left:0;top:${930*k}px;width:100%;text-align:center;font:700 ${50*k}px Arial,sans-serif;color:#333">${b.s}</div>
 <div style="position:absolute;left:0;top:${1010*k}px;width:100%;text-align:center;font:400 ${34*k}px Arial,sans-serif;color:#555">Contactez-nous pour plus d'informations</div>
 ${b.promo?`<div style="position:absolute;right:${30*k}px;top:${250*k}px;width:${230*k}px;height:${230*k}px;background:#FFD400;clip-path:polygon(50% 0,61% 32%,95% 22%,72% 50%,95% 78%,61% 68%,50% 100%,39% 68%,5% 78%,28% 50%,5% 22%,39% 32%);display:flex;align-items:center;justify-content:center;font:900 ${58*k}px Arial,sans-serif;color:#E10600">-20%</div>`:''}
</div>`;}
// P1 feed: grey ads scrolling
const FEED=mk(WD,`<div id="feed" class="L" style="width:1080px;height:1920px"></div>`);
const FPITCH=1260;for(let i=0;i<7;i++){const el=mk(FEED,badAd(BAD[i%3],'fa'+i));el.style.left='110px';el.style.top=(370+i*FPITCH)+'px';}
// P2-4 one ad full screen
const ONE=BAD.map((b,i)=>{const e=mk(WD,badAd(b,'one'+i,920));e.style.left='80px';e.style.top='330px';return e;});
// P5-7 grids 3x3
const GRID=['logo','promo','photo'].map((kind,g)=>{const G=mk(WD,`<div id="grid${g}" class="L" style="width:1080px;height:1920px;transform-origin:540px 960px"></div>`);
 for(let r=0;r<3;r++)for(let c=0;c<3;c++){const x=40+c*340,y=420+r*360;let inner;
  if(kind==='logo')inner=`<div style="width:100%;height:100%;background:#24324f;display:flex;align-items:center;justify-content:center;font:900 40px 'Arial Black',Impact;color:#f4f1e8;text-align:center;line-height:1.05;text-shadow:2px 2px 0 #000">DUPONT<br>&amp; FILS</div>`;
  else if(kind==='promo')inner=`<div style="width:100%;height:100%;background:#d6d3cc;display:flex;align-items:center;justify-content:center"><div style="width:230px;height:230px;background:#FFD400;clip-path:polygon(50% 0,61% 32%,95% 22%,72% 50%,95% 78%,61% 68%,50% 100%,39% 68%,5% 78%,28% 50%,5% 22%,39% 32%);display:flex;align-items:center;justify-content:center;font:900 58px Arial;color:#E10600">-20%</div></div>`;
  else inner=`<div style="width:100%;height:100%;background:url(assets/stock/handshake.jpg) center/cover"></div>`;
  mk(G,`<div class="L" style="left:${x}px;top:${y}px;width:320px;height:340px;border-radius:14px;overflow:hidden;filter:saturate(.3);box-shadow:0 10px 30px rgba(0,0,0,.5)">${inner}</div>`);}
 return G;});
// ---------------------------------------------------------------- stock video plates (Mixkit)
const VSEQ={street:[],scroller:[],rain:[]};
function loadSeq(arr,dir,n,ext='webp',pad=4,base=0){const ps=[];for(let i=0;i<n;i++){const im=new Image();im.src=`assets/${dir}/${String(i+base).padStart(pad,'0')}.${ext}`;arr.push(im);ps.push(im.decode().catch(()=>0));}return ps;}
const PERFF=[];
const LOADS=[...loadSeq(VSEQ.street,'street',48,'jpg',4,1),...loadSeq(VSEQ.scroller,'scroller',79,'jpg',4,1),...loadSeq(VSEQ.rain,'rain',78,'jpg',4,1),...loadSeq(PERFF,'perf',60)];
const PLATE=mk(WD,`<canvas id="plate" class="L" width="1080" height="1920" style="width:1080px;height:1920px;transform-origin:540px 960px"></canvas>`);
function drawFrame(cv,im,{x=0,y=0,w=cv.width,h=cv.height,clear=true}={}){const g=cv.getContext('2d');if(clear)g.clearRect(0,0,cv.width,cv.height);if(im&&im.complete&&im.naturalWidth)g.drawImage(im,x,y,w,h);}
const SHADE=mk(WD,`<div id="shade" class="L" style="width:1080px;height:1920px;background:radial-gradient(90% 60% at 50% 50%,rgba(0,0,0,0),rgba(0,0,0,.7))"></div>`);
// ---------------------------------------------------------------- frozen grey ad + shatter
const FROZEN=mk(WD,`<div id="frozen" class="L" style="width:1080px;height:1920px"></div>`);
const SH=[];{const r=mulberry(11),pts=[];const nx=6,ny=9;
 for(let j=0;j<=ny;j++)for(let i=0;i<=nx;i++){const ed=i===0||j===0||i===nx||j===ny;pts.push([i*1080/nx+(ed?0:(r()-.5)*120),j*1920/ny+(ed?0:(r()-.5)*150)]);}
 const P=(i,j)=>pts[j*(nx+1)+i];const cx=540,cy=1000;
 for(let j=0;j<ny;j++)for(let i=0;i<nx;i++)for(const tri of [[P(i,j),P(i+1,j),P(i+1,j+1)],[P(i,j),P(i+1,j+1),P(i,j+1)]]){
  const mx=(tri[0][0]+tri[1][0]+tri[2][0])/3,my=(tri[0][1]+tri[1][1]+tri[2][1])/3;
  const el=mk(FROZEN,`<div id="sh${SH.length}" class="L" style="width:1080px;height:1920px;clip-path:polygon(${tri.map(p=>p[0].toFixed(0)+'px '+p[1].toFixed(0)+'px').join(',')});transform-origin:${mx.toFixed(0)}px ${my.toFixed(0)}px">
   <div class="L" style="width:1080px;height:1920px;background:#15161b"></div></div>`);
  const a=badAd(BAD[0],'shad'+SH.length,920);el.insertAdjacentHTML('beforeend',a);const ad=el.lastChild;ad.style.left='80px';ad.style.top='330px';
  const d=Math.hypot(mx-cx,my-cy)+1;SH.push({el,dx:(mx-cx)/d,dy:(my-cy)/d,d,rot:(r()-.5)*160,sp:.6+r()*.8});}}
const CRACK=mk(WD,`<svg id="crack" class="L" width="1080" height="1920" viewBox="0 0 1080 1920" style="mix-blend-mode:screen">${(()=>{const r=mulberry(5);let s='';for(let k=0;k<11;k++){let x=540,y=1000,a=k/11*6.28+(r()-.5)*.4,p=`M${x} ${y}`;for(let n=0;n<6;n++){x+=Math.cos(a)*(90+r()*110);y+=Math.sin(a)*(90+r()*110);a+=(r()-.5)*.7;p+=` L${x.toFixed(0)} ${y.toFixed(0)}`;}s+=`<path d="${p}" stroke="#fff" stroke-width="${2+r()*2}" fill="none" opacity=".85"/>`;}return s;})()}</svg>`);
// ---------------------------------------------------------------- the good world: perfume, light wave
const WAVE=mk(WD,`<svg id="wave" class="L" width="1080" height="1920" viewBox="0 0 1080 1920"><defs><filter id="gl" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="9"/></filter><linearGradient id="wg" x1="0" x2="1"><stop offset="0" stop-color="#3B5BFF" stop-opacity="0"/><stop offset=".5" stop-color="#9fb2ff"/><stop offset="1" stop-color="#3B5BFF" stop-opacity="0"/></linearGradient></defs>
 <path id="wv1" stroke="url(#wg)" stroke-width="14" fill="none" filter="url(#gl)"/><path id="wv2" stroke="url(#wg)" stroke-width="3" fill="none"/></svg>`);
const PERF=mk(WD,`<canvas id="perf" class="L" width="1080" height="1920" style="width:1080px;height:1920px;transform-origin:540px 980px"></canvas>`);
const HALO=mk(WD,`<div id="halo" class="L" style="left:540px;top:980px;width:900px;height:900px;margin:-450px;border-radius:50%;background:radial-gradient(circle,rgba(90,120,255,.45),rgba(59,91,255,0) 65%)"></div>`);
// P12 small bad ad + ejected logo + hook
const SMALL=mk(WD,badAd(BAD[0],'small',560));
const HOOK=mk(WD,`<div id="hook" class="L tt" style="left:0;top:360px;width:1080px;text-align:center;font:800 90px Inter;letter-spacing:-.035em">Vous avez <span style="color:${BLUE}">2 secondes.</span></div>`);
const PHOTO=mk(WD,`<div id="photo" class="L" style="left:220px;top:560px;width:640px;height:820px;border-radius:30px;background:url(assets/stock/handshake.jpg) center/cover;box-shadow:0 30px 80px rgba(0,0,0,.5);transform-origin:540px 970px"></div>`);
// P14 message
const MSG=mk(WD,`<div id="msg" class="L" style="left:0;top:700px;width:1080px;text-align:center">
 <div id="nous" style="display:inline-block;position:relative;font:600 64px Inter;color:#b9bccb;letter-spacing:-.02em">Nous sommes leader depuis 1998<div id="strike" style="position:absolute;left:-10px;right:-10px;top:52%;height:8px;border-radius:4px;background:${BLUE};box-shadow:0 0 18px ${BLUE};transform-origin:0 50%"></div></div>
 <div id="vous" style="font:800 260px Inter;letter-spacing:-.05em;color:${BLUE};text-shadow:0 0 60px rgba(59,91,255,.5);margin-top:40px;transform-origin:50% 60%">Vous</div></div>`);
// P15 feed with the good ad, the thumb stops
const FEED2=mk(WD,`<div id="feed2" class="L" style="width:1080px;height:1920px"></div>`);
const FLICKV=20000,GOODIDX=4;for(let i=0;i<7;i++){if(i===GOODIDX){mk(FEED2,`<div id="good" class="L" style="left:110px;top:${370+i*FPITCH}px;width:860px;height:1180px;border-radius:18px;overflow:hidden;background:radial-gradient(90% 70% at 50% 45%,#1d2a7a,#070a24);box-shadow:0 0 0 3px rgba(120,150,255,.6),0 30px 90px rgba(59,91,255,.45)">
  <canvas id="gperf" width="860" height="1180" style="position:absolute;left:0;top:0"></canvas>
  <div style="position:absolute;left:0;top:70px;width:100%;text-align:center;font:800 70px Inter;letter-spacing:-.03em;color:#fff">NOCTURNE</div>
  <div style="position:absolute;left:0;top:1060px;width:100%;text-align:center;font:600 34px Inter;color:#aab6ff">La nuit vous va bien.</div></div>`);}
 else{const el=mk(FEED2,badAd(BAD[i%3],'fb'+i));el.style.left='110px';el.style.top=(370+i*FPITCH)+'px';}}
const TOUCH=mk(WD,`<div id="touch" class="L" style="left:640px;top:1480px;width:150px;height:150px;margin:-75px;border-radius:50%;background:rgba(255,255,255,.28);box-shadow:inset 0 0 0 3px rgba(255,255,255,.6)"></div>`);
const TOPSH=mk(WD,`<div id="topsh" class="L" style="width:1080px;height:520px;background:linear-gradient(180deg,rgba(8,9,12,.92),rgba(8,9,12,.75) 60%,rgba(8,9,12,0))"></div>`);
const DIM=mk(WD,`<div id="dim" class="L" style="width:1080px;height:1920px;background:#000"></div>`);
// ---------------------------------------------------------------- end: orb, logo, tagline, handle
const ORB=mk(ST,`<div id="orb" class="orb" style="width:120px;height:120px;margin:-60px 0 0 -60px"></div>`);
const LOGO=mk(ST,`<div id="logo" class="L tt" style="left:0;top:820px;width:1080px;text-align:center;font:800 128px Inter;letter-spacing:-.04em"><span id="lgR" class="w">Rebond</span> <span id="lgM" class="w">Mot<span id="lgI">ı</span>on</span></div>`);
const TAG=mk(ST,`<div id="tag" class="L" style="left:0;top:1030px;width:1080px;text-align:center;font:600 52px Inter;letter-spacing:-.02em">
 <span id="tg1" class="w">Votre pub.</span> <span id="tg2" class="w" style="color:${GREY}">Pas celle de tout le monde.</span></div>`);
const HANDLE=mk(ST,`<div id="handle" class="pill glass" style="top:1220px;font-size:44px;height:96px"><span class="dot" style="color:${BLUE}"></span><span id="hT"></span></div>`);
// ---------------------------------------------------------------- captions
// [t0,t1,text,style,y]  style: caps = ref-2 small bold uppercase (hard cut) · soft = ref-1 blur-in sentence · big = title
const CAPS=[
 [K.scroll,K.pub1-.05,'VOUS SCROLLEZ.','caps',1650],
 [K.pub1,K.pub2-.02,'PUB.','caps',1640],[K.pub2,K.pub3-.02,'PUB.','caps',1640],[K.pub3,K.logo-.05,'PUB.','caps',1640],
 [K.logo,K.promo-.03,'MÊME LOGO.','caps',1640],[K.promo,K.photo-.03,'MÊME PROMO.','caps',1640],[K.photo,K.resultat-.05,'MÊME PHOTO.','caps',1640],
 [K.resultat,K.personne-.05,'RÉSULTAT ?','caps',1150],[K.personne,K.avouez-.05,'PERSONNE NE S’ARRÊTE.','caps',1150],
 [K.avouez,K.sauf-.35,`Avouez,<br><span style="color:#b4b7c8">vous faites pareil.</span>`,'soft',860],
 [K.sauf,K.ici+.05,'Sauf ici.','soft',1660],
 [K.accroche,K.image-.1,`Une accroche, <span style="color:${GREY}">avant le logo.</span>`,'soft',1560],
 [K.image,K.message-.1,`Une image <span style="color:${BLUE}">qui bouge.</span>`,'soft',1560],
 [K.message,K.et-.1,`Un message <span style="color:${GREY}">qui parle de vous.</span>`,'soft',1480],
 [K.et,K.arrete2+.7,`Et là… <span style="color:${BLUE}">le pouce s’arrête.</span>`,'soft',230]];
const CAPEL=CAPS.map((c,i)=>mk(ST,`<div id="cap${i}" class="L" style="left:0;top:${c[4]}px;width:1080px;text-align:center"><span id="cw${i}" class="w tt" style="white-space:normal;${c[3]==='caps'?"font:800 50px Inter;letter-spacing:.02em;text-shadow:0 2px 14px rgba(0,0,0,.7)":"font:700 72px Inter;letter-spacing:-.03em"}">${c[2]}</span></div>`));
function capFx(i,t){const [t0,t1,,mode]=CAPS[i],el=CAPEL[i],w=$('cw'+i);
 if(t<t0-.02||t>t1){vis(el,0);return;}vis(el,1);
 if(mode==='caps'){const p=seg(t,t0,t0+.1);set(w,{s:lerp(1.12,1,o3(p)),op:1});return;}
 const q=ap(t-t0,.38),z=seg(t,t1-.18,t1);set(w,{y:(1-q)*36-24*z,op:q*(1-z),b:(1-q)*14+12*z,s:lerp(.96,1,q)});}
// ---------------------------------------------------------------- helpers
// apple springs: disp(dt,x0,v0,r,z) = remaining displacement; ap = 0->1 progress from rest
function disp(dt,x0,v0,r,z){if(dt<=0)return x0;const w=2*Math.PI/r;
 if(z>=1)return Math.exp(-w*dt)*(x0+(v0+w*x0)*dt);const wd=w*Math.sqrt(1-z*z);
 return Math.exp(-z*w*dt)*(x0*Math.cos(wd*dt)+(v0+z*w*x0)/wd*Math.sin(wd*dt));}
function ap(dt,r=.4,z=1){return dt<=0?0:1-disp(dt,1,0,r,z);}
function vis(el,on){el.style.display=on?'':'none';}
function feedY(t,t0,t1,stopIdx){// fast scroll that brakes on card stopIdx
 const p=seg(t,t0,t1),end=-(stopIdx*FPITCH)+0;return lerp(1600,end,o4(p));}
let _ld=null;function logoDot(){if(_ld)return _ld;const L=LOGO,d=L.style.display;L.style.display='block';
 const lb=L.getBoundingClientRect(),ib=$('lgI').getBoundingClientRect(),k=L.offsetWidth/lb.width;
 L.style.display=d;_ld=[(ib.left+ib.width/2-lb.left)*k,820+(ib.top-lb.top)*k+ib.height*k*.27];return _ld;}
function orbPos(t){
 if(t>=K.ici-.5&&t<K.ici+.15)return [540,lerp(-150,1000,i2(seg(t,K.ici-.5,K.ici)))];
 if(t>=K.arrete2+.55&&t<K.rebond){return [540,960];}
 if(t>=K.rebond){const u=t-K.rebond;const hops=[[0,.42,240],[.42,.73,131],[.73,.96,72],[.96,1.1,24]];let y=1180;
   for(const[h0,h1,amp]of hops){if(u>=h0&&u<h1){const p=(u-h0)/(h1-h0);y=1180-amp*4*p*(1-p);}}
   const D=logoDot();const x=lerp(540,D[0],seg(u,0,1.1));return [x,u>1.1?lerp(1180,D[1],ap(u-1.1,.36)):(u<0?960:lerp(960,y,o3(seg(u,0,.15))))];}
 return null;}
// ---------------------------------------------------------------- seek
window.seek=function(t){__T=t;
 const good=t>=K.ici, end=t>=K.arrete2+.55;
 vis(BGD,!good||(t>=K.et&&!end));vis(BGN,good&&!(t>=K.et)&&!end);set(BGN,{s:1.04+.02*seg(t,K.ici,K.et),f:1});
 // P1 feed
 vis(FEED,t<K.pub1);if(t<K.pub1)set(FEED,{y:feedY(t,0,K.pub1,0),b:Math.max(0,14*(1-o3(seg(t,0,K.pub1))))});
 // P2-4
 ONE.forEach((e,i)=>{const a=[K.pub1,K.pub2,K.pub3][i],b=[K.pub2,K.pub3,K.logo][i];vis(e,t>=a&&t<b);if(t>=a&&t<b)set(e,{s:1+.012*(t-a)});});
 // P5-7 grids: snap zoom in, then still
 GRID.forEach((g,i)=>{const a=[K.logo,K.promo,K.photo][i],b=[K.promo,K.photo,K.resultat][i];const on=t>=a&&t<b;vis(g,on);
  if(on){const p=o4(seg(t,a,a+.22));set(g,{s:lerp(1.9,1,p)+.02*(t-a),b:(1-p)*10});}});
 // stock plates
 let plate=null,pf=0;
 if(t>=K.resultat&&t<K.personne){plate='street';pf=(t-K.resultat)*30;}
 else if(t>=K.personne&&t<K.avouez){plate='scroller';pf=(t-K.personne)*30;}
 else if(t>=K.avouez&&t<K.sauf-.45){plate='rain';pf=(t-K.avouez)*30;}
 vis(PLATE,!!plate);vis(SHADE,!!plate);
 if(plate){const A=VSEQ[plate];drawFrame(PLATE,A[Math.min(A.length-1,Math.floor(pf))]);
  const desat=plate==='scroller'?seg(t,K.arrete-.1,K.arrete+.4):0;const dark=plate==='scroller'?.3*seg(t,K.arrete,K.arrete+.5):plate==='rain'?.25:0;
  PLATE.style.filter=`saturate(${(1-desat).toFixed(2)}) brightness(${((plate==='street'?1.45:1)*(1-dark)).toFixed(2)})`;set(PLATE,{s:1.03+.03*seg(t,K.resultat,K.avouez)});}
 // frozen ad + shatter
 const fOn=t>=K.sauf-.45&&t<K.ici+.9;vis(FROZEN,fOn);vis(CRACK,t>=K.ici-.02&&t<K.ici+.12);
 if(fOn){const fi=o3(seg(t,K.sauf-.45,K.sauf-.2));const u=Math.max(0,t-K.ici);
  SH.forEach((s,k)=>{const dl=u*s.sp*1.6;set(s.el,{x:s.dx*dl*900*(1+s.d/900)+0,y:s.dy*dl*900+900*u*u,r:s.rot*u*1.5,s:1+.25*u,op:fi*(1-seg(u,.35,.8))});});
  set(FROZEN,{x:t<K.ici&&t>K.sauf?Math.sin(t*120)*3*seg(t,K.sauf,K.ici):0});}
 $('flash').style.opacity=t>=K.ici&&t<K.ici+.1?.3*(1-seg(t,K.ici,K.ici+.1)):0;
 // light wave (good world)
 const wvOn=good&&t<K.et;vis(WAVE,wvOn);
 if(wvOn){let d='';for(let x=-20;x<=1100;x+=20){const y=1700+38*Math.sin(x/170+t*1.6)+22*Math.sin(x/90-t*2.3);d+=(x<0?'M':'L')+x+' '+y.toFixed(1)+' ';}$('wv1').setAttribute('d',d);$('wv2').setAttribute('d',d);set(WAVE,{op:o3(seg(t,K.ici,K.ici+.5))});}
 // perfume: after the shatter, then again in P13 (photo -> perfume)
 const pOn=(t>=K.ici&&t<K.accroche-.05)||(t>=K.bouge-.25&&t<K.message);vis(PERF,pOn);vis(HALO,pOn);
 if(pOn){const a=t<K.accroche?K.ici:K.bouge-.25;const first=t<K.accroche,q=first?ap(t-a,.5,.78):ap(t-a,.42,1);
  drawFrame(PERF,PERFF[Math.floor((t-a)*12)%60]);set(PERF,{s:.78*(first?.85+.15*q:lerp(1.15,1,q)),op:clamp(q*1.4),y:40+(first?(1-q)*-120:0),b:(1-clamp(q))*14,f:.6});set(HALO,{s:.8+.2*q+.04*Math.sin(t*3),op:clamp(q)*.9});}
 // P12 accroche
 const p12=t>=K.accroche&&t<K.image;vis(SMALL,p12);vis(HOOK,p12&&t>=K.avant-.05);
 if(p12){set(SMALL,{x:260,y:560+(1-ap(t-K.accroche,.42))*120,op:o3(seg(t,K.accroche,K.accroche+.2))});
  const lg=SMALL.querySelector('.bl'),e=i3(seg(t,K.avant,K.avant+.28));set(lg.parentNode,{y:-900*e,r:-8*e,b:18*e,op:1-seg(t,K.avant+.15,K.avant+.3)});
  const h=ap(t-K.avant,.36);set(HOOK,{op:h,b:(1-h)*14,s:lerp(.96,1,h),y:(1-h)*-30});}
 // P13 photo comes alive
 const p13=t>=K.image&&t<K.bouge+.1;vis(PHOTO,p13);
 if(p13){const q=ap(t-K.image,.42),m=i2(seg(t,K.bouge-.25,K.bouge+.1));set(PHOTO,{op:q*(1-m),s:lerp(.94,1,q)*(1+.15*m),b:14*m,y:(1-q)*60});PHOTO.style.filter+=' saturate(.3)';}
 // P14 message
 const p14=t>=K.message&&t<K.et;vis(MSG,p14);
 if(p14){const q=ap(t-K.message,.4);set($('nous'),{op:q*(1-.55*seg(t,K.vous-.1,K.vous+.2)),y:(1-q)*30,b:(1-q)*12});
  set($('strike'),{sx:o3(seg(t,K.message+.75,K.message+1.05)),op:seg(t,K.message+.74,K.message+.76)});
  const v=seg(t,K.vous,K.vous+.45);const vq=ap(t-K.vous,.42,.72);set($('vous'),{s:lerp(.6,1,vq),op:t<K.vous?0:clamp((t-K.vous)/.08),b:(1-clamp(vq))*10});}
 // P15 feed with the good ad, brakes on it
 const p15=t>=K.et&&t<K.arrete2+.55;vis(FEED2,p15);vis(TOPSH,p15);vis(TOUCH,p15&&t<K.arrete2+.4);
 if(p15){const p=seg(t,K.et,K.arrete2),yy=-GOODIDX*FPITCH+disp(t-K.et,2200+GOODIDX*FPITCH,-FLICKV,.62,.84);const sh=0;
  set(FEED2,{y:yy+sh,b:Math.max(0,16*(1-o4(p))-.5)});drawFrame($('gperf'),PERFF[Math.floor(t*12)%60],{x:-110,y:-160,w:1080,h:1500});
  const tp=seg(t,K.et,K.et+.2);set(TOUCH,{y:-140*o2(seg(t,K.et,K.arrete2))+0,op:.9*tp*(1-seg(t,K.arrete2+.2,K.arrete2+.4)),s:t>K.arrete2?1-.15*seg(t,K.arrete2,K.arrete2+.1):1});}
 // black silence
 vis(DIM,t>=K.arrete2+.45);set(DIM,{op:o3(seg(t,K.arrete2+.45,K.arrete2+.6))});
 // captions
 CAPS.forEach((c,i)=>capFx(i,t));
 // orb
 const P=orbPos(t);vis(ORB,!!P&&t<K.END);
 if(P){let s=1,sx=1,sy=1;if(t>=K.arrete2+.55&&t<K.rebond)s=.7+.3*o3(seg(t,K.arrete2+.55,K.arrete2+.9))+.08*Math.sin(Math.PI*seg(t,K.arrete2+1,K.rebond-.1));
  if(t>=K.rebond&&t<K.rebond+1.1){const u=t-K.rebond;for(const c of [0,.42,.73,.96]){const d=Math.abs(u-c);if(c>0&&d<.06){const k=1-d/.06;sx=1+.22*k;sy=1-.2*k;}}}
  if(t>=K.rebond+1.1)s=lerp(1,.3,ap(t-K.rebond-1.1,.36));
  if(t>=K.ici-.5&&t<K.ici+.15)s=1-.6*seg(t,K.ici,K.ici+.15);
  set(ORB,{x:P[0],y:P[1],s,sx,sy,op:t>=K.END-.5?1-seg(t,K.END-.5,K.END-.05):1});}
 // logo + tagline + handle
 const lgOn=t>=K.rebond+.4;vis(LOGO,lgOn);
 if(lgOn){const a=ap(t-K.rebond-.4,.42);set($('lgR'),{y:(1-a)*60,op:a,b:(1-a)*14});const m=ap(t-K.rebond-.55,.42);set($('lgM'),{y:(1-m)*60,op:m,b:(1-m)*14});set(LOGO,{op:1-seg(t,K.END-.5,K.END-.05)});}
 vis(TAG,t>=K.votre);if(t>=K.votre){const a=ap(t-K.votre,.4),b=ap(t-K.pas,.4);set($('tg1'),{op:a,y:(1-a)*30,b:(1-a)*12});set($('tg2'),{op:b,y:(1-b)*30,b:(1-b)*12});set(TAG,{op:1-seg(t,K.END-.5,K.END-.05)});}
 const hs=K.pas+1.0;vis(HANDLE,t>=hs);
 if(t>=hs){const hp=ap(t-hs,.4);const s='Écrivez-moi · @rebondmotion';const n=Math.floor(s.length*seg(t,hs+.3,hs+1.4));
  $('hT').textContent=s.slice(0,Math.max(1,n));const w=HANDLE.offsetWidth||600;set(HANDLE,{x:540-w/2,s:.8+.2*hp,op:clamp(hp*2)*(1-seg(t,K.END-.5,K.END-.05))});}
 // global micro push: nothing stays still
 set(WD,{s:1+.006*Math.sin(t*.9)});
};
Promise.all([document.fonts.ready,...LOADS]).then(()=>{window.ready=true;});
