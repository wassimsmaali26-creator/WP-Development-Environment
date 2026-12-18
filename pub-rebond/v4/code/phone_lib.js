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
