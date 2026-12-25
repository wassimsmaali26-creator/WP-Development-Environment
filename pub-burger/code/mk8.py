# version sobre + « a eviter / a faire » : part de s7.js
import re,sys
T=sys.argv[1] if len(sys.argv)>1 else 'young'
h=open('index7.html').read().replace('caprasimo.ttf',T+'.ttf').replace('s7.js','s8.js')
h=h.replace('text-shadow:0 6px 40px rgba(20,8,0,.6),0 3px 10px rgba(20,8,0,.4)}','text-shadow:0 2px 24px rgba(0,0,0,.55)}').replace('color:#fff3df;','color:#fff8ec;')
open('index8.html','w').write(h)
s=open('s7.js').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:80],s.count(a));s=s.replace(a,b)
def E(a,z,b):
    # remplace de a (inclus) a z (inclus)
    global s
    i=s.index(a);j=s.index(z,i)+len(z);s=s[:i]+b+s[j:]
R("const END=37;","const END=45;let GT=0;")
# --- textes : fixes, un simple fondu mot par mot
E(" key.innerHTML=`<em","dot.style.opacity=g>0?1-sg(t,kt+.8,kt+1.1):0;};});",""" key.style.color=s>200?'#fff8ec':'#ffc56b';
 return(t,tn)=>{if(neuf)t=tn;else if(tn>2.7&&tn<11){show(e,false);return;}if(!show(e,t>a-.02&&t<z))return;e.style.opacity=1-sg(t,z-.18,z);
  R.forEach(l=>l.S.forEach((n,k)=>{const u=o3(sg(t,l.q[k][1],l.q[k][1]+.42));n.style.opacity=u;n.style.transform=`translateY(${((1-u)*20).toFixed(1)}px)`;}));};});""")
R("const KT=.94","const KT=.88")
# --- plus de flash, de secousse ni de battement
R("flash.style.opacity=fl;flash.style.display=fl>.004?'block':'none';","flash.style.display='none';")
R("(1.012+.03*hit)","(1.012+.008*hit)");R("(16*sk*Math","(0*sk*Math",2)
R("Z*=1+.014*bump(t)*(Z<4);","")
R("tint.style.opacity=t>=21?.55+.45*bump(t):0","tint.style.opacity=t>=21?.34:0")
R("#5f78ff\"></div>');\nconst kn","#5f78ff00\"></div>');\nconst kn")
R("s:spr(t-6.05)*(1+.12*bump(t))","s:1")
R("s:u>0?spr(u,2.8,.5):0,op:u>0&&t<9?1:0});});","s:1,op:t<9?o3(sg(u,0,.35)):0});});")
R("const line=y=>{if(y<=0||y>=1920)return;const g=cx.createLinearGradient(0,y-60,0,y+60);","const line=y=>{if(y<=0||y>=1920)return;cx.fillStyle='rgba(255,255,255,.8)';cx.fillRect(0,y-1.5,1080,3);return;const g=cx.createLinearGradient(0,y-60,0,y+60);")
# --- barre des etapes en haut, verre clair sans lueur
R("top:1400px;width:${SW*4+28}px;height:118px","top:150px;width:${SW*4+28}px;height:118px")
E("fond=mk(seg,","filter:blur(14px)\"></div>`),","")
R(" lueur.style.transform=`translateX(${p*SW}px)`;"," ")
R("linear-gradient(180deg,rgba(226,234,255,.27),rgba(206,218,255,.1) 45%,rgba(226,234,255,.2))","linear-gradient(180deg,rgba(255,255,255,.2),rgba(255,255,255,.1) 45%,rgba(255,255,255,.16))")
R("p+=spr(t-TS[i]+.06,2.3,.6);","p+=io3(sg(t,TS[i]-.1,TS[i]+.25));")
R("scale(${1+.28*sp},${1-.16*sp})","scale(1)")
R("set(seg,{y:(1-spr(t-11.9,2,.62))*200,op:t>11.9?1-sg(t,19.85,20):0});","set(seg,{y:(1-o3(sg(t,11.8,12.2)))*-40,op:t>11.8?o3(sg(t,11.8,12.2))*(1-sg(t,19.8,19.98)):0});")
# --- signature : blanc uni, deux mots, un bouton
R("DE.forEach(([e,x,y,a,k])=>{","DE.forEach(([e,x,y,a,k])=>{show(e,false);return;")
E(" {const g=o5(sg(t,29.16,29.55));","wl.forEach("," show(wu,false);show(wb,false);show(wsh,false);wl.forEach(")
E("set(e,{y:(1-o5(sg(u,0,.3)))*90","*18});});","set(e,{y:(1-o3(sg(u,0,.5)))*26,op:o3(sg(u,0,.5))});});")
E(" const q=Math.min(5,(t-28.5)/.5)","s:1-.4*h});","")
R("const u=t-29.5;set(wt3,{y:(1-o5(sg(u,0,.3)))*50,op:cl(u*7)});","const u=t-29.5;set(wt3,{y:(1-o3(sg(u,0,.5)))*20,op:o3(sg(u,0,.5))});")
E("`radial-gradient(60% 34% at","#dfe6ff,transparent),#fff`","`radial-gradient(120% 70% at 50% 42%,#fff,#f1f0ed)`")
R("font-size:226px;color:#121a4a;text-shadow:none;letter-spacing:-.03em","font-family:Inter Display;font-size:190px;font-weight:600;color:#14151c;text-shadow:none;letter-spacing:-.05em")
R("['Rebond',28.5,690],['Motion',29,890]","['Rebond',28.5,700],['Motion',28.8,884]")
R("top:1240px;font-size:60px;color:#121a4a;letter-spacing:0;text-shadow:none","top:1130px;font-family:Inter Display;font-size:52px;font-weight:500;color:#55575f;letter-spacing:-.015em;text-shadow:none")
E("const cta=mk(st,","@rebondmotion</div></div>');","const cta=mk(st,'<div class=\"p\" style=\"position:absolute;left:0;top:1270px;width:1080px;height:120px;gap:28px;font-size:50px;font-weight:500;color:#14151c;text-shadow:none\">Écrivez-moi<div class=\"p\" style=\"height:108px;padding:0 44px;border-radius:60px;font-size:50px;color:#fff;background:#14151c;text-shadow:none\">@rebondmotion</div></div>');")
R("set(cta,{s:cu>0?spr(cu,2,.5)*(1+.02*bump(t)):0,op:cu>0?1:0});","set(cta,{y:(1-o3(sg(cu,0,.5)))*20,op:o3(sg(cu,0,.5))});")
# --- a eviter / a faire
R("if(!vol)await exemple(t,TF);","show(xc,false);if(!vol)await compare(GT);")
R('background:rgba(5,8,22,.5);backdrop-filter:blur(9px)','background:#0c0d12')
R("const cta=mk(st,","""const EV=[['forme','Trop parfait : ça sonne faux.','Des bords irréguliers, comme un vrai.'],['matiere','Une seule couleur : on dirait du chocolat.','Du grain, du gras, du grillé.'],['lumiere','Un flash de face : tout est plat.','Une lumière de côté : le relief ressort.'],['camera','Tout est net : l’œil se perd.','Fond flou : on ne voit que le produit.']];
const CW=900,CH=536,CY=[312,884],GO=[.62,1.75],FI=3.86,ico=k=>`<svg width="44" height="44" viewBox="0 0 44 44" style="margin-right:16px"><circle cx="22" cy="22" r="21" fill="${k?'#3ecf7a':'#ff5d4d'}"/><path d="${k?'M12.500 23L19.500 29.500L31.500 15.500':'M15 15L29 29M29 15L15 29'}" stroke="#fff" stroke-width="4.500" stroke-linecap="round" stroke-linejoin="round" fill="none"/></svg>`;
const CP=[0,1].map(k=>{const e=mk(st,`<div class="L" style="left:90px;top:${CY[k]}px;width:${CW}px;height:${CH}px;border-radius:44px;overflow:hidden;background:#0a0b10;box-shadow:0 24px 70px rgba(0,0,0,.45)"></div>`),c=mk(e,`<canvas width="1200" height="715" style="width:${CW}px;height:${CH}px"></canvas>`),x=c.getContext('2d');x.imageSmoothingQuality='high';mk(e,'<div class="L" style="top:auto;bottom:0;width:100%;height:230px;background:linear-gradient(transparent,rgba(0,0,0,.72))"></div>');
 const g=mk(e,`<div class="g p" style="left:28px;top:28px;height:92px;padding:0 40px 0 26px;font-size:42px;font-weight:600">${ico(k)}${k?'À faire':'À éviter'}</div>`),tx=EV.map(v=>mk(e,`<div class="L" style="left:40px;top:auto;bottom:34px;width:830px;font-size:45px;font-weight:600;letter-spacing:-.02em;line-height:1.15;text-shadow:0 1px 10px rgba(0,0,0,.6)">${v[1+k]}</div>`)),vo=mk(e,'<div class="L" style="width:100%;height:100%;background:#06070b"></div>');mk(e,'<div class="L" style="width:100%;height:100%;border-radius:44px;box-shadow:inset 0 0 0 2px rgba(255,255,255,.2)"></div>');g._d='flex';st.insertBefore(e,seg);return{e,x,g,tx,vo};});
// duree de chaque vue en images (24 par seconde) ; une seule image = plan fixe
const NV={forme0:85,forme1:85,matiere0:85,matiere1:85,lumiere0:85,lumiere1:85,camera0:1,camera1:85};
async function compare(T){const i=T>=17&&T<33?Math.floor((T-17)/4):-1,v=i<0?-1:T-17-4*i,on=v>GO[0]&&v<4-1e-3;show(xo,false);if(!on){CP.forEach(c=>show(c.e,false));return;}
 const s=1-sg(v,FI,3.99);set(xo,{op:.96*o3(sg(v,GO[0]-.1,GO[0]+.3))*s});
 for(const k of[0,1]){const c=CP[k],u=v-GO[k],a=o3(sg(u,0,.45));set(c.e,{y:(1-a)*46,op:a*s});if(u<=0)continue;c.tx.forEach((d,j)=>show(d,j==i));c.vo.style.opacity=k?0:.42*sg(v,GO[1],GO[1]+.4);
  const d=EV[i][0]+k,n=NV[d]||1,f=Math.max(0,Math.min(n-1,Math.round((v-GO[0])*24)));c.x.drawImage(await ld(`B/${window.EXDIR||'F2/x'}/${d}/${String(f).padStart(4,'0')}.jpg`),0,0,1200,715);}}
const cta=mk(st,""")
R("...XL.flat().map(q=>[q[0],{lum:.9,plus:0,flou:1.4}])","...CP.map(c=>[c.g,{lum:.95,plus:0,flou:1.2}])")
R("window.seek=async(tn,tf)=>{","""// 45 s : chaque etape dure 4 s au lieu de 2 ; l'ecran Blender ralentit derriere les cartes
const vieux=T=>{if(T<17)return T;if(T>=33)return T-8;const i=Math.floor((T-17)/4),v=T-17-4*i;return 17+2*i+(v<.7?v:.7+(v-.7)*1.3/3.3);};
window.seek=async(T,Tf)=>{GT=Tf??T;return seek7(vieux(T),vieux(GT));};
const seek7=async(tn,tf)=>{""")
open('s8.js','w').write(s)
