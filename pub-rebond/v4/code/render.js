// usage: node render.js probe t1 t2 ...   -> probe/pXX.png
//        node render.js chunk k n         -> pipes JPEG subframes of chunk k/n to out/chunk_k.mp4
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const path = require('path');
const fs = require('fs');
const FPS = 30, SUB = +(process.env.SUB||5), SHUTTER = 0.5, DUR = +(process.env.DUR||41.5);
const url = 'http://localhost:8770/index.html';
(async () => {
  const [mode, ...args] = process.argv.slice(2);
  const browser = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--font-render-hinting=none', '--force-color-profile=srgb', '--disable-threaded-animation'] });
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await page.goto(url);
  await page.waitForFunction('window.ready === true');
  const shot = async (t, opts) => { await page.evaluate(t => window.seek(t), t); await page.evaluate(() => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)))); return page.screenshot(opts); };
  if (mode === 'probe') {
    fs.mkdirSync(path.join(__dirname, 'probe'), { recursive: true });
    for (const [i, t] of args.entries()) await shot(parseFloat(t), { path: path.join(__dirname, 'probe', `p${String(i).padStart(2, '0')}.png`) });
  } else if (mode === 'chunk') {
    const k = +args[0], n = +args[1];
    const total = Math.round(DUR * FPS), per = Math.ceil(total / n);
    let a = k * per, b = Math.min(total, a + per);
    if (process.env.RANGE) { const [r0, r1] = process.env.RANGE.split(',').map(Number); a = Math.round(r0 * FPS); b = Math.round(r1 * FPS); }
    fs.mkdirSync(path.join(__dirname, 'out'), { recursive: true });
    const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', String(FPS * SUB), '-i', '-',
      '-vf', `tmix=frames=${SUB},select='eq(mod(n\\,${SUB})\\,${SUB - 1})',setpts=N/${FPS}/TB`, '-r', String(FPS),
      '-c:v', 'libx264', '-crf', '14', '-preset', 'medium', '-pix_fmt', 'yuv420p', path.join(__dirname, 'out', `chunk_${k}.mp4`)], { stdio: ['pipe', 'inherit', 'inherit'] });
    for (let f = a; f < b; f++) for (let s = 0; s < SUB; s++) {
      const t = (f + (s - (SUB - 1)) / SUB * SHUTTER) / FPS; // subframes spread over the shutter, ending on the frame time
      const buf = await shot(Math.max(0, t), { type: 'jpeg', quality: 95 });
      if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    }
    ff.stdin.end(); await new Promise(r => ff.on('close', r));
    console.log(`chunk ${k}: frames ${a}-${b - 1}`);
  }
  await browser.close();
})();
