const END=45;let GT=0;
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
let TF=0;const ff=(d,a,z)=>ld(`B/F2/${d}/${String(Math.min(z,Math.max(a,Math.round(TF*24)))).padStart(4,'0')}.jpg`);
const lin=x=>x,Q=.5,bump=t=>Math.exp(-9*(((t+1e-6)%Q)));
const Cs=t=>kf(t,[[24,5.05],[26,7.4,lin],[27,8.2,lin],[28.6,10.1,lin],[29.8,11.0,lin],[31,12.4,lin],[33.6,14.4,lin]]);
const cimg=()=>ff('c',576,676);
const mkc=(p,s)=>{const c=mk(p,`<canvas width="1440" height="2560" style="${s};${/width/.test(s)?'':'width:1080px;height:1920px'}"></canvas>`),x=c.getContext('2d');x.scale(4/3,4/3);x.imageSmoothingQuality='high';return[c,x];};
// ---------- verre liquide : tout passe au travers, l'image se courbe seulement sur le bord
const DF=mk(document.body,'<svg width="0" height="0" style="position:absolute"></svg>');let VN=0;
function lentille(e,w,h,o={}){const{r=h/2,bz=h*.42,amp=h*.62,flou=.8,sat=1.25,lum=1.12,plus=.03}=o,c=document.createElement('canvas');c.width=w=Math.round(w);c.height=h=Math.round(h);const x=c.getContext('2d'),d=x.createImageData(w,h);
 for(let j=0;j<h;j++)for(let i=0;i<w;i++){const px=i+.5-w/2,py=j+.5-h/2,qx=Math.abs(px)-(w/2-r),qy=Math.abs(py)-(h/2-r);let D,nx=0,ny=0;if(qx>0&&qy>0){const l=Math.hypot(qx,qy)||1;D=r-l;nx=Math.sign(px)*qx/l;ny=Math.sign(py)*qy/l;}else if(qx>qy){D=r-qx;nx=Math.sign(px);}else{D=r-qy;ny=Math.sign(py);}
  const u=cl(1-D/bz),m=1-Math.sqrt(1-u*u),k=(j*w+i)*4;d.data[k]=128-nx*m*127;d.data[k+1]=128-ny*m*127;d.data[k+2]=128;d.data[k+3]=255;}
 x.putImageData(d,0,0);const id='vl'+VN++,dm=(k,q,m)=>`<feDisplacementMap in="b" in2="m" scale="${(amp*k).toFixed(1)}" xChannelSelector="R" yChannelSelector="G"/><feColorMatrix type="matrix" values="${m}" result="${q}"/>`;
 DF.insertAdjacentHTML('beforeend',`<filter id="${id}" filterUnits="userSpaceOnUse" primitiveUnits="userSpaceOnUse" x="0" y="0" width="${w}" height="${h}" color-interpolation-filters="sRGB"><feImage href="${c.toDataURL()}" x="0" y="0" width="${w}" height="${h}" preserveAspectRatio="none" result="m"/><feGaussianBlur in="SourceGraphic" stdDeviation="${flou}" result="b"/>${dm(1.10,'cr','1 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1 0')}${dm(1,'cg','0 0 0 0 0 0 1 0 0 0 0 0 0 0 0 0 0 0 1 0')}${dm(.90,'cb','0 0 0 0 0 0 0 0 0 0 0 0 1 0 0 0 0 0 1 0')}<feBlend in="cr" in2="cg" mode="screen" result="q"/><feBlend in="q" in2="cb" mode="screen"/><feColorMatrix type="saturate" values="${sat}"/><feComponentTransfer><feFuncR type="linear" slope="${lum}" intercept="${plus}"/><feFuncG type="linear" slope="${lum}" intercept="${plus}"/><feFuncB type="linear" slope="${lum}" intercept="${plus}"/></feComponentTransfer></filter>`);
 e.style.backdropFilter=`url(#${id})`;}
const mesure=e=>{const d=[];for(let p=e;p&&p!==document.body;p=p.parentElement)if(getComputedStyle(p).display=='none'){d.push([p,p.style.display]);p.style.display=p._d||'block';}const r=[e.offsetWidth,e.offsetHeight];d.forEach(([p,v])=>p.style.display=v);return r;};
// ---------- le bureau et son PC
const RM=mk(st,'<div class="F" style="transform-origin:0 0"></div>');mk(RM,'<img src="B/pc/bureau.jpg" style="position:absolute;width:1080px;height:1920px">');
const UW=1632,UH=960,K=.68,RA=[436.6,24.6,475.3,845],RB=[444,49,460,817];let M=null;
const ui=mk(RM,`<div class="L" style="width:${UW}px;height:${UH}px;transform-origin:0 0;overflow:hidden;background:#303030"></div>`);
const bc=mk(ui,'<canvas width="2400" height="1412" style="position:absolute;left:0;top:0;width:1632px;height:960px"></canvas>'),bx=bc.getContext('2d');bx.imageSmoothingQuality='high';
const bl=(d,k)=>ld(`B/bl3/${d}/${typeof k=='string'?k:String(k).padStart(4,'0')}.jpg`);
const PDN=['parfum','basket','bague','sac','lunettes','casque'];
async function blender(t){const q=t<12?['vue','vue']:t<14?['forme',Math.min(47,Math.floor((t-12)*24+.01))]:t<16?['matiere',Math.min(23,Math.floor((t-14)*12+.01))]:t<18?['lumiere',(k=>{const v=(t-16)*2-k;return k*4+(v<.1?1:v<.22?2:v<.36?3:4)})(Math.min(3,Math.floor((t-16)*2+.001)))]:t<20?['camera',Math.min(47,Math.floor((t-18)*24+.01))]:t<21?['vue','vue']:['vue',PDN[Math.min(5,Math.floor((t-21)*2+.01))]];
 bx.globalAlpha=1;bx.drawImage(await bl(...q),0,0,2400,1412);
 const p={12:['vue','vue'],14:['forme',47],16:['matiere',23],18:['lumiere',16],20:['camera',47]}[2*Math.floor(t/2+.0001)];if(p&&t<20.3){const u=sg(t,2*Math.floor(t/2+.0001),2*Math.floor(t/2+.0001)+.16);if(u<1){bx.globalAlpha=1-u;bx.drawImage(await bl(...p),0,0,2400,1412);bx.globalAlpha=1;}}}
const [cv,cx]=mkc(ui,`position:absolute;`);
const cur=mk(ui,'<div class="L"><div class="L" style="left:-45px;top:-45px;width:90px;height:90px;border-radius:45px;border:6px solid #fff"></div><svg width="58" height="70" viewBox="0 0 20 24" style="position:absolute;left:0;top:0;filter:drop-shadow(0 5px 8px #000a)"><path d="M1 1v18l5-4.5 3.2 7.5 3.4-1.5L9.400 13H16z" fill="#fff" stroke="#111" stroke-width="1.2"/></svg></div>');
const tint=mk(RM,'<div class="F" style="mix-blend-mode:soft-light"></div>');RM.insertBefore(tint,ui);
const [fc,fx]=mkc(st,'position:absolute;left:0;top:0;transform-origin:50% 50%'),flash=mk(st,'<div class="F" style="background:#fff"></div>');
// homographie : ecran 1632x960 vers ses 4 coins dans l'image
function homo(P){const A=[],B=[];[[0,0],[UW,0],[UW,UH],[0,UH]].forEach(([x,y],i)=>{const[u,v]=P[i];A.push([x,y,1,0,0,0,-u*x,-u*y]);B.push(u);A.push([0,0,0,x,y,1,-v*x,-v*y]);B.push(v);});
 for(let i=0;i<8;i++){let p=i;for(let r=i;r<8;r++)if(Math.abs(A[r][i])>Math.abs(A[p][i]))p=r;[A[i],A[p]]=[A[p],A[i]];[B[i],B[p]]=[B[p],B[i]];for(let r=0;r<8;r++)if(r!=i){const f=A[r][i]/A[i][i];for(let c=i;c<8;c++)A[r][c]-=f*A[i][c];B[r]-=f*B[i];}}return B.map((b,i)=>b/A[i][i]);}
const mp=(u,v)=>{const w=M[6]*u+M[7]*v+1;return[(M[0]*u+M[1]*v+M[2])/w,(M[3]*u+M[4]*v+M[5])/w];};
// ---------- lumiere blanche au bout du conduit + signature
const WH=mk(st,'<div class="F"></div>'),WG=mk(WH,'<div class="F"></div>'),WT=mk(WH,'<div class="F" style="color:#0D0F1B"></div>');
const wl=[['Rebond',28.5,700],['Motion',28.8,884]].map(([w,a,y])=>[mk(WT,`<div class="t" style="top:${y}px;font-family:Inter Display;font-size:190px;font-weight:600;color:#14151c;text-shadow:none;letter-spacing:-.05em">${w}</div>`),a]);
const wb=mk(WT,'<div class="L" style="width:92px;height:92px;border-radius:46px;background:radial-gradient(circle at 34% 28%,#a9b8ff,#3B5BFF 45%,#1c33c4)"></div>'),wsh=mk(WT,'<div class="L" style="width:120px;height:20px;border-radius:50%;background:#0d0f1b;filter:blur(9px)"></div>'),wt3=mk(WT,'<div class="t" style="top:1130px;font-family:Inter Display;font-size:52px;font-weight:500;color:#55575f;letter-spacing:-.015em;text-shadow:none">Votre pub, comme au cinéma.</div>');
const wu=mk(WT,'<div class="L" style="left:170px;top:1160px;width:740px;height:13px;border-radius:9px;transform-origin:0 50%;background:linear-gradient(90deg,#3B5BFF,#8fa3ff)"></div>');
const DE=[['<div class="L" style="width:120px;height:120px;border-radius:60px;background:radial-gradient(circle at 32% 26%,#fff,#9fd0ff 30%,#7a7cff 70%,#5a45d8)"></div>',110,330,28.6,0],['<div class="L" style="width:130px;height:130px;border-radius:34px;background:linear-gradient(150deg,#7f97ff,#2f49dc);box-shadow:0 26px 50px #3b5bff55"></div>',830,300,28.8,1],['<div class="L" style="width:170px;height:170px;border-radius:85px;background:radial-gradient(circle at 34% 28%,#dfe6ff,#8f9cff)"></div>',850,1560,29,2],
['<div class="p L" style="width:116px;height:116px;border-radius:58px;background:#fff;box-shadow:0 20px 50px #3b5bff44"><svg width="46" height="50" viewBox="0 0 12 13"><path d="M2 1.500L11 6.500L2 11.500z" fill="#2f49dc" stroke="#2f49dc" stroke-width="2" stroke-linejoin="round"/></svg></div>',130,1590,29.2,3]].map(([h,...q])=>{const e=mk(WT,h);if(h.includes('class="p'))e._d='flex';return[e,...q];});
function white(t){if(!show(WH,t>26.7))return;const g=sg(t,26.7,28.5),R=40+2300*g**5,o=0,a=t<28.5?`radial-gradient(circle ${R.toFixed(0)}px at 540px 957px,#fff 0,#fff ${(100*lp(.12,.8,g)).toFixed(0)}%,rgba(255,255,255,0) 100%)`:'#fff';
 WG.style.background=t<28.5?a:`radial-gradient(120% 70% at 50% 42%,#fff,#f1f0ed)`;WG.style.opacity=t<28.5?sg(t,26.7,27.1):1;WH.style.webkitMaskImage=o>0?`radial-gradient(circle at 540px 760px,transparent ${(o*o*1900).toFixed(0)}px,#000 ${(o*o*1900+160).toFixed(0)}px)`:'none';
 show(WT,t>=28.45);DE.forEach(([e,x,y,a,k])=>{show(e,false);return;const u=t-a;set(e,{x:x+16*Math.sin(t*1.7+k),y:y+20*Math.cos(t*1.4+k*2),r:12*Math.sin(t*1.1+k),s:u>0?spr(u,2.2,.5):0,op:u>0?1:0,bl:k==2?5:0});});
 show(wu,false);show(wb,false);show(wsh,false);wl.forEach(([e,a])=>{const u=t-a;set(e,{y:(1-o3(sg(u,0,.5)))*26,op:o3(sg(u,0,.5))});});

 const u=t-29.5;set(wt3,{y:(1-o3(sg(u,0,.5)))*20,op:o3(sg(u,0,.5))});}
// ---------- separation, etiquettes, etapes
const dv=mk(st,'<div class="L" style="width:6px;height:1920px;background:linear-gradient(#fff0,#fff 12%,#fff 88%,#fff0);box-shadow:0 0 34px 6px #5f78ff00"></div>');
const kn=mk(st,'<div class="g p" style="width:128px;height:128px;font-size:46px;letter-spacing:.1em">‹›</div>');
const lb=['Celui-ci ?','Celui-là ?'].map(x=>mk(st,`<div class="g p" style="width:330px;height:104px;font-size:48px;font-weight:700">${x}</div>`));
const CO=[].map(([n,t,x,y,px,py])=>{const w=n.length*31+90,ln=mk(st,`<svg class="F" viewBox="0 0 1080 1920"><path d="M${x} ${y}L${px+w/2} ${py+50}" stroke="#fff" stroke-width="4" pathLength="1" stroke-dasharray="1"/><circle cx="${x}" cy="${y}" r="13" fill="#fff"/><circle cx="${x}" cy="${y}" r="13" fill="none" stroke="#fff" stroke-width="4"/></svg>`);return{t,ln,p:mk(st,`<div class="g p" style="left:${px}px;top:${py}px;width:${w}px;height:100px;font-size:50px;background:#fff;backdrop-filter:none;color:#141b45;text-shadow:none;border:0;box-shadow:0 18px 50px rgba(6,10,40,.45);font-weight:700">${n}</div>`)};});
const NM=['Forme','Matière','Lumière','Caméra'],TS=[12,14,16,18],SW=226;
const seg=mk(st,`<div class="L" style="left:${540-SW*2-14}px;top:150px;width:${SW*4+28}px;height:118px"></div>`),barre=mk(seg,`<div class="g" style="inset:0;background:linear-gradient(180deg,rgba(255,255,255,.2),rgba(255,255,255,.1) 45%,rgba(255,255,255,.16))"></div>`),blob=mk(seg,`<div class="g" style="left:14px;top:9px;height:100px;width:${SW}px;background:linear-gradient(180deg,rgba(255,255,255,.4),rgba(255,255,255,.12) 42%,rgba(255,255,255,.12) 60%,rgba(255,255,255,.36));box-shadow:inset 0 0 22px rgba(255,255,255,.35),0 8px 26px rgba(0,0,0,.22)"></div>`),sl=NM.map((n,i)=>mk(seg,`<div class="p" style="position:absolute;left:${13+i*SW}px;top:0;width:${SW}px;height:116px;font-size:44px">${n}</div>`));
// ---------- un exemple concret a chaque etape : la carte sort de l'ecran, se transforme sur le temps, repart
const XW=900,XH=1100,XY=258,XA=.68,XZ=1.92,xo=mk(st,'<div class="F" style="background:#0c0d12"></div>'),xc=mk(st,`<div class="L" style="left:90px;top:${XY}px;width:${XW}px;height:${XH}px;border-radius:64px;overflow:hidden;background:#05070f;box-shadow:0 0 0 3px rgba(190,203,255,.75),0 0 90px rgba(59,91,255,.55),0 50px 120px rgba(0,0,0,.7)"></div>`);
st.insertBefore(xo,seg);st.insertBefore(xc,seg);const xk=mk(xc,`<canvas width="1200" height="1467" style="width:${XW}px;height:${XH}px"></canvas>`),xx=xk.getContext('2d');xx.scale(4/3,1467/1100);xx.imageSmoothingQuality='high';
const XL=[[['Lignes',0],['Volume',.52]],[['Sans matière',0],['Avec matière',.52]],[['Dans le noir',0],['1 lampe',.32],['2 lampes',.57],['3 lampes',.82]],[['Plan fixe',0],['En mouvement',.32]]].map(l=>l.map(([w,a])=>[mk(xc,`<div class="g p" style="left:36px;top:36px;height:104px;padding:0 44px;font-size:50px;font-weight:700;transform-origin:0 50%">${w}</div>`),a]));XL.flat().forEach(q=>q[0]._d='flex');
const xb=mk(xc,`<svg class="L" width="${XW}" height="${XH}" viewBox="0 0 900 1100" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round"><path d="M60 250V190H120M780 190H840V250M840 980V1040H780M120 1040H60V980"/></svg>`);
const xi=(d,k)=>ld(`B/${window.EXDIR||'F2/e'}/${d}/${String(k).padStart(4,'0')}.jpg`);
async function exemple(t,tf){const i=t>=12&&t<20.2?Math.min(3,Math.floor((t-12)/2)):-1,u=i<0?-1:t-TS[i]-XA,L=XZ-XA;const on=i>=0&&u>0&&u<(i==3?L+.05:L);if(!on){show(xo,false);show(xc,false);return;}
 const z=i==3?sg(u,L-.18,L+.05):sg(u,L-.14,L),n=Math.max(0,Math.min(i==3?35:31,Math.round((tf-TS[i]-XA)*24))),P=[['fil','forme'],['forme','matiere'],['beau','beau'],['beau','beau']][i],k=i*100+n;
 set(xo,{op:cl(u*8)*(1-z)});const e=spr(u,1.9,.62);
 set(xc,i==3?{y:lp(0,-60,i2(z)),s:lp(.2+.8*e,.3,i3(z)),op:cl(u*14)*(1-sg(z,.55,1))}:{y:(1-e)*120-160*i2(z),s:(.22+.78*e)*(1-.1*z)*(1+.010*bump(t)),ry:(1-e)*-26,op:cl(u*14)*(1-i2(z)),bl:z*10});
 const w=i<2?io3(sg(u,.30,.62)):0,y=XH*(1-w);xx.clearRect(0,0,XW,XH);xx.drawImage(await xi(w>=1?P[1]:P[0],k),0,0,XW,XH);
 if(w>0&&w<1){xx.save();xx.beginPath();xx.rect(0,y,XW,XH-y);xx.clip();xx.drawImage(await xi(P[1],k),0,0,XW,XH);xx.restore();const g=xx.createLinearGradient(0,y-46,0,y+46);g.addColorStop(0,'#6f86ff00');g.addColorStop(.5,'#dfe5ff');g.addColorStop(1,'#6f86ff00');xx.fillStyle=g;xx.fillRect(0,y-46,XW,92);}
 if(i==2)for(const a of[.32,.57,.82]){const f=u>=a?.16*Math.exp(-14*(u-a)):0;if(f>.004){xx.fillStyle=`rgba(255,236,210,${f})`;xx.fillRect(0,0,XW,XH);}}
 XL.forEach((l,j)=>l.forEach(([d,a],q)=>{const v=u-a,nx=l[q+1]?l[q+1][1]:9;set(d,{s:j==i&&v>=0&&u<nx?(q?.72+.28*spr(v+.02,2.8,.5):1):1,op:j==i&&v>=0&&u<nx?1:0});}));
 set(xb,{op:i==3?.9:0});}
const EV=[['forme','Trop parfait : ça sonne faux.','Des bords irréguliers, comme un vrai.'],['matiere','Une seule couleur : on dirait du chocolat.','Du grain, du gras, du grillé.'],['lumiere','Un flash de face : tout est plat.','Une lumière de côté : le relief ressort.'],['camera','Tout est net : l’œil se perd.','Fond flou : on ne voit que le produit.']];
const CW=900,CH=536,CY=[312,884],GO=[.62,1.75],FI=3.86,ico=k=>`<svg width="44" height="44" viewBox="0 0 44 44" style="margin-right:16px"><circle cx="22" cy="22" r="21" fill="${k?'#3ecf7a':'#ff5d4d'}"/><path d="${k?'M12.500 23L19.500 29.500L31.500 15.500':'M15 15L29 29M29 15L15 29'}" stroke="#fff" stroke-width="4.500" stroke-linecap="round" stroke-linejoin="round" fill="none"/></svg>`;
const CP=[0,1].map(k=>{const e=mk(st,`<div class="L" style="left:90px;top:${CY[k]}px;width:${CW}px;height:${CH}px;border-radius:44px;overflow:hidden;background:#0a0b10;box-shadow:0 24px 70px rgba(0,0,0,.45)"></div>`),c=mk(e,`<canvas width="1440" height="858" style="width:100%;height:100%"></canvas>`),x=c.getContext('2d');x.imageSmoothingQuality='high';mk(e,'<div class="L" style="top:auto;bottom:0;width:100%;height:230px;background:linear-gradient(transparent,rgba(0,0,0,.72))"></div>');
 const g=mk(e,`<div class="g p" style="left:28px;top:28px;height:92px;padding:0 40px 0 26px;font-size:42px;font-weight:600">${ico(k)}${k?'À faire':'À éviter'}</div>`),tx=EV.map(v=>mk(e,`<div class="L" style="left:40px;top:auto;bottom:34px;width:830px;font-size:45px;font-weight:600;letter-spacing:-.02em;line-height:1.15;text-shadow:0 1px 10px rgba(0,0,0,.6)">${v[1+k]}</div>`)),vo=mk(e,'<div class="L" style="width:100%;height:100%;background:#06070b"></div>');mk(e,'<div class="L" style="width:100%;height:100%;border-radius:44px;box-shadow:inset 0 0 0 2px rgba(255,255,255,.2)"></div>');g._d='flex';st.insertBefore(e,seg);return{e,x,g,tx,vo};});
// duree de chaque vue en images (24 par seconde) ; une seule image = plan fixe
const NV={forme0:85,forme1:85,matiere0:85,matiere1:85,lumiere0:85,lumiere1:85,camera0:1,camera1:85};
// ---------- decor : petites formes tirees du burger, a plat, tres legeres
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
  const d=EV[i][0]+k,n=NV[d]||1,f=Math.max(0,Math.min(n-1,Math.round((vi-GO[0])*24)));c.x.drawImage(await ld(`B/${window.EXDIR||'F2/x'}/${d}/${String(f).padStart(4,'0')}.jpg`),lp(0,ox,cl((zi-1)/.04)),lp(0,oy,cl((zi-1)/.04)),W,H);}}
const cta=mk(st,'<div class="p" style="position:absolute;left:0;top:1270px;width:1080px;height:120px;gap:28px;font-size:50px;font-weight:500;color:#14151c;text-shadow:none">Écrivez-moi<div class="p" style="height:108px;padding:0 44px;border-radius:60px;font-size:50px;color:#fff;background:#14151c;text-shadow:none">@rebondmotion</div></div>');
const PD=['parfum','basket','bague','sac','lunettes','casque'],PC=['#ff9a3c','#a6ff3c','#5a7dff','#ff5a8a','#ffb03c','#3cc8ff'];
const SH=mk(st,'<div class="L" style="top:1080px;width:1080px;height:840px;background:linear-gradient(transparent,rgba(3,4,12,.72) 45%,rgba(3,4,12,.8))"></div>');
const NT=[[3.4,4.32,1440,106,[['Entre',3.4],['les',3.5],['tomates,',3.6]]],[4.36,5.5,1440,106,[['à',4.36],['travers',4.42],["l’oignon,",4.56]]],[5.75,7.6,1440,106,[['autour',5.75],['de',5.9],['la',6],['salade.',6.1]]],[9,9.5,1330,170,[['En',9],['fait…',9.12]]],[9.5,11,1330,190,[['tout',9.5],['est',9.66]],[['en',9.84],['3D.',10]]]];
const KT=.88,TX=[[-.3,1.9,250,150,[['Ce',-.3],['burger',-.3]],[["n’existe",.46],['pas.',.96]]],
[7.5,8.95,1440,118,[['Lequel',7.5],['est',7.75],['vrai',8],['?',8.25]]],
[9,9.95,790,270,[['Aucun.',9]]],
...NT,
[10.5,11.95,250,118,[['Vous',10.42],['étiez',10.5]],[['sur',10.76],['un',10.96],['écran.',11.1]]],
[20,20.98,250,130,[['Maintenant,',19.98]],[['à',20.5],['vous.',20.62]]],
[21.5,23.98,1440,118,[['Quel',21.5],['que',21.64],['soit',21.76]],[['votre',21.92],['produit.',22.1]]],
[24.42,25.42,1400,122,[['Votre',24.42],['décor.',24.66]]],[25.5,26.45,1400,122,[['Votre',25.5],['ambiance.',25.76]]],[26.5,27.6,1400,122,[['Votre',26.55],['histoire.',26.77]]]].filter(x=>x[3]).map((T0,id)=>{const [a,z,y,s,...L]=T0,neuf=NT.includes(T0);
 const e=mk(st,`<div class="t" style="top:${y}px;font-size:${(s*KT).toFixed(1)}px"><svg width="0" height="0" style="position:absolute"><filter id="mb${id}" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="0 0"/></filter></svg>${L.map(l=>`<div class="ln" style="position:relative;display:block"><div style="display:inline-block;position:relative;white-space:pre">${l.map(w=>`<span>${w[0]}</span>`).join(' ')}</div></div>`).join('')}</div>`);
 const gb=e.querySelector('feGaussianBlur'),R=[...e.querySelectorAll('.ln')].map((d,li)=>({b:d.firstChild,S:[...d.querySelectorAll('span')],q:L[li],last:li==L.length-1}));
 const K=R[R.length-1],key=K.S[K.q.length-1].textContent=='?'?K.S[K.q.length-2]:K.S[K.q.length-1],kt=K.q[K.S.indexOf(key)][1];
 key.style.color=s>200?'#fff8ec':'#ffc56b';
 return(t,tn)=>{if(neuf)t=tn;else if(tn>2.7&&tn<11){show(e,false);return;}if(!show(e,t>a-.02&&t<z))return;e.style.opacity=1-sg(t,z-.18,z);
  R.forEach(l=>l.S.forEach((n,k)=>{const u=o3(sg(t,l.q[k][1],l.q[k][1]+.42));n.style.opacity=u;n.style.transform=`translateY(${((1-u)*20).toFixed(1)}px)`;}));};});
let PT=null;const full=i=>cx.drawImage(i,0,0,1080,1920),clip=(x,y,w,h,f)=>{cx.save();cx.beginPath();cx.rect(x,y,w,h);cx.clip();f();cx.restore();};
const line=y=>{if(y<=0||y>=1920)return;cx.fillStyle='rgba(255,255,255,.8)';cx.fillRect(0,y-1.5,1080,3);return;const g=cx.createLinearGradient(0,y-60,0,y+60);g.addColorStop(0,'#6f86ff00');g.addColorStop(.5,'#cdd6ff');g.addColorStop(1,'#6f86ff00');cx.fillStyle=g;cx.fillRect(0,y-60,1080,120);};
const wy=(t,a,d=.38)=>1920*(1-io3(sg(t,a,a+d)));
const CK=[[10,674.2,447,0,540,960],[10.85,816,480,1,540,940],[11.9,816,480,1.08,540,930],[12.35,680,440,2.6,540,790],[13.9,680,430,3.05,540,790],[14.35,690,450,2.85,540,790],[15.9,690,440,3.1,540,790],[16.35,1005,480,1.84,540,790],[17.9,995,480,1.95,540,790],[18.35,700,640,3.5,540,790],[18.9,740,560,3.5,540,790],[19.85,745,270,3.3,540,790],[20.4,816,480,1.02,540,940],[20.95,816,480,1.1,540,940],[21.4,674,457,2.3,540,800],[23.9,674,457,3.1,540,800],[24.35,674,457.5,0,540,960]];
const old=x=>x<2.75?x:x<9?2.75:x<11?lp(2.75,6,(x-9)/2):x-5,VD=window.VOLDIR||'v';
// 45 s : chaque etape dure 4 s au lieu de 2 ; l'ecran Blender ralentit derriere les cartes
const vieux=T=>{if(T<17)return T;if(T>=33)return T-8;const i=Math.floor((T-17)/4),v=T-17-4*i;return 17+2*i+(v<.7?v:.7+(v-.7)*1.3/3.3);};
let GS=0;window.seek=async(T,Tf)=>{GT=Tf??T;GS=T;return seek7(vieux(T),vieux(GT));};
const seek7=async(tn,tf)=>{const t=old(tn),tfn=tf??tn;TF=old(tfn);const vol=tfn>=2.75-1e-6&&tfn<9-1e-6;
 if(!M){const k=await(await fetch('B/pc/coins.json')).json();M=homo(k.map(([a,b])=>[a*1080,b*1920]));const[m0,m1,m2,m3,m4,m5,m6,m7]=M;ui.style.transform=`matrix3d(${m0},${m3},0,${m6},${m1},${m4},0,${m7},0,0,1,0,${m2},${m5},0,1)`;await ld('B/pc/bureau.jpg');}
 const RC=t<21?RA:RB,VX=RC[0],VY=RC[1],VW=RC[2],VH=RC[3],VC=VX+VW/2,VM=VY+VH/2;Object.assign(cv.style,{left:VX+'px',top:VY+'px',width:VW+'px',height:VH+'px'});cv.style.display=t<12||t>=20?'block':'none';if(t>=10&&t<24.4)await blender(TF);const Zf=1080/(mp(VX+VW,VM)[0]-mp(VX,VM)[0]);
 // --- image du film
 const s=t+.35;
 if(vol)full(await ld(`B/${VD=='v'?'F2/v':VD}/${String(Math.max(0,Math.min(149,Math.round((tfn-2.75)*24)))).padStart(4,'0')}.jpg`));else if(t<12.4)full(await ff('a',0,288));
 const dx=kf(t,[[6,0],[6.4,560,o5],[7,560],[7.3,800,o5],[7.5,800],[7.85,300,o5],[8,300],[8.4,700,o5],[8.5,700],[8.9,540,o5],[9,540],[9.12,-20,i2]]);
 if(t>6&&t<9.12){const f=await ff('fil',144,219);clip(0,0,dx,1920,()=>full(f));}
 if(t>=20&&t<21.3){const f=await ld('B/F2/a/0480.jpg'),y=wy(t,20);clip(0,y,1080,1920,()=>{cx.filter=`blur(${lp(0,30,sg(t,20.3,20.9))}px)`;cx.drawImage(f,-60,-106,1200,2132);cx.filter='none';});line(y);}
 for(let i=0;i<6;i++){const a=21+i*Q;if(t>=a&&t<a+Q+.3){const f=await ld(`B/prod/${PD[i]}.jpg`),y=wy(t,a,.2),z=1.16-.13*o3(sg(t,a,a+.6));clip(0,y,1080,1920,()=>{cx.save();cx.translate(540,960);cx.scale(z,z);cx.rotate(.03*(1-o3(sg(t,a,a+.4)))*(i%2?1:-1));cx.drawImage(f,-540,-960,1080,1920);cx.restore();});line(y);}}
 if(t>=24){const f=await cimg(),y=wy(t,24,.25);clip(0,y,1080,1920,()=>full(f));line(y);}
 // --- camera
 const inR=t>10&&t<24.35;show(RM,inR);
 if(inR){const g=j=>kf(t,CK.map(k=>[k[0],j==3&&!k[3]?Zf:k[j]]));let Z=Math.exp(kf(t,CK.map(k=>[k[0],Math.log(k[3]||Zf)])));const[a,b]=mp(g(1),g(2));RM.style.transform=`translate(${(g(4)-a*Z).toFixed(2)}px,${(g(5)-b*Z).toFixed(2)}px) scale(${Z.toFixed(5)})`;
  const cp=[[11.6,900,700],[12,650,590],[12.5,640,470],[13,650,360],[13.5,690,270],[14,700,330],[14.5,690,300],[15,680,230],[15.5,690,170],[16,1420,560],[16.5,1450,590],[17,1430,540],[17.5,1460,600],[18,1200,760],[20,816,480]];const ci=j=>{let k=cp.findIndex(p=>p[0]>t+.0);if(k<0)return cp[cp.length-1][j];if(!k)return cp[0][j];return lp(cp[k-1][j],cp[k][j],io3(sg(t,cp[k][0]-.3,cp[k][0])));};
  cur.style.transform=`translate(${ci(1)}px,${ci(2)}px)`;cur.style.display=t<18.1?'block':'none';const cc=(t%Q);cur.children[0].style.opacity=t>=12&&t<18?1-sg(cc,0,.28):0;cur.children[0].style.transform=`scale(${.3+1.2*o3(sg(cc,0,.28))})`;
  const pk=Math.floor((t-21)/Q);tint.style.background=t>=21&&t<24.1?PC[Math.min(5,pk)]:'transparent';tint.style.opacity=t>=21?.34:0;}
 // --- plein cadre
 const fo=t<=10?1:t<10.5?1-sg(t,10,10.12):sg(t,24.27,24.35);if(show(fc,fo>.003)){fx.drawImage(cv,0,0,1080,1920);fc.style.opacity=fo;const hit=[1,...(vol?[]:[4,4.5,5,5.5]),11,12,12.5,13,13.5,14,29.5,30,30.5,31,31.5,32,32.5,33,9.5,10,99].reduce((m,h)=>tn>=h&&(h>9||tn<2.75)?Math.max(m,Math.exp(-9*(tn-h))):m,0);const sk=t<2?Math.exp(-5*Math.abs(t-1.02))*(t>1):0;fc.style.transform=`translate(${(0*sk*Math.sin(t*90)).toFixed(1)}px,${(0*sk*Math.cos(t*77)).toFixed(1)}px) scale(${(1.012+.008*hit).toFixed(4)})`;}
 const fl=[[1,.45],[6,.3],[9,.75],[13,.12],[16,.3],[24.02,.4],[99,.15]].reduce((m,[h,a])=>t>=h?Math.max(m,a*Math.exp(-11*(t-h))):m,0);flash.style.display='none';
 // --- habillage
 CO.forEach((c,i)=>{const u=t-c.t,op=u>0?1-sg(t,5.4,5.5):0;c.ln.style.display=c.p.style.display=op?'block':'none';if(!op)return;c.p.style.display='flex';c.ln.style.opacity=op;c.ln.children[0].style.strokeDashoffset=1-o3(sg(u,0,.18));c.ln.children[2].setAttribute('r',13+50*((u*1.6)%1));c.ln.children[2].style.opacity=1-((u*1.6)%1);c.p.style.opacity=op;c.p.style.transform=`scale(${spr(u-.06,2.8,.5)})`;});
 const so=t>6&&t<9.1?1:0;kn._d='flex';set(dv,{x:dx-3,op:so});set(kn,{x:dx-64,y:896,op:so,s:1});
 lb.forEach((e,i)=>{e._d='flex';const a=[6.5,7][i],u=t-a;set(e,{x:i?Math.min(720,dx+36):Math.max(30,dx-366),y:i?300:430,s:1,op:t<9?o3(sg(u,0,.35)):0});});
 set(seg,{y:(1-o3(sg(t,11.8,12.2)))*-40,op:t>11.8?o3(sg(t,11.8,12.2))*(1-sg(t,19.8,19.98)):0});let p=0,sp=0;for(let i=1;i<4;i++){const a=sg(t,TS[i]-.06,TS[i]+.3);p+=io3(sg(t,TS[i]-.1,TS[i]+.25));sp+=Math.sin(a*Math.PI);}
 blob.style.transform=`translateX(${p*SW}px) scale(1)`;sl.forEach((e,i)=>e.style.opacity=lp(.9,1,cl(1-Math.abs(p-i))));
 cta._d='flex';const cu=t-30.5;set(cta,{y:(1-o3(sg(cu,0,.5)))*20,op:o3(sg(cu,0,.5))});
 SH.style.opacity=Math.max(sg(tn,3.6,3.8)*(1-sg(tn,7.6,7.8))*.6,sg(tn,8.9,9)*(1-sg(tn,10.95,11.05)),sg(t,7.4,7.5)*(1-sg(t,8.95,9)),sg(t,26.45,26.6)*(1-sg(t,27.45,27.6)));
 show(xc,false);if(!vol)await compare(GS,GT);else{show(xo,false);show(xc,false);show(xd,false);}
 TX.forEach(f=>f(t,tn));white(t);st.appendChild(cta);
};
Promise.all(['700 40px "Inter Display"','600 40px "Inter Display"','40px "Burger"'].map(f=>document.fonts.load(f))).then(async()=>{for(const [e,o] of [[barre,{}],[blob,{amp:46,bz:44,flou:.4,lum:1.08,plus:.02}],[kn,{amp:80,bz:58}],...lb.map(e=>[e,{}]),...CP.map(c=>[c.g,{lum:.95,plus:0,flou:1.2}])]){const[w,h]=mesure(e);lentille(e,w,h,o);}await new Promise(r=>setTimeout(r,900));window.ready=true;});
