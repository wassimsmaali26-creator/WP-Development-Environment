// Backgrounds shared by scenes.
// petals(): Apple-wallpaper-like overlapping satin discs, drawn once to a canvas.
function petals({w=1700,h=2400,seed=3,n=30,dark='#050506',mid='#2a2b30',light='#c4c6ce',tint=null}={}){
  // large translucent "silk" discs: near-black bodies, soft rim light on the lit side, overlapping arcs (ref look)
  const cv=document.createElement('canvas');cv.width=w;cv.height=h;const g=cv.getContext('2d');const r=mulberry(seed);
  g.fillStyle=dark;g.fillRect(0,0,w,h);
  const hex=c=>[1,3,5].map(i=>parseInt(c.slice(i,i+2),16));const L=hex(light),M=hex(mid),D=hex(dark);
  const rgba=(c,a)=>`rgba(${c[0]},${c[1]},${c[2]},${a})`;
  const discs=[];
  const cols=5,rows=4;for(let j=0;j<rows;j++)for(let i=0;i<cols;i++){const R=430+r()*260;discs.push({x:-150+(i+.5+(r()-.5)*.8)*(w+300)/cols+(j%2)*120,y:-150+(j+.5+(r()-.5)*.8)*(h+300)/rows,R,a:-2.45+r()*.6});}
  discs.sort((a,b)=>(a.x+a.y)-(b.x+b.y));
  for(const d of discs){
    const cx=d.x+Math.cos(d.a)*d.R*.8,cy=d.y+Math.sin(d.a)*d.R*.8;
    // body: dark disc, then a blurred crescent of light hugging the lit edge
    g.save();g.beginPath();g.arc(d.x,d.y,d.R,0,Math.PI*2);g.shadowColor='rgba(0,0,0,.95)';g.shadowBlur=110;g.fillStyle=rgba(D,.97);g.fill();g.restore();
    g.save();g.beginPath();g.arc(d.x,d.y,d.R,0,Math.PI*2);g.clip();
    const ox=-Math.cos(d.a)*d.R*.32,oy=-Math.sin(d.a)*d.R*.32;
    g.filter='blur(38px)';g.beginPath();g.arc(d.x,d.y,d.R+30,0,Math.PI*2);g.arc(d.x+ox,d.y+oy,d.R*1.02,0,Math.PI*2,true);
    const lg=g.createLinearGradient(d.x+Math.cos(d.a)*d.R,d.y+Math.sin(d.a)*d.R,d.x,d.y);lg.addColorStop(0,rgba(L,.42));lg.addColorStop(.6,rgba(M,.28));lg.addColorStop(1,rgba(M,0));
    g.fillStyle=lg;g.fill('evenodd');g.restore();
    // rim: wide soft glow + thin bright line on the lit arc
    g.save();g.globalCompositeOperation='screen';
    g.beginPath();g.arc(d.x,d.y,d.R-6,d.a-1.5,d.a+1.5);g.strokeStyle=rgba(L,.16);g.lineWidth=40;g.filter='blur(18px)';g.stroke();
    g.beginPath();g.arc(d.x,d.y,d.R-2,d.a-1.15,d.a+1.15);g.strokeStyle=rgba(L,.5);g.lineWidth=4;g.filter='blur(2.5px)';g.stroke();
    g.beginPath();g.arc(d.x,d.y,d.R-2,d.a-.55,d.a+.55);g.strokeStyle=rgba(L,.35);g.lineWidth=2;g.filter='blur(.8px)';g.stroke();
    g.restore();
  }
  {const c2=document.createElement('canvas');c2.width=w;c2.height=h;const g2=c2.getContext('2d');g2.filter='blur(3px)';g2.drawImage(cv,0,0);g.clearRect(0,0,w,h);g.drawImage(c2,0,0);}
  if(tint){g.globalCompositeOperation='color';g.fillStyle=tint;g.fillRect(0,0,w,h);g.globalCompositeOperation='source-over';}
  const v=g.createRadialGradient(w/2,h/2,h*.2,w/2,h/2,h*.95);v.addColorStop(0,'rgba(0,0,0,0)');v.addColorStop(1,'rgba(0,0,0,.45)');g.fillStyle=v;g.fillRect(0,0,w,h);
  return cv.toDataURL('image/jpeg',.92);
}
const BG={};
BG.A=petals({seed:7});
// a petal background layer; drift(t) slowly rotates/scales it
function bgLayer(parent,url){const el=mk(parent,`<div class="L" style="left:-340px;top:-260px;width:2600px;height:1600px;background:url(${url}) center/cover"></div>`);el.dataset.nf=1;return el;}
function bgDrift(el,t,{s0=1.0,sp=.012,rot=.6}={}){set(el,{s:s0+t*sp,r:Math.sin(t*.13)*rot,x:Math.sin(t*.21)*30,y:Math.cos(t*.17)*20});}
// light background: bluish white with soft halos
function softBG({w=1700,h=2400,seed=5,base='#e9ebf4',blobs=['rgba(255,255,255,.9)','rgba(190,200,240,.55)','rgba(210,215,245,.6)']}={}){
  const cv=document.createElement('canvas');cv.width=w;cv.height=h;const g=cv.getContext('2d'),r=mulberry(seed);
  g.fillStyle=base;g.fillRect(0,0,w,h);
  for(let i=0;i<14;i++){const x=r()*w,y=r()*h,R=300+r()*700,c=blobs[i%blobs.length];const gr=g.createRadialGradient(x,y,0,x,y,R);gr.addColorStop(0,c);gr.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=gr;g.fillRect(0,0,w,h);}
  return cv.toDataURL('image/jpeg',.92);
}
BG.C=softBG({});
// procedural macro eye (blue iris), returns dataURL
function eyeImg({w=2200,h=1240}={}){
  const cv=document.createElement('canvas');cv.width=w;cv.height=h;const g=cv.getContext('2d'),r=mulberry(21);
  const cx=w*.52,cy=h*.5,RI=440,RP=120;
  g.fillStyle='#000';g.fillRect(0,0,w,h);
  // sclera hint
  let gr=g.createRadialGradient(cx,cy,RI*.9,cx,cy,RI*2.2);gr.addColorStop(0,'#1a2246');gr.addColorStop(.5,'#0b1030');gr.addColorStop(1,'#000');g.fillStyle=gr;g.fillRect(0,0,w,h);
  // iris base
  gr=g.createRadialGradient(cx,cy,RP,cx,cy,RI);gr.addColorStop(0,'#0a1460');gr.addColorStop(.25,'#2a46ff');gr.addColorStop(.6,'#1630c8');gr.addColorStop(.9,'#071048');gr.addColorStop(1,'#02041a');
  g.beginPath();g.arc(cx,cy,RI,0,7);g.fillStyle=gr;g.fill();
  // fibres
  g.save();g.beginPath();g.arc(cx,cy,RI,0,7);g.clip();
  for(let i=0;i<2600;i++){const a=r()*Math.PI*2,r0=RP*(1+r()*.3),r1=RI*(.5+r()*.5),wv=(r()-.5)*.08;
    g.strokeStyle=r()<.5?`rgba(130,160,255,${.05+r()*.18})`:`rgba(0,4,40,${.1+r()*.25})`;g.lineWidth=.6+r()*2.2;
    g.beginPath();g.moveTo(cx+Math.cos(a)*r0,cy+Math.sin(a)*r0);g.quadraticCurveTo(cx+Math.cos(a+wv)*(r0+r1)/2,cy+Math.sin(a+wv)*(r0+r1)/2,cx+Math.cos(a+wv*2)*r1,cy+Math.sin(a+wv*2)*r1);g.stroke();}
  // collarette ring
  g.strokeStyle='rgba(120,150,255,.35)';g.lineWidth=14;g.filter='blur(6px)';g.beginPath();g.arc(cx,cy,RP*1.9,0,7);g.stroke();g.filter='none';
  g.restore();
  // limbal ring
  g.strokeStyle='rgba(0,0,10,.9)';g.lineWidth=40;g.filter='blur(10px)';g.beginPath();g.arc(cx,cy,RI,0,7);g.stroke();g.filter='none';
  // pupil
  gr=g.createRadialGradient(cx,cy,0,cx,cy,RP*1.15);gr.addColorStop(0,'#000');gr.addColorStop(.85,'#000');gr.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=gr;g.beginPath();g.arc(cx,cy,RP*1.15,0,7);g.fill();
  // highlights
  g.fillStyle='rgba(255,255,255,.95)';g.filter='blur(2px)';g.beginPath();g.ellipse(cx-40,cy-20,22,26,0,0,7);g.fill();
  g.fillStyle='rgba(200,215,255,.85)';g.beginPath();g.ellipse(cx+170,cy+80,30,30,0,0,7);g.fill();g.filter='none';
  // eyelids
  g.fillStyle='#03040c';g.filter='blur(18px)';
  g.beginPath();g.moveTo(0,0);g.lineTo(w,0);g.lineTo(w,h*.08);g.quadraticCurveTo(cx,cy-RI*1.55,0,h*.3);g.fill();
  g.beginPath();g.moveTo(0,h);g.lineTo(w,h);g.lineTo(w,h*.86);g.quadraticCurveTo(cx+100,cy+RI*1.45,0,h*.92);g.fill();g.filter='none';
  // lower lid skin texture with lashes hint
  g.strokeStyle='rgba(110,130,200,.25)';for(let i=0;i<300;i++){const x=r()*w,y=h*.86+r()*h*.14;g.lineWidth=1;g.beginPath();g.moveTo(x,y);g.lineTo(x+20*(r()-.5),y-14-r()*20);g.stroke();}
  return cv.toDataURL('image/jpeg',.92);
}
// flat gradient background with soft halos + faint horizontal light streaks
function flatBG({w=1700,h=2400,seed=8,c0='#3346d8',c1='#1a2694',halo='rgba(120,150,255,.35)',streaks=26,sa=.10}={}){
  const cv=document.createElement('canvas');cv.width=w;cv.height=h;const g=cv.getContext('2d'),r=mulberry(seed);
  const lg=g.createLinearGradient(0,0,w*.3,h);lg.addColorStop(0,c0);lg.addColorStop(1,c1);g.fillStyle=lg;g.fillRect(0,0,w,h);
  for(let i=0;i<6;i++){const x=r()*w,y=r()*h,R=400+r()*700;const gr=g.createRadialGradient(x,y,0,x,y,R);gr.addColorStop(0,halo);gr.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=gr;g.fillRect(0,0,w,h);}
  for(let i=0;i<streaks;i++){const y=r()*h,x=r()*w,L=200+r()*900;const sg=g.createLinearGradient(x,0,x+L,0);sg.addColorStop(0,'rgba(255,255,255,0)');sg.addColorStop(.5,`rgba(220,230,255,${sa*(.4+r())})`);sg.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=sg;g.fillRect(x,y,L,1.5+r()*2.5);}
  const v=g.createRadialGradient(w/2,h/2,h*.3,w/2,h/2,h);v.addColorStop(0,'rgba(0,0,0,0)');v.addColorStop(1,'rgba(0,0,10,.35)');g.fillStyle=v;g.fillRect(0,0,w,h);
  return cv.toDataURL('image/jpeg',.92);
}
BG.F=flatBG({});
BG.V=flatBG({seed:4,c0:'#141b52',c1:'#05071c',halo:'rgba(60,80,200,.28)',streaks:30,sa:.08});
