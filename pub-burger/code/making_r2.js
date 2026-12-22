const{chromium}=require('playwright');const{spawn}=require('child_process');const fs=require('fs');
const FPS=30,END=+(process.env.END||35),SUB=+(process.env.SUB||4);
(async()=>{const[m,...a]=process.argv.slice(2);const br=await chromium.launch({args:['--allow-file-access-from-files','--force-color-profile=srgb','--font-render-hinting=none']});const p=await br.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file://'+__dirname+'/'+(process.env.PAGE||'index.html')+'');await p.waitForFunction('window.ready===true',null,{timeout:60000});
const cd=await p.context().newCDPSession(p);
const sh=async(t,f='jpeg')=>{await p.evaluate(async t=>{await seek(t)},t);const r=await cd.send('Page.captureScreenshot',{format:f,quality:f=='jpeg'?94:undefined,optimizeForSpeed:true});return Buffer.from(r.data,'base64');};
if(m=='p'){fs.mkdirSync('probe',{recursive:true});for(const t of a)fs.writeFileSync(`probe/${(+t).toFixed(2).padStart(5,'0')}.jpg`,await sh(+t));}
else{const k=+a[0],n=+a[1],N=Math.round(END*FPS),c=Math.ceil(N/n);fs.mkdirSync('out',{recursive:true});
const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate',''+FPS*SUB,'-i','-','-vf',`tmix=frames=${SUB},select='eq(mod(n\\,${SUB})\\,${SUB-1})',setpts=N/${FPS}/TB`,'-r',''+FPS,'-c:v','libx264','-crf','15','-preset','fast','-pix_fmt','yuv420p',`out/c${String(k).padStart(2,'0')}.mp4`],{stdio:['pipe','inherit','inherit']});
for(let f=k*c;f<Math.min(N,(k+1)*c);f++)for(let s=0;s<SUB;s++){const buf=await sh(Math.max(0,(f+(s-SUB+1)/SUB*.6)/FPS));if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));}
ff.stdin.end();await new Promise(r=>ff.on('close',r));}
await br.close();})();
