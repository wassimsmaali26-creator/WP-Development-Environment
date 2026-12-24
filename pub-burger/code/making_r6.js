const{chromium}=require('playwright');const{spawn}=require('child_process');const fs=require('fs');
const FPS=24,END=+(process.env.END||37),SUB=+(process.env.SUB||4);
(async()=>{const[m,...a]=process.argv.slice(2);const br=await chromium.launch({args:['--allow-file-access-from-files','--force-color-profile=srgb','--font-render-hinting=none']});const p=await br.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:4/3});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file://'+__dirname+'/'+(process.env.PAGE||'index6.html')+(process.env.VD?'?v='+process.env.VD:process.env.ED?'?e='+process.env.ED:''));await p.waitForFunction('window.ready===true',null,{timeout:60000});
const cd=await p.context().newCDPSession(p);
const sh=async(t,tf=t,f='jpeg')=>{await p.evaluate(async([t,tf])=>{await seek(t,tf)},[t,tf]);const r=await cd.send('Page.captureScreenshot',{format:f,quality:f=='jpeg'?96:undefined,optimizeForSpeed:true,clip:{x:0,y:0,width:1080,height:1920,scale:+(process.env.SC||4/3)}});return Buffer.from(r.data,'base64');};
if(m=='p'){fs.mkdirSync('probe',{recursive:true});for(const t of a)fs.writeFileSync(`probe/${(+t).toFixed(2).padStart(5,'0')}.jpg`,await sh(+t));}
else{const k=+a[0],n=+a[1],N=Math.round(END*FPS),c=Math.ceil(N/n);fs.mkdirSync(process.env.OUT||'out',{recursive:true});
const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate',''+FPS*SUB,'-i','-','-vf',`tmix=frames=${SUB},select='eq(mod(n\\,${SUB})\\,${SUB-1})',setpts=N/${FPS}/TB`,'-r',''+FPS,'-c:v','libx264','-crf','12','-preset','fast','-pix_fmt','yuv420p',`${process.env.OUT||'out'}/c${String(k).padStart(2,'0')}.mp4`],{stdio:['pipe','inherit','inherit']});
for(let f=k*c;f<Math.min(N,(k+1)*c);f++)for(let s=0;s<SUB;s++){const buf=await sh(Math.max(0,(f+(s-SUB+1)/SUB*.6)/FPS),f/FPS);if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));}
ff.stdin.end();await new Promise(r=>ff.on('close',r));}
await br.close();})();
