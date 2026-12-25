import re
h=open('index6.html').read()
h=h.replace('<style>','<style>\n@font-face{font-family:"Burger";src:url(B/caprasimo.ttf)}',1).replace('s6.js','s7.js')
h=h.replace('font-weight:700;letter-spacing:-.04em;line-height:1.04;text-shadow:0 6px 40px rgba(0,0,0,.6),0 2px 8px rgba(0,0,0,.35)}','font-family:"Burger";font-weight:400;letter-spacing:-.018em;line-height:1.04;color:#fff3df;text-shadow:0 6px 40px rgba(20,8,0,.6),0 3px 10px rgba(20,8,0,.4)}')
g=re.search(r'\.g\{.*?\}\n',h).group(0)
h=h.replace(g,'''.g{position:absolute;border-radius:200px;background:linear-gradient(180deg,rgba(255,255,255,.17),rgba(255,255,255,.05) 40%,rgba(255,255,255,.04) 62%,rgba(255,255,255,.12));box-shadow:inset 0 12px 20px -10px rgba(255,255,255,.45),inset 0 -10px 18px -12px rgba(255,255,255,.35),0 16px 44px rgba(0,0,0,.26)}
.g::after{content:"";position:absolute;inset:0;border-radius:inherit;padding:2.5px;background:linear-gradient(168deg,#fff 4%,rgba(255,255,255,.75) 22%,rgba(255,255,255,.22) 48%,rgba(255,255,255,.3) 62%,rgba(255,255,255,.95) 96%);-webkit-mask:linear-gradient(#000 0 0) content-box exclude,linear-gradient(#000 0 0);mask:linear-gradient(#000 0 0) content-box exclude,linear-gradient(#000 0 0)}
''')
open('index7.html','w').write(h)
s=open('s6.js').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a));s=s.replace(a,b)
R("// ---------- le bureau et son PC","""// ---------- verre liquide : tout passe au travers, l'image se courbe seulement sur le bord
const DF=mk(document.body,'<svg width="0" height="0" style="position:absolute"></svg>');let VN=0;
function lentille(e,w,h,o={}){const{r=h/2,bz=h*.42,amp=h*.62,flou=.8,sat=1.25,lum=1.12,plus=.03}=o,c=document.createElement('canvas');c.width=w=Math.round(w);c.height=h=Math.round(h);const x=c.getContext('2d'),d=x.createImageData(w,h);
 for(let j=0;j<h;j++)for(let i=0;i<w;i++){const px=i+.5-w/2,py=j+.5-h/2,qx=Math.abs(px)-(w/2-r),qy=Math.abs(py)-(h/2-r);let D,nx=0,ny=0;if(qx>0&&qy>0){const l=Math.hypot(qx,qy)||1;D=r-l;nx=Math.sign(px)*qx/l;ny=Math.sign(py)*qy/l;}else if(qx>qy){D=r-qx;nx=Math.sign(px);}else{D=r-qy;ny=Math.sign(py);}
  const u=cl(1-D/bz),m=1-Math.sqrt(1-u*u),k=(j*w+i)*4;d.data[k]=128-nx*m*127;d.data[k+1]=128-ny*m*127;d.data[k+2]=128;d.data[k+3]=255;}
 x.putImageData(d,0,0);const id='vl'+VN++,dm=(k,q,m)=>`<feDisplacementMap in="b" in2="m" scale="${(amp*k).toFixed(1)}" xChannelSelector="R" yChannelSelector="G"/><feColorMatrix type="matrix" values="${m}" result="${q}"/>`;
 DF.insertAdjacentHTML('beforeend',`<filter id="${id}" filterUnits="userSpaceOnUse" primitiveUnits="userSpaceOnUse" x="0" y="0" width="${w}" height="${h}" color-interpolation-filters="sRGB"><feImage href="${c.toDataURL()}" x="0" y="0" width="${w}" height="${h}" preserveAspectRatio="none" result="m"/><feGaussianBlur in="SourceGraphic" stdDeviation="${flou}" result="b"/>${dm(1.10,'cr','1 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1 0')}${dm(1,'cg','0 0 0 0 0 0 1 0 0 0 0 0 0 0 0 0 0 0 1 0')}${dm(.90,'cb','0 0 0 0 0 0 0 0 0 0 0 0 1 0 0 0 0 0 1 0')}<feBlend in="cr" in2="cg" mode="screen" result="q"/><feBlend in="q" in2="cb" mode="screen"/><feColorMatrix type="saturate" values="${sat}"/><feComponentTransfer><feFuncR type="linear" slope="${lum}" intercept="${plus}"/><feFuncG type="linear" slope="${lum}" intercept="${plus}"/><feFuncB type="linear" slope="${lum}" intercept="${plus}"/></feComponentTransfer></filter>`);
 e.style.backdropFilter=`url(#${id})`;}
const mesure=e=>{const d=[];for(let p=e;p&&p!==document.body;p=p.parentElement)if(getComputedStyle(p).display=='none'){d.push([p,p.style.display]);p.style.display=p._d||'block';}const r=[e.offsetWidth,e.offsetHeight];d.forEach(([p,v])=>p.style.display=v);return r;};
// ---------- le bureau et son PC""")
# etiquettes et etapes en verre clair
R("""font-size:48px;background:#fff;backdrop-filter:none;color:#141b45;text-shadow:none;border:0;box-shadow:0 18px 50px rgba(6,10,40,.45);font-weight:700">${x}</div>`));""","""font-size:48px;font-weight:700">${x}</div>`));""")
R("""const seg=mk(st,`<div class="g" style="left:${540-SW*2-14}px;top:1400px;width:${SW*4+28}px;height:118px"></div>`),blob=mk(seg,`<div class="g" style="left:12px;top:10px;height:96px;width:${SW}px;background:linear-gradient(160deg,#8ea0ff,#3B5BFF 60%,#6d8bff)"></div>`)""","""const seg=mk(st,`<div class="L" style="left:${540-SW*2-14}px;top:1400px;width:${SW*4+28}px;height:118px"></div>`),barre=mk(seg,`<div class="g" style="inset:0"></div>`),blob=mk(seg,`<div class="g" style="left:14px;top:9px;height:100px;width:${SW}px;background:linear-gradient(180deg,rgba(255,255,255,.42),rgba(255,255,255,.2) 45%,rgba(255,255,255,.34));box-shadow:inset 0 0 22px rgba(255,255,255,.3),0 8px 26px rgba(0,0,0,.22)"></div>`)""")
R("text-shadow:none;transform-origin:0 50%;backdrop-filter:none;background:rgba(10,14,34,.78)","transform-origin:0 50%")
R("if(q)d.style.background='linear-gradient(160deg,#8ea0ff,#3B5BFF 60%,#6d8bff)';","")
R("e.style.opacity=lp(.62,1,cl(1-Math.abs(p-i)))","e.style.opacity=lp(.82,1,cl(1-Math.abs(p-i)))")
# typo et couleurs du burger
R("linear-gradient(100deg,#e3e8ff,#8fa3ff 60%,#7088ff)","linear-gradient(170deg,#ffe19a 12%,#ffb72f 52%,#ff9320 92%)")
R("linear-gradient(90deg,#5f78ff,#c9d3ff);box-shadow:0 0 22px #5f78ffaa","linear-gradient(90deg,#ff9320,#ffd98a);box-shadow:0 0 22px #ff9d2a88")
R("background:#fff;box-shadow:0 0 26px #8fa3ff","background:#fff6e4;box-shadow:0 0 26px #ffb72f")
R("`rgb(${lp(111,255,c)|0},${lp(134,255,c)|0},255)`","`rgb(255,${lp(183,243,c)|0},${lp(47,223,c)|0})`")
R('font-size:${s}px;font-weight:600">','font-size:${(s*KT).toFixed(1)}px">')
R("const TX=[","const KT=.94,TX=[")
R("n'existe","n’existe");R("l'oignon","l’oignon")
R('font-size:236px;font-weight:700;color:#121a4a;text-shadow:none;letter-spacing:-.055em','font-size:226px;color:#121a4a;text-shadow:none;letter-spacing:-.03em')
R('font-size:62px;font-weight:600;letter-spacing:-.02em;text-shadow:none">Votre pub','font-size:60px;color:#121a4a;letter-spacing:0;text-shadow:none">Votre pub')
R("""document.fonts.load('700 40px "Inter Display"').then(()=>window.ready=true);""","""Promise.all(['700 40px "Inter Display"','600 40px "Inter Display"','40px "Burger"'].map(f=>document.fonts.load(f))).then(async()=>{for(const [e,o] of [[barre,{}],[blob,{amp:46,bz:44,flou:.4,lum:1.2,plus:.05}],[kn,{amp:80,bz:58}],...lb.map(e=>[e,{}]),...XL.flat().map(q=>[q[0],{}])]){const[w,h]=mesure(e);lentille(e,w,h,o);}await new Promise(r=>setTimeout(r,900));window.ready=true;});""")
open('s7.js','w').write(s)
# --- reglages 2 : barre lumineuse, tailles de texte
s=open('s7.js').read()
R("""barre=mk(seg,`<div class="g" style="inset:0"></div>`)""","""lueur=mk(seg,`<div class="L" style="left:-60px;top:-46px;width:${SW+148}px;height:210px;border-radius:50%;background:radial-gradient(closest-side,rgba(112,146,255,.95),rgba(70,104,255,.6) 45%,rgba(59,91,255,0));filter:blur(14px)"></div>`),barre=mk(seg,`<div class="g" style="inset:0;background:linear-gradient(180deg,rgba(226,234,255,.34),rgba(206,218,255,.2) 45%,rgba(226,234,255,.28))"></div>`)""")
R("rgba(255,255,255,.42),rgba(255,255,255,.2) 45%,rgba(255,255,255,.34));box-shadow:inset 0 0 22px rgba(255,255,255,.3)","rgba(255,255,255,.5),rgba(255,255,255,.24) 45%,rgba(255,255,255,.42));box-shadow:inset 0 0 22px rgba(255,255,255,.35)")
R(" blob.style.transform="," lueur.style.transform=`translateX(${p*SW}px)`;blob.style.transform=")
R("st.insertBefore(xo,seg);","st.insertBefore(xo,seg);st.insertBefore(xc,seg);")
R("e.style.opacity=lp(.82,1,cl(1-Math.abs(p-i)))","e.style.opacity=lp(.9,1,cl(1-Math.abs(p-i)))")
R("[[3.4,4.32,1440,120,","[[3.4,4.32,1440,106,");R("[4.36,5.5,1440,120,","[4.36,5.5,1440,106,");R("[5.75,7.6,1440,120,","[5.75,7.6,1440,106,");R("[7.5,8.95,1440,130,","[7.5,8.95,1440,118,")
open('s7.js','w').write(s)
# --- reglages 3 : contraste
s=open('s7.js').read()
R("rgba(112,146,255,.95),rgba(70,104,255,.6) 45%,rgba(59,91,255,0))","rgba(84,120,255,.9),rgba(62,96,255,.6) 48%,rgba(59,91,255,0))")
R("""lueur=mk(seg,""","""fond=mk(seg,`<div class="L" style="left:10px;top:6px;width:${SW*4+8}px;height:106px;border-radius:60px;background:rgba(66,98,255,.42);filter:blur(16px)"></div>`),lueur=mk(seg,""")
R("rgba(226,234,255,.34),rgba(206,218,255,.2) 45%,rgba(226,234,255,.28)","rgba(226,234,255,.27),rgba(206,218,255,.1) 45%,rgba(226,234,255,.2)")
R("rgba(255,255,255,.5),rgba(255,255,255,.24) 45%,rgba(255,255,255,.42)","rgba(255,255,255,.4),rgba(255,255,255,.12) 42%,rgba(255,255,255,.12) 60%,rgba(255,255,255,.36)")
R("{amp:46,bz:44,flou:.4,lum:1.2,plus:.05}","{amp:46,bz:44,flou:.4,lum:1.08,plus:.02}")
R("...XL.flat().map(q=>[q[0],{}])","...XL.flat().map(q=>[q[0],{lum:.9,plus:0,flou:1.4}])")
open('s7.js','w').write(s)
h=open('index7.html').read();a="text-shadow:0 2px 10px rgba(0,0,0,.45)}";assert h.count(a)==1
open('index7.html','w').write(h.replace(a,"text-shadow:0 1px 3px rgba(0,0,0,.45),0 2px 14px rgba(0,0,0,.45)}"))
# --- reglages 4 : largeurs, signature
s=open('s7.js').read()
R("[24.42,25.42,1400,140,","[24.42,25.42,1400,122,");R("[25.5,26.45,1400,140,","[25.5,26.45,1400,122,");R("[26.5,27.6,1400,140,","[26.5,27.6,1400,122,");R("[9,9.95,780,300,","[9,9.95,790,270,")
R('text-shadow:none">Écrivez-moi<div class="p" style="','text-shadow:none"><span style="font-family:Burger;font-weight:400;letter-spacing:0">Écrivez-moi</span><div class="p" style="')
open('s7.js','w').write(s)
