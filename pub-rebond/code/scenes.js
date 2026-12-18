// Rebond Motion — pub v1 (42 s, 1080x1920). Pure function of t: seek(t) sets every element.
// Grid: 120 BPM, beat 0.5 s. Drop 8.0. Music stops 34.0.
const DUR=42;
const ST=$('stage');
const BLUE='#2236e0',NAVY='#1A2141';
// ---------------------------------------------------------------- backgrounds
const bgA=mk(ST,`<div class="bg" style="background-image:url(${BG.A})"></div>`);
const bgV=mk(ST,`<div class="bg" style="background-image:url(${BG.V})"></div>`);
const bgC=mk(ST,`<div class="bg" style="background-image:url(${BG.C})"></div>`);
const bgF=mk(ST,`<div class="bg" style="background-image:url(${BG.F})"></div>`);
// world = camera
const WD=mk(ST,`<div id="world" class="L" style="width:1080px;height:1920px;transform-origin:540px 960px"></div>`);
// ---------------------------------------------------------------- logo
const logoPath='M14 120 C40 120 52 30 100 30 C148 30 160 120 186 120';
function markSVG(id,sz){return `<svg id="${id}" class="L" width="${sz}" height="${sz*.7}" viewBox="0 0 200 140" style="overflow:visible"><path id="${id}p" d="${logoPath}" fill="none" stroke="#fff" stroke-width="16" stroke-linecap="round" pathLength="1" stroke-dasharray="0 1"/><circle id="${id}d" cx="186" cy="120" r="20" fill="#D4FF00" opacity="0"/></svg>`;}
function bez(p0,p1,p2,p3,u){const a=(1-u)**3,b=3*(1-u)**2*u,c=3*(1-u)*u*u,d=u**3;return [a*p0[0]+b*p1[0]+c*p2[0]+d*p3[0],a*p0[1]+b*p1[1]+c*p2[1]+d*p3[1]];}
function arcPt(u){return u<.5?bez([14,120],[40,120],[52,30],[100,30],u*2):bez([100,30],[148,30],[160,120],[186,120],u*2-1);}
// ---------------------------------------------------------------- feed (S2-S3)
const FEED=mk(WD,`<div id="feed" class="L"></div>`);
const PROD=[['bottle',28],['jar',200],['can',0],['tube',330],['box',40],['bottle',260],['GRAY',0],['CAN',0],['jar',120],['bottle',180],['tube',20],['box',300],['can',220],['jar',60]];
function prodShape(kind,hue){const g=`linear-gradient(90deg,hsl(${hue},10%,60%),hsl(${hue},12%,84%) 45%,hsl(${hue},10%,56%))`;
  if(kind==='bottle')return `<div style="position:absolute;left:325px;top:120px;width:150px;height:330px;border-radius:40px 40px 26px 26px;background:${g}"></div><div style="position:absolute;left:365px;top:70px;width:70px;height:70px;border-radius:12px;background:hsl(${hue},8%,40%)"></div>`;
  if(kind==='jar')return `<div style="position:absolute;left:275px;top:200px;width:250px;height:230px;border-radius:40px;background:${g}"></div><div style="position:absolute;left:285px;top:165px;width:230px;height:55px;border-radius:14px;background:hsl(${hue},8%,45%)"></div>`;
  if(kind==='can')return `<div style="position:absolute;left:330px;top:110px;width:140px;height:340px;border-radius:22px;background:${g}"></div>`;
  if(kind==='tube')return `<div style="position:absolute;left:345px;top:100px;width:110px;height:360px;border-radius:30px 30px 8px 8px;background:${g};transform:rotate(-10deg)"></div>`;
  return `<div style="position:absolute;left:290px;top:150px;width:220px;height:290px;border-radius:14px;background:${g}"></div>`;}
const CARDW=800,CARDH=560,GAP=40,PITCH=CARDH+GAP;
PROD.forEach(([k,h],i)=>{if(i<3)return;let inner=prodShape(k,h);
  if(k==='GRAY'||k==='CAN')inner=`<canvas id="fcan${i}" width="400" height="711" style="position:absolute;left:250px;top:-60px;width:300px;height:533px;filter:grayscale(1) contrast(.75) brightness(1.15)"></canvas>`;
  mk(FEED,`<div id="fc${i}" class="card" style="left:${140}px;top:${380-i*PITCH}px;width:${CARDW}px;height:${CARDH}px">${inner}<div class="fname">IMG_${2041+i*7}.jpg</div></div>`);});
// ---------------------------------------------------------------- can canvas (S5-S6) + morph objects
const CAN=mk(WD,`<canvas id="can" class="L" width="1080" height="1920" style="width:1080px;height:1920px;transform-origin:540px 980px"></canvas>`);
const SHOCK=mk(WD,`<div id="shock" class="L" style="left:540px;top:960px;width:10px;height:10px;margin:-5px;border-radius:50%;box-shadow:0 0 0 6px rgba(200,215,255,.9),0 0 40px 10px rgba(140,170,255,.6)"></div>`);
const SPARKS=[...Array(22)].map((_,i)=>mk(WD,`<div id="sp${i}" class="L" style="width:${12+(i%4)*6}px;height:${12+(i%4)*6}px;border-radius:50%;background:#e8edff;box-shadow:0 0 16px #9fb6ff"></div>`));
const PERF=mk(WD,`<canvas id="perf" class="L" width="1080" height="1920" style="width:1080px;height:1920px;transform-origin:540px 980px"></canvas>`);
const AW=590,AH=1278;
const PHONE=mk(WD,`<div id="phone" class="L" style="width:1080px;height:1920px;transform-origin:540px 960px">
 <div id="app" style="position:absolute;left:0;top:0;border-radius:82px;width:${AW}px;height:${AH}px;transform-origin:0 0;overflow:hidden;background:linear-gradient(180deg,#f7f8ff,#e8ecff);color:#0b1030;font-family:Inter">
  <div style="position:absolute;left:52px;top:30px;font:700 27px Inter">9:41</div>
  <div style="position:absolute;right:46px;top:34px;display:flex;gap:8px;align-items:center"><div style="width:30px;height:18px;border-radius:5px;border:2.5px solid #0b1030;position:relative"><div style="position:absolute;left:2px;top:2px;width:20px;height:9px;border-radius:2px;background:#0b1030"></div></div></div>
  <div style="position:absolute;left:50%;top:22px;width:170px;height:50px;margin-left:-85px;border-radius:25px;background:#000"></div>
  <div style="position:absolute;left:36px;top:112px;display:flex;align-items:center;gap:16px">
   <div style="width:56px;height:56px;border-radius:17px;background:linear-gradient(150deg,#4d70ff,#2236e0);position:relative;box-shadow:0 8px 20px rgba(34,54,224,.35)"><div style="position:absolute;left:14px;top:15px;width:28px;height:8px;border-radius:4px;background:#fff"></div></div>
   <div style="font:800 34px Inter;letter-spacing:-.5px">Tirelire</div></div>
  <div style="position:absolute;right:36px;top:116px;width:50px;height:50px;border-radius:50%;background:linear-gradient(150deg,#ffd9b8,#ff9f7a)"></div>
  <div style="position:absolute;left:40px;top:212px;font:600 24px Inter;color:#7a80a0">Mis de côté</div>
  <div id="apBal" style="position:absolute;left:36px;top:240px;font:900 96px Inter;letter-spacing:-4px;white-space:pre">0,00 €</div>
  <div id="apGoal" style="position:absolute;left:30px;right:30px;top:372px;height:178px;border-radius:32px;background:linear-gradient(140deg,#3657ff,#1c2fd0);color:#fff;box-shadow:0 18px 40px rgba(34,54,224,.35);overflow:hidden">
   <div style="position:absolute;left:28px;top:24px;font:700 20px Inter;letter-spacing:3px;opacity:.7">OBJECTIF</div>
   <div style="position:absolute;left:28px;top:52px;font:800 34px Inter">Week-end à Lisbonne</div>
   <div style="position:absolute;left:28px;right:28px;top:118px;height:18px;border-radius:9px;background:rgba(255,255,255,.22)"><div id="apGB" style="height:18px;width:0;border-radius:9px;background:linear-gradient(90deg,#b9c8ff,#fff);box-shadow:0 0 18px rgba(255,255,255,.8)"></div></div>
   <div id="apGP" style="position:absolute;right:28px;top:26px;font:800 26px Inter">0 %</div>
   <div id="apGA" style="position:absolute;left:28px;top:144px;font:600 19px Inter;opacity:.75">0 € / 400 €</div></div>
  <div style="position:absolute;left:30px;right:30px;top:570px;height:96px;border-radius:28px;background:#fff;display:flex;align-items:center;padding:0 24px;font:700 27px Inter;box-shadow:0 10px 26px rgba(20,30,90,.08)">Arrondi auto
   <div id="apTg" style="margin-left:auto;width:92px;height:54px;border-radius:27px;background:#d9dcea;position:relative"><div id="apTk" style="position:absolute;left:5px;top:5px;width:44px;height:44px;border-radius:50%;background:#fff;box-shadow:0 3px 8px rgba(0,0,0,.2)"></div></div></div>
  <div id="tr0" style="position:absolute;left:30px;right:30px;top:690px;height:96px;border-radius:28px;background:#fff;box-shadow:0 10px 26px rgba(20,30,90,.08);display:flex;align-items:center;gap:18px;padding:0 22px">
<div style="width:58px;height:58px;border-radius:18px;background:#fff1e0;display:flex;align-items:center;justify-content:center;font-size:30px">🥐</div>
<div><div style="font:700 27px Inter;color:#0b1030">Boulangerie</div><div style="font:500 21px Inter;color:#7a80a0;margin-top:3px">Payé 1,20 €</div></div>
<div style="margin-left:auto;font:800 29px Inter;color:#2f5bff">+0,80 €</div></div><div id="tr1" style="position:absolute;left:30px;right:30px;top:802px;height:96px;border-radius:28px;background:#fff;box-shadow:0 10px 26px rgba(20,30,90,.08);display:flex;align-items:center;gap:18px;padding:0 22px">
<div style="width:58px;height:58px;border-radius:18px;background:#e5ecff;display:flex;align-items:center;justify-content:center;font-size:30px">🚇</div>
<div><div style="font:700 27px Inter;color:#0b1030">Métro</div><div style="font:500 21px Inter;color:#7a80a0;margin-top:3px">Payé 2,10 €</div></div>
<div style="margin-left:auto;font:800 29px Inter;color:#2f5bff">+0,90 €</div></div><div id="tr2" style="position:absolute;left:30px;right:30px;top:914px;height:96px;border-radius:28px;background:#fff;box-shadow:0 10px 26px rgba(20,30,90,.08);display:flex;align-items:center;gap:18px;padding:0 22px">
<div style="width:58px;height:58px;border-radius:18px;background:#f2e6ff;display:flex;align-items:center;justify-content:center;font-size:30px">🎬</div>
<div><div style="font:700 27px Inter;color:#0b1030">Cinéma</div><div style="font:500 21px Inter;color:#7a80a0;margin-top:3px">Payé 9,50 €</div></div>
<div style="margin-left:auto;font:800 29px Inter;color:#2f5bff">+0,50 €</div></div><div id="tr3" style="position:absolute;left:30px;right:30px;top:1026px;height:96px;border-radius:28px;background:#fff;box-shadow:0 10px 26px rgba(20,30,90,.08);display:flex;align-items:center;gap:18px;padding:0 22px">
<div style="width:58px;height:58px;border-radius:18px;background:#e3f7ea;display:flex;align-items:center;justify-content:center;font-size:30px">🛒</div>
<div><div style="font:700 27px Inter;color:#0b1030">Courses</div><div style="font:500 21px Inter;color:#7a80a0;margin-top:3px">Payé 23,40 €</div></div>
<div style="margin-left:auto;font:800 29px Inter;color:#2f5bff">+0,60 €</div></div>
  <div id="apOK" style="position:absolute;left:30px;right:30px;top:36px;height:110px;border-radius:34px;background:rgba(20,24,40,.92);color:#fff;display:flex;align-items:center;gap:18px;padding:0 24px;font:700 26px Inter;box-shadow:0 20px 50px rgba(0,0,0,.3)"><div style="width:62px;height:62px;border-radius:18px;background:linear-gradient(150deg,#4d70ff,#2236e0);display:flex;align-items:center;justify-content:center"><svg width="34" height="34" viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5" stroke="#fff" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></div><div>Objectif atteint<div style="font:500 21px Inter;opacity:.7;margin-top:3px">Lisbonne, c'est payé.</div></div></div>
  <div style="position:absolute;left:50%;bottom:16px;width:200px;height:8px;margin-left:-100px;border-radius:4px;background:#0b1030"></div>
 </div>
 <canvas id="phF" width="1080" height="1920" style="position:absolute;left:0;top:0;width:1080px;height:1920px"></canvas></div>`);
// homography: rect (0,0,w,h) -> quad TL,TR,BR,BL (px)
function homog(w,h,q){const adj=m=>[m[4]*m[8]-m[5]*m[7],m[2]*m[7]-m[1]*m[8],m[1]*m[5]-m[2]*m[4],m[5]*m[6]-m[3]*m[8],m[0]*m[8]-m[2]*m[6],m[2]*m[3]-m[0]*m[5],m[3]*m[7]-m[4]*m[6],m[1]*m[6]-m[0]*m[7],m[0]*m[4]-m[1]*m[3]];
 const mm=(a,b)=>{const c=[];for(let i=0;i<3;i++)for(let j=0;j<3;j++){let s=0;for(let k=0;k<3;k++)s+=a[3*i+k]*b[3*k+j];c[3*i+j]=s;}return c;};
 const mv=(m,v)=>[m[0]*v[0]+m[1]*v[1]+m[2]*v[2],m[3]*v[0]+m[4]*v[1]+m[5]*v[2],m[6]*v[0]+m[7]*v[1]+m[8]*v[2]];
 const basis=(p)=>{const m=[p[0][0],p[1][0],p[3][0],p[0][1],p[1][1],p[3][1],1,1,1];const v=mv(adj(m),[p[2][0],p[2][1],1]);return mm(m,[v[0],0,0,0,v[1],0,0,0,v[2]]);};
 const s=basis([[0,0],[w,0],[w,h],[0,h]]),d=basis(q);let t=mm(d,adj(s));t=t.map(x=>x/t[8]);
 return `matrix3d(${t[0]},${t[3]},0,${t[6]},${t[1]},${t[4]},0,${t[7]},0,0,1,0,${t[2]},${t[5]},0,${t[8]})`;}
// ---------------------------------------------------------------- S8-S9 UI (search bar, idea card, pills) inside a container that later shrinks into a phone
const UI=mk(WD,`<div id="ui" class="L" style="width:1080px;height:1920px;transform-origin:540px 960px"></div>`);
const UIBG=mk(UI,`<div id="uibg" class="L" style="width:1080px;height:1920px;border-radius:0;overflow:hidden;background:url(${BG.C}) center/cover"></div>`);
const BAR=mk(UI,`<div id="bar" class="L" style="left:90px;top:560px;width:900px;height:150px;border-radius:75px;background:rgba(255,255,255,.75);backdrop-filter:blur(20px);box-shadow:inset 0 0 0 2px #fff,0 24px 60px rgba(40,50,110,.16);overflow:hidden;transform-origin:825px 75px">
  <div id="barT" style="position:absolute;left:60px;top:0;height:150px;display:flex;align-items:center;font:500 62px Inter;color:${NAVY}"></div></div>`);
const BTN=mk(UI,`<div id="btn" class="L" style="left:875px;top:585px;width:100px;height:100px;border-radius:50%;background:linear-gradient(150deg,#5a78ff,#2236e0);box-shadow:0 10px 26px rgba(34,54,224,.45);display:flex;align-items:center;justify-content:center"><svg width="44" height="44" viewBox="0 0 24 24"><path d="M12 19V5M5 12l7-7 7 7" stroke="#fff" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></div>`);
const IDEA=mk(UI,`<div id="idea" class="L" style="left:160px;top:790px;width:760px;height:900px;border-radius:44px;background:#fff;box-shadow:0 30px 80px rgba(40,50,110,.18);overflow:hidden">
  <canvas id="ideaW" width="760" height="900" style="position:absolute;inset:0"></canvas><canvas id="ideaC" width="760" height="900" style="position:absolute;inset:0"></canvas>
  <div id="ideaL" style="position:absolute;left:0;width:760px;height:8px;background:linear-gradient(90deg,rgba(124,77,255,0),#9a7bff,rgba(124,77,255,0));box-shadow:0 0 30px 8px rgba(154,123,255,.7)"></div>
  <div id="ideaTag" style="position:absolute;left:30px;top:28px;height:64px;padding:0 26px;border-radius:32px;background:#eef0f8;color:#4E5682;font:600 30px Inter;display:flex;align-items:center">Esquisse</div></div>`);
const PILLS=['Votre besoin','On écoute','On cherche','On trouve'].map((w,i)=>mk(UI,`<div id="pl${i}" class="pill light" style="left:0;top:${830+i*150}px">${i==3?`<svg id="ck" width="40" height="40" viewBox="0 0 24 24"><circle cx="12" cy="12" r="11" fill="${BLUE}"/><path d="M7 12.5l3.2 3.2L17 9" stroke="#fff" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>`:`<div class="dot" style="color:${BLUE}"></div>`}${w}</div>`));
// phone frame for S10 (scaled UI goes inside)
const PF=mk(WD,`<div id="pf" class="L" style="left:540px;top:960px"><div style="position:absolute;left:-302px;top:-536px;width:604px;height:1072px;border-radius:96px;background:linear-gradient(120deg,#3a3d48,#0e0f14 40%,#2c2f38);box-shadow:0 70px 160px rgba(0,0,0,.55),inset 0 0 0 3px rgba(255,255,255,.18)"></div></div>`);
WD.insertBefore(PF,UI);
const FEED2=mk(WD,`<div id="feed2" class="L" style="left:540px;top:960px"></div>`);
const F2C=mk(FEED2,`<div id="f2clip" style="position:absolute;left:-281px;top:-500px;width:562px;height:1000px;border-radius:78px;overflow:hidden;background:#000"><div id="f2in" style="position:absolute;left:0;top:0;width:562px"></div>
  <div id="f2ui" style="position:absolute;right:22px;bottom:170px;display:flex;flex-direction:column;gap:38px;align-items:center">
    <svg id="heart" width="64" height="64" viewBox="0 0 24 24"><path id="heartP" d="M12 21s-7.5-4.6-9.6-9.3C.9 8.3 3 4.5 6.6 4.5c2.1 0 3.6 1.2 5.4 3.2 1.8-2 3.3-3.2 5.4-3.2 3.6 0 5.7 3.8 4.2 7.2C19.5 16.4 12 21 12 21z" fill="rgba(255,255,255,.9)"/></svg>
    <svg width="58" height="58" viewBox="0 0 24 24"><path d="M4 5h16v11H9l-5 4z" fill="rgba(255,255,255,.9)"/></svg>
    <svg width="58" height="58" viewBox="0 0 24 24"><path d="M14 5l7 7-7 7v-4c-6 0-9 2-11 5 1-6 4-10 11-11z" fill="rgba(255,255,255,.9)"/></svg></div>
  <div style="position:absolute;left:30px;bottom:60px;font:700 30px Inter">@votremarque</div></div>`);
const F2I=$('f2in');
for(let i=0;i<6;i++){const last=i===5;mk(F2I,`<div style="position:absolute;left:0;top:${i*1000}px;width:562px;height:1000px;background:${last?'linear-gradient(170deg,#141b52,#05071c)':'#eceef3'}">${last?`<canvas id="f2can" width="562" height="1000" style="position:absolute;inset:0"></canvas>`:`<div style="position:absolute;left:0;top:220px;width:562px;height:560px;transform:scale(.9)">${prodShape(['bottle','jar','tube','box','bottle'][i],[30,200,330,40,260][i]).replace(/left:(\d+)px/g,(m,a)=>'left:'+(+a-120)+'px')}</div>`}</div>`);}
const TOUCH=mk(WD,`<div id="touch" class="L" style="width:110px;height:110px;margin:-55px;border-radius:50%;background:rgba(255,255,255,.45);box-shadow:0 0 0 3px rgba(255,255,255,.9),0 10px 30px rgba(0,0,0,.3)"></div>`);
const RIP=mk(WD,`<div id="rip" class="L" style="width:110px;height:110px;margin:-55px;border-radius:50%;box-shadow:0 0 0 4px rgba(255,255,255,.8)"></div>`);
// ---------------------------------------------------------------- end card
const END=mk(WD,`<div id="end" class="L" style="width:1080px;height:1920px"></div>`);
mk(END,markSVG('lg2',600).replace('class="L"','class="L" style="left:240px;top:470px;overflow:visible"'));
// S1 logo
mk(WD,markSVG('lg1',760).replace('class="L"','class="L" style="left:160px;top:760px;overflow:visible"'));
// ---------------------------------------------------------------- pills row (S6)
const ROW=mk(WD,`<div id="row" class="L rowf" style="top:1560px;left:0"></div>`);
const RP=['Boisson','Parfum','Appli'].map((w,i)=>mk(ROW,`<div id="rp${i}" class="pill glass" style="position:relative"><div class="dot"></div>${w}</div>`));
// timer pill
const TIMER=mk(WD,`<div id="timer" class="pill glass" style="left:400px;top:1520px"><div id="tdot" class="dot" style="color:#ff5a5a"></div><span id="tval">0:01</span></div>`);
const HAND=mk(WD,`<div id="handle" class="pill" style="left:0;top:1560px;background:#fff;color:#1A1AFF;font-weight:700"><span id="hval"></span></div>`);
const MENTION=mk(ST,`<div id="mention" class="L" style="left:0;width:1080px;top:1866px;text-align:center;font:500 24px Inter;color:rgba(255,255,255,.55);letter-spacing:.02em">Concept – pub non officielle</div>`);
// ---------------------------------------------------------------- orb (always on top of the world)
const ORB=mk(WD,`<div id="orb" class="orb"></div>`);
const ORBT=[...Array(5)].map((_,i)=>mk(WD,`<div id="ot${i}" class="orb" style="opacity:.2"></div>`));
// ---------------------------------------------------------------- texts (2-word captions, blur + slide like the reference)
const TOPSH=mk(ST,`<div id="topsh" class="L" style="width:1080px;height:760px;background:linear-gradient(180deg,rgba(0,0,0,.82),rgba(0,0,0,.55) 55%,rgba(0,0,0,0))"></div>`);
const TXT=mk(ST,`<div id="txt" class="L" style="width:1080px;height:1920px"></div>`);
// [tin, tout, html, y, size, dark?, ulDelay]
const LINES=[
 [0.15,0.79,'Votre produit',330,132],
 [0.79,1.95,'a une seconde.',330,132],
 [2.1,3.3,'Une seule seconde,',330,112],
 [3.3,4.1,'avant le <u>scroll.</u>',330,132],
 [4.5,5.55,'Photo posée ?',300,132],
 [5.62,6.6,'<u>On passe.</u>',300,140],
 [7.05,8.0,'Qui bouge ?',300,140],
 [8.15,9.9,"On <u>reste.</u>",240,150],
 [12.08,12.95,'Une boisson,',250,122],
 [13.02,13.85,'un parfum,',250,122],
 [13.88,14.9,'une appli.',250,122],
 [15.6,16.65,'Votre produit',250,132],
 [16.75,18.7,'prend <u>vie.</u>',250,140],
 [20.2,21.45,'Vous avez l’idée ?',300,112,1],
 [21.52,23.85,'On la <u>construit.</u>',300,124,1],
 [24.2,24.95,'Pas encore ?',300,124,1],
 [25.02,26.35,'On la <u>trouve.</u>',300,124,1],
 [26.75,28.0,'Votre besoin.',300,124,1],
 [28.06,28.9,'On <u>s’adapte.</u>',300,124,1],
 [29.9,30.48,'Et là,',210,124],
 [30.5,30.95,'le pouce',210,124],
 [30.97,32.9,'<u>s’arrête.</u>',210,140],
 [34.75,42.5,'Rebond Motion',1010,118],
 [35.9,42.5,'Faites bouger',1210,92,0,0,1],
 [36.35,42.5,'<u>votre</u> produit.',1320,92,0,0,1],
 [37.86,42.5,'Écrivez-moi.',1700,64,0,0,1],
];
LINES.forEach((L,i)=>{const html=L[2].replace(/<u>(.*?)<\/u>/,(m,a)=>`<span style="position:relative">${a}<i id="u${i}" class="ul ${L[5]?'uld':''}"></i></span>`);
  mk(TXT,`<div id="ln${i}" class="L tt" style="left:0;width:1080px;text-align:center;top:${L[3]}px;font-size:${L[4]}px;${L[5]?'text-shadow:0 2px 24px rgba(255,255,255,.7);':''}color:${L[5]?NAVY:(L[7]?'rgba(255,255,255,.92)':'#fff')}">${html}</div>`);});
function lineFx(i,t){const [a,b]=LINES[i],el=$('ln'+i);if(t<a-.01||t>b+.4){el.style.visibility='hidden';return;}
  const pi=o4(seg(t,a,a+.34)),po=i3(seg(t,b-.16,b+.06));const sl=(i%2?1:-1);
  set(el,{x:(1-pi)*sl*-70+po*sl*60,y:(1-pi)*22-po*26,op:pi*(1-po),b:(1-pi)*16+po*14,s:1+(1-pi)*.04,f:.6});
  const u=$('u'+i);if(u)u.style.transform=`scaleX(${o4(seg(t,a+.28,a+.62)).toFixed(3)})`;}
// ---------------------------------------------------------------- image sequences
const CANF=[],WIREF=[],PERFF=[],PHF=[];
function loadSeq(arr,dir,n){const ps=[];for(let i=0;i<n;i++){const im=new Image();im.src=`assets/${dir}/${String(i).padStart(4,'0')}.webp`;arr.push(im);ps.push(im.decode().catch(()=>0));}return ps;}
const LOADS=[...loadSeq(CANF,'can',271),...loadSeq(WIREF,'wire',77),...loadSeq(PERFF,'perf',60),...loadSeq(PHF,'phone',Object.keys(window.PQ).length)];
// slow playback: blend two neighbour frames (frame f can be fractional)
function drawBlend(cv,arr,f,o={}){const i=Math.max(0,Math.floor(f)),a=f-i,g=cv.getContext('2d');drawFrame(cv,arr[i],o);const n=arr[i+1];if(a>.001&&n&&n.complete){g.globalAlpha=a;g.drawImage(n,o.x||0,o.y||0,o.w||cv.width,o.h||cv.height);g.globalAlpha=1;}}
function drawFrame(cv,im,{x=0,y=0,w=cv.width,h=cv.height,clear=true}={}){const g=cv.getContext('2d');if(clear)g.clearRect(0,0,cv.width,cv.height);if(im&&im.complete&&im.naturalWidth)g.drawImage(im,x,y,w,h);}
// grain
{const cv=document.createElement('canvas');cv.width=cv.height=256;const g=cv.getContext('2d'),im=g.createImageData(256,256),r=mulberry(11);for(let i=0;i<im.data.length;i+=4){const v=r()*255;im.data[i]=im.data[i+1]=im.data[i+2]=v;im.data[i+3]=255;}g.putImageData(im,0,0);$('grain').style.backgroundImage=`url(${cv.toDataURL()})`;}

// ================================================================ seek
function vis(el,on){el.style.display=on?'':'none';if(!on)el.style.visibility='hidden';}
function bgDrift(el,t,k=1){set(el,{s:1+t*.004,r:Math.sin(t*.13)*.6*k,x:Math.sin(t*.21)*30*k,y:Math.cos(t*.17)*24*k});}
function orbAt(x,y,{s=1,sx=1,sy=1,op=1,b=0,br=1,col=null}={}){vis(ORB,1);set(ORB,{x,y,s,sx,sy,op,b,br});ORB.style.background=col?`radial-gradient(circle at 40% 35%,#fff 0%,${col} 40%,rgba(34,54,224,0) 72%)`:'';ORB.style.boxShadow=col?'0 0 40px 10px rgba(34,54,224,.45),0 0 120px 40px rgba(90,120,255,.25)':'';}
window.ready=false;
window.seek=async function(t){
  __T=t;
  vis(ORB,0);
  // ---------------- camera (always alive) + scene cams
  let camY=0,camS=1,camX=0,camR=0;
  // S1->S3 feed scroll: velocity-matched whip up after the orb
  if(t<7.2){camY=kf(t,[[1.62,0],[2.0,700,i2],[4.15,3780,o3]]);if(t>4.0)camY+=48*Math.exp(-(t-4.0)*6)*Math.sin((t-4.0)*15);}
  if(t>=6.1&&t<7.2)camY+=PITCH*o4(seg(t,6.1,6.75));
  if(t>=7.2&&t<8.0)camY=3780+PITCH;
  // tension push 7.0-8.0 then pull-back punch on the drop
  if(t>=6.9&&t<8.0)camS=1+.14*i2(seg(t,6.9,8.0));
  if(t>=8.0&&t<12)camS=lerp(1.14,1,o4(seg(t,8.0,8.7)))+.02*seg(t,8.7,12);
  if(t>=7.85&&t<8.0){camX+=8*Math.sin(t*170);}
  if(t>=8.0&&t<8.35){const k=1-seg(t,8.0,8.35);camX+=16*k*Math.sin(t*120);camY+=0;}
  const dr=1;const sc=1+.03+.012*Math.sin(t*2*Math.PI/9),dx=12*Math.sin(t*.37)+6*Math.sin(t*.91),dy=9*Math.cos(t*.29)+5*Math.sin(t*.77),rr=.3*Math.sin(t*.23);
  ST.style.transform=`translate(${dx.toFixed(2)}px,${dy.toFixed(2)}px) scale(${sc.toFixed(4)}) rotate(${rr.toFixed(3)}deg)`;
  $('grain').style.transform=`translate(${-(Math.floor(t*30*37)%64)}px,${-(Math.floor(t*30*53)%64)}px)`;
  // ---------------- backgrounds
  const inA=t<8.0,inV=(t>=8.0&&t<19.6)||(t>=28.0&&t<34.3),inC=(t>=19.4&&t<28.9),inF=t>=34.0;
  [bgA,bgV,bgC,bgF].forEach(e=>vis(e,0));
  if(inA){vis(bgA,1);bgDrift(bgA,t);bgA.style.transform+=` translateY(${(camY*.08).toFixed(1)}px)`;}
  if(inV){vis(bgV,1);bgDrift(bgV,t);}
  if(inC){vis(bgC,1);bgDrift(bgC,t,.5);const r=t<20.2?o3(seg(t,19.45,20.2))*1500:2000;bgC.style.clipPath=t<20.2?`circle(${r.toFixed(0)}px at 540px 960px)`:'none';}
  if(inF){vis(bgF,1);bgDrift(bgF,t);const r=t<34.6?o3(seg(t,34.05,34.6))*1600:2200;bgF.style.clipPath=t<34.6?`circle(${r.toFixed(0)}px at ${540+300}px ${960+200}px)`:'none';}
  // ---------------- world transform
  WD.style.transform=`translate(${camX.toFixed(2)}px,0) scale(${camS.toFixed(4)}) rotate(${camR}deg)`;
  // ---------------- S1 logo bounce (0-2.0)
  const lg1=$('lg1');
  if(t<2.6){vis(lg1,1);const L0=[160,760],K=3.8;const P=u=>{const p=arcPt(u);return [L0[0]+p[0]*K,L0[1]+p[1]*K];};
    const u=ios(seg(t,.45,1.2));$('lg1p').setAttribute('stroke-dasharray',`${u.toFixed(4)} 1`);$('lg1p').setAttribute('stroke-opacity',u<.003?0:1);
    set(lg1,{y:camY,op:1,f:0});
    let ox,oy,sx=1,sy=1;const R=36;
    if(t<.45){const p=P(0);ox=p[0];oy=lerp(-160,p[1]-R,i2(seg(t,0,.45)));}
    else if(t<1.2){const p=P(u);ox=p[0];oy=p[1]-R;}
    else{const p=P(1);ox=p[0];const h1=110,h2=40;
      if(t<1.42){const q=seg(t,1.2,1.42);oy=p[1]-R-h1*4*q*(1-q);}
      else if(t<1.56){const q=seg(t,1.42,1.56);oy=p[1]-R-h2*4*q*(1-q);}
      else if(t<1.68){oy=p[1]-R;}
      else{oy=p[1]-R-lerp(0,2600,i3(seg(t,1.68,2.1)));}
    }
    const sq=c=>{const d=Math.abs(t-c);return d<.08?(1-d/.08):0;};
    const k=sq(.45)*.35+sq(1.2)*.3+sq(1.42)*.2+sq(1.56)*.12+(t>1.6&&t<1.68?.3*seg(t,1.6,1.68):0);
    sx=1+k;sy=1-k*.7;if(t>1.68){sx=1-.35*seg(t,1.68,1.8);sy=1+.9*seg(t,1.68,1.8);}
    orbAt(ox,oy+camY,{sx,sy,s:.8});
    $('lg1d').setAttribute('opacity',0);
    ORBT.forEach((e,i)=>{const tt=t-(i+1)*.035;let q;
      if(tt<.45){const p=P(0);q=[p[0],lerp(-160,p[1]-R,i2(seg(tt,0,.45)))];}else if(tt<1.2){const p=P(ios(seg(tt,.45,1.2)));q=[p[0],p[1]-R];}else{const p=P(1);q=[p[0],tt>1.68?p[1]-R-lerp(0,2600,i3(seg(tt,1.68,2.1))):p[1]-R];}
      set(e,{x:q[0],y:q[1]+camY,s:.8*(1-i*.12),op:.22*(1-i*.15)});});
  }else{vis(lg1,0);ORBT.forEach(e=>vis(e,0));}
  // ---------------- feed (S2-S4)
  if(t>=1.5&&t<8.7){vis(FEED,1);
    const out=t>=8.0;set(FEED,{y:camY});
    PROD.forEach((p,i)=>{if(i<3)return;const el=$('fc'+i);let o={op:1,f:.4};
      if(i===6){ // the swiped card
        const q=o4(seg(t,5.75,6.25));o={x:-1300*i2(q),r:-14*q,op:1,f:.4};}
      if(i===7&&out){const q=o4(seg(t,8.0,8.6));o={y:260*q,rx:65*q,op:1-q,s:1+.1*q};}
      if(out&&i!==7){o.op=1-seg(t,8.0,8.15);}
      // scroll blur look
      set(el,o);});
    const fc=CANF[0];[6,7].forEach(i=>{const cv=$('fcan'+i);if(cv&&!cv.dataset.d&&fc.complete){drawFrame(cv,i===6?CANF[200]:fc);cv.dataset.d=1;}});
  }else vis(FEED,0);
  // timer pill (2.6-4.2)
  if(t>=2.55&&t<4.3){const p=spr(seg(t,2.55,3.3),2.2,.55),q=i3(seg(t,3.95,4.25));set(TIMER,{s:.6+.4*p,op:clamp(p*2)*(1-q),y:-40*q,b:q*10,f:.8});$('tval').textContent=t<3.6?'0:01':'0:00';$('tdot').style.opacity=(Math.floor(t*4)%2)?1:.3;}else vis(TIMER,0);
  // orb during feed: flies up with camera, then drops on the can card
  if(t>=2.1&&t<7.45)vis(ORB,0);
  if(t>=7.45&&t<8.0){const p=i3(seg(t,7.45,8.0));orbAt(540,lerp(-200,880,p),{s:.9,sy:1+p*.6,sx:1-p*.25});}
  // ---------------- S5 drop: flash, shock ring, sparks, can bursts out (8.0-13.15)
  const fl=t>=8.0&&t<8.45?Math.pow(1-seg(t,8.0,8.45),2)*.85:0;$('flash').style.opacity=fl.toFixed(3);
  if(t>=8.0&&t<8.7){const q=o3(seg(t,8.0,8.7));set(SHOCK,{s:q*160,op:1-q});}else vis(SHOCK,0);
  SPARKS.forEach((e,i)=>{if(t>=8.0&&t<9.4){const a=i/22*6.283+.3*Math.sin(i*7),q=o4(seg(t,8.0,9.2)),R=(300+((i*53)%5)*90)*q;set(e,{x:540+Math.cos(a)*R,y:960+Math.sin(a)*R*1.25+120*q*q,op:(1-seg(t,8.6,9.4)),s:1-.5*q});}else vis(e,0);});
  // can + morphs (8.0-19.3)
  const M1=[12.88,13.12],M2=[13.86,14.1],M3=[19.0,19.28];
  const contract=(a)=>({s:lerp(1,.06,i3(seg(t,a[0],a[1]))),b:12*seg(t,a[0],a[1]),br:1+2.5*seg(t,a[0],a[1])});
  const expand=(a)=>{const q=seg(t,a[1],a[1]+.75);return {s:lerp(.06,1,spr(q,1.9,.5)),b:10*(1-o3(seg(t,a[1],a[1]+.25))),br:1+2*(1-o3(seg(t,a[1],a[1]+.3)))};};
  if(t>=8.0&&t<M1[1]){vis(CAN,1);drawBlend(CAN,CANF,66*seg(t,8.0,13.12)); // calm part only (whips start at frame 67)
    let o;if(t<M1[0]){const q=spr(seg(t,8.0,8.9),1.6,.5);o={s:lerp(.4,.88,q),y:lerp(-60,0,o4(seg(t,8.0,8.6))),b:6*(1-o4(seg(t,8.0,8.3)))};}else o=contract(M1);
    set(CAN,{...o,f:.8});}else vis(CAN,0);
  if(t>=M1[1]&&t<M2[1]){vis(PERF,1);const o=t<M2[0]?expand(M1):contract(M2);set(PERF,{...o,s:o.s*.84,y:70,f:1});drawFrame(PERF,PERFF[Math.min(59,Math.floor(59*seg(t,M1[1],M2[1])))]);}else vis(PERF,0);
  if(t>=M2[1]&&t<M3[1]){vis(PHONE,1);const o=t<M3[0]?expand(M2):contract(M3);
    set(PHONE,{...o,s:o.s*.9,y:45+8*Math.sin((t-14.1)*1.3),f:1});
    const NF=PHF.length,fi=Math.min(NF-1,Math.floor((NF-1)*seg(t,M2[1],M3[1])));drawFrame($('phF'),PHF[fi]);
    $('app').style.transform=homog(AW,AH,PQ[fi].map(p=>[p[0]*1080,p[1]*1920]));
    // app life, on the 120 BPM grid
    const tg=o4(seg(t,14.9,15.12));$('apTk').style.left=(5+38*tg)+'px';$('apTg').style.background=tg>.5?'#2f5bff':'#d9dcea';
    for(let i=0;i<4;i++){const k=spr(seg(t,15.0+i*.5,15.55+i*.5),2,.55);set($('tr'+i),{y:(1-k)*60,s:.92+.08*k,op:clamp(k*2.5)});}
    const bal=lerp(0,412.6,io4(seg(t,15.0,17.6)));$('apBal').textContent=bal.toFixed(2).replace('.',',')+' €';
    const g=Math.min(1,bal/400);$('apGB').style.width=(g*100).toFixed(2)+'%';$('apGP').textContent=Math.round(g*100)+' %';$('apGA').textContent=Math.round(g*400)+' € / 400 €';
    set($('apGoal'),{s:1+.04*Math.sin(Math.PI*seg(t,17.95,18.3))});
    const n=spr(seg(t,18.15,18.75),2.2,.55);set($('apOK'),{y:(1-n)*-150,s:.85+.15*n,op:clamp(n*2)});
  }else vis(PHONE,0);
  // orb between morphs
  const mo=[M1,M2,M3].find(m=>t>=m[0]-.02&&t<m[1]+.22);
  if(mo&&t<19.3){const q=t<mo[1]?o3(seg(t,mo[0]+.1,mo[1])):1-i3(seg(t,mo[1],mo[1]+.22));orbAt(540,960,{s:1.2*q,op:clamp(q*1.4)});}
  // orb after phone: hovers, then the white world opens from it
  if(t>=19.28&&t<20.5){const q=seg(t,19.28,19.6);const mv=o4(seg(t,19.6,20.1));const col=t>19.6?'#5a78ff':null;
    orbAt(lerp(540,925,mv),lerp(960,635,mv),{s:lerp(1.2,.9,mv),col,op:t>20.35?1-seg(t,20.35,20.5):1});}
  if(t>=8.0&&t<19.28&&!mo)vis(ORB,0);
  // pills row (S6)
  if(t>=11.9&&t<19.2){vis(ROW,1);const sel=t<12.88?0:t<13.86?1:2;const p=spr(seg(t,11.9,12.6),2,.55),q=i3(seg(t,18.75,19.15));
    const xs=[0,0,0];const ws=RP.map(e=>e.offsetWidth);const cx=[ws[0]/2,ws[0]+24+ws[1]/2,ws[0]+ws[1]+48+ws[2]/2];
    const tx=kf(t,[[12.75,cx[0]],[13.05,cx[1],o4],[13.85,cx[1]],[14.15,cx[2],o4]]);
    set(ROW,{x:540-tx,y:(1-p)*120+q*80,op:clamp(p*1.5)*(1-q),b:q*12});
    RP.forEach((e,i)=>{const on=i===sel;e.className='pill '+(on?'light':'glass');e.style.opacity=on?1:.55;e.style.transform=on?`scale(${(1+.08*Math.exp(-(t-[11.9,12.88,13.86][i])*8)).toFixed(3)})`:'scale(.94)';});}
  else vis(ROW,0);
  // ---------------- S8-S9 UI (19.9-28) and S10 zoom into a phone (28-34)
  if(t>=19.9&&t<28.95){vis(UI,1);
    // UI container: full screen until 28, then shrinks into the phone
    const z=io4(seg(t,28.0,28.8));const us=lerp(1,.52,z);
    set(UI,{s:us,y:lerp(0,0,z)});UI.style.clipPath=z>0?`inset(0 round ${(z*150).toFixed(0)}px)`:'none';
    UIBG.style.opacity=t<20.3?0:1;
    // bar grows out of the orb
    const g=spr(seg(t,20.05,20.75),1.8,.6);const bw=lerp(100,900,g);
    BAR.style.width=bw+'px';BAR.style.left=(990-bw)+'px';set(BAR,{op:clamp((t-20.05)*8),f:.5});
    set(BTN,{op:t<20.3?0:1,s:1-.12*Math.exp(-Math.pow((t-21.62)*14,2))-.12*Math.exp(-Math.pow((t-24.0)*14,2)),f:.5});
    const bt=$('barT');let txt='';
    if(t<24.0){const k=clamp(Math.floor((t-20.55)*13),0,10);txt='Votre idée'.slice(0,k);}
    else if(t<24.35){txt='Votre idée'.slice(0,Math.max(0,10-Math.floor((t-24.0)*40)));}
    else if(t<26.9){const k=clamp(Math.floor((t-24.45)*14),0,14);txt='Votre besoin ?'.slice(0,k);}
    else txt='Votre besoin ?';
    const caret=(Math.floor(t*2.4)%2===0)||t<21.4;bt.innerHTML=txt.replace(/ /g,'&nbsp;')+`<span style="display:inline-block;width:5px;height:64px;margin-left:6px;background:${BLUE};opacity:${caret?1:0}"></span>`;
    // idea card
    if(t>=21.7&&t<24.5){vis(IDEA,1);const p=spr(seg(t,21.7,22.4),1.8,.55),q=o4(seg(t,24.05,24.45));set(IDEA,{y:(1-p)*-160-q*0,x:-1300*i2(q),r:-10*q,s:.85+.15*p,op:clamp(p*2),f:.6});
      vis(IDEA,1);const cf=Math.min(66,(t-21.7)*15);drawBlend($('ideaW'),WIREF,cf,{x:110,y:-40,w:540,h:960});
      const fill=o3(seg(t,22.55,23.45));const cv=$('ideaC');const g2=cv.getContext('2d');g2.clearRect(0,0,760,900);
      if(fill>0){g2.save();const yy=900*(1-fill);g2.beginPath();g2.rect(0,yy,760,900);g2.clip();g2.fillStyle='#14193C';g2.fillRect(0,0,760,900);{const i=Math.floor(cf),a=cf-i;g2.drawImage(CANF[i],110,-40,540,960);if(a>.001){g2.globalAlpha=a;g2.drawImage(CANF[i+1],110,-40,540,960);g2.globalAlpha=1;}}g2.restore();}
      set($('ideaL'),{y:900*(1-fill)-4,op:fill>0&&fill<1?1:0});$('ideaTag').textContent=fill>.5?'Rendu':'Esquisse';}
    else vis(IDEA,0);
    // pills stack
    PILLS.forEach((e,i)=>{const a=24.6+i*.5;if(t>=a&&t<28.0+2){vis(e,1);const p=spr(seg(t,a,a+.6),2.2,.5);e.style.left=(540-e.offsetWidth/2)+'px';set(e,{y:(1-p)*60,s:.7+.3*p,op:clamp(p*2),f:.5});}else vis(e,0);});
    if(t>=26.1){const c=spr(seg(t,26.1,26.6),2.6,.45);$('ck').style.transform=`scale(${c.toFixed(3)})`;}else $('ck').style.transform='scale(0)';
    // S10: once the UI is in the phone, the feed takes over the phone screen
  }else vis(UI,0);
  if(t>=28.0&&t<34.6){const z=io4(seg(t,28.0,28.8));vis(PF,1);
    const drop=t>=34.0?i3(seg(t,34.0,34.55)):0;
    set(PF,{s:lerp(1.92,1,z)*(1+.06*seg(t,30.8,34)),op:clamp(z*3)*(1-drop),y:drop*900,b:drop*20});
    PF.style.zIndex=0;}else vis(PF,0);
  if(t>=28.95&&t<34.6){vis(FEED2,1);const drop=t>=34.0?i3(seg(t,34.0,34.55)):0;
    // swipes: 29.0, 29.5, 30.0 full; 30.5 lands on the product video
    const sw=[29.0,29.45,29.9,30.3,30.65];let pos=0;sw.forEach((a,i)=>{pos+=o4(seg(t,a,a+.32));});
    const lastBounce=t>30.97?18*Math.exp(-(t-30.97)*7)*Math.sin((t-30.97)*16):0;
    $('f2in').style.transform=`translateY(${(-pos*1000+lastBounce).toFixed(1)}px)`;
    $('f2clip').style.opacity=clamp((t-28.95)*10);
    set(FEED2,{s:1+.06*seg(t,30.8,34),y:drop*900,op:1-drop,b:drop*20});
    // product video in the feed
    drawBlend($('f2can'),CANF,Math.min(137,102+(t-29)*15),{x:-20,y:-40,w:600,h:1067});
    const hp=spr(seg(t,32.55,33.0),2.4,.45);$('heartP').setAttribute('fill',t>32.55?'#ff3b5c':'rgba(255,255,255,.9)');$('heart').style.transform=`scale(${(1+.35*Math.sin(Math.PI*clamp(hp))*(t<33.2?1:0)).toFixed(3)})`;
    // thumb
    const swp=sw.map(a=>seg(t,a-.05,a+.3));let ty=1250,on=0;sw.forEach((a,i)=>{const q=seg(t,a-.06,a+.28);if(q>0&&q<1){on=1;ty=lerp(1300,800,o3(q));}});
    const hold=t>=30.65+.28&&t<34.0;if(hold){on=1;ty=lerp(1300,1180,o3(seg(t,30.93,31.2)));}
    vis(TOUCH,on&&!drop);if(on)set(TOUCH,{x:640,y:ty,s:hold?1+.05*Math.sin(t*6):1});
    if(t>=31.2&&t<32.2){const q=o3(seg(t,31.2,32.0));set(RIP,{x:640,y:1180,s:1+q*1.8,op:1-q});}else vis(RIP,0);
  }else{vis(FEED2,0);vis(TOUCH,0);vis(RIP,0);}
  // "Sur vous." pill
  {const el=$('surv')||mk(WD,`<div id="surv" class="pill light" style="left:0;top:1640px"><div class="dot" style="color:${BLUE}"></div>Sur vous.</div>`);
   if(t>=31.85&&t<34.1){vis(el,1);const p=spr(seg(t,31.85,32.45),2.2,.5),q=i3(seg(t,33.8,34.1));el.style.left=(540-el.offsetWidth/2)+'px';set(el,{y:(1-p)*80,s:.7+.3*p,op:clamp(p*2)*(1-q),b:q*12,f:.6});}else vis(el,0);}
  // ---------------- S11 end card (34-42)
  if(t>=34.0){vis(END,1);const L0=[240,470],K=3.0;const P=u=>{const p=arcPt(u);return [L0[0]+p[0]*K,L0[1]+p[1]*K];};
    const R=30;const u=ios(seg(t,34.75,35.4));$('lg2p').setAttribute('stroke-dasharray',`${u.toFixed(4)} 1`);$('lg2p').setAttribute('stroke-opacity',u<.003?0:1);
    let ox,oy;const p0=P(0),p1=P(1);
    if(t<34.75){const q=i2(seg(t,34.25,34.75));ox=lerp(840,p0[0],o3(seg(t,34.0,34.5)));oy=lerp(1160,p0[1]-R,q)-(1-q)*400*Math.sin(Math.PI*seg(t,34.0,34.75));}
    else if(t<35.4){const p=P(u);ox=p[0];oy=p[1]-R;}
    else{ox=p1[0];const hops=[[35.4,35.62,80],[35.62,35.78,30],[35.78,35.88,10],[40.0,40.3,40],[40.3,40.45,12]];oy=p1[1]-R;for(const [a,b,h] of hops)if(t>=a&&t<b){const q=seg(t,a,b);oy-=h*4*q*(1-q);}}
    const sq=c=>{const d=Math.abs(t-c);return d<.07?(1-d/.07):0;};const k=sq(34.75)*.35+sq(35.4)*.3+sq(35.62)*.15+sq(40.3)*.15;
    const lime=seg(t,35.9,36.3);
    orbAt(ox,oy,{s:.62,sx:1+k,sy:1-k*.7,col:null,br:1});ORB.style.background=lime>0?`radial-gradient(circle at 40% 35%,#f6ffc8 0%,#D4FF00 ${(40+lime*25).toFixed(0)}%,rgba(212,255,0,0) 72%)`:'';ORB.style.boxShadow=lime>0?`0 0 40px 10px rgba(212,255,0,${(.45*lime).toFixed(2)})`:'';
    set($('lg2'),{op:1,f:.6});
    // handle typing
    const hp=spr(seg(t,36.4,37.0),2,.55);const k2=clamp(Math.floor((t-36.6)*14),0,13);
    $('hval').innerHTML='@rebondmotion'.slice(0,k2)+`<span style="display:inline-block;width:5px;height:58px;margin-left:5px;vertical-align:-8px;background:#1A1AFF;opacity:${(Math.floor(t*2.4)%2===0||k2<13)?1:0}"></span>`;
    vis(HAND,t>=36.4);if(t>=36.4){HAND.style.left=(540-HAND.offsetWidth/2)+'px';set(HAND,{y:(1-hp)*70,s:.7+.3*hp,op:clamp(hp*2),f:.6});}
    $('flash').style.opacity=t>41.6?(seg(t,41.6,42)).toFixed(3):$('flash').style.opacity;
    if(t>41.6){$('flash').style.background='#000';}
  }else{vis(END,0);vis(HAND,0);$('flash').style.background='#fff';}
  // ---------------- texts
  {const a=o3(seg(t,1.9,2.3))*(1-seg(t,7.9,8.05));vis(TOPSH,a>0);TOPSH.style.opacity=a;}
  LINES.forEach((L,i)=>lineFx(i,t));
  // mention: whenever the Ciao can is on screen
  vis(MENTION,(t>=4.0&&t<34.0));MENTION.style.color=(t>=19.6&&t<28.4)?'rgba(26,33,65,.5)':'rgba(255,255,255,.55)';
};
Promise.all([document.fonts.ready,...LOADS]).then(()=>{window.ready=true;});
