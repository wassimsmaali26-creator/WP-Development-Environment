// Rendu MP4 de anim.html : node render.js [sortie.mp4] [voix.mp3]
// Les bruitages sont synthétisés par sfx.py et calés sur l'animation.
// Image par image avec Playwright, encodage avec ffmpeg (1080x1920, 30 i/s).
const { chromium } = require('playwright');
const { spawn, execFileSync } = require('child_process');
const fs = require('fs'), os = require('os');
const path = require('path');
const FPS = 30;
const out = path.resolve(process.argv[2] || 'episode-01-japon.mp4');
const voice = process.argv[3];
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
  await page.goto('file://' + path.join(__dirname, 'anim.html'));
  await page.evaluate(() => document.fonts.ready);
  const dur = await page.evaluate(() => window.DURATION);
  // 1er passage sans capture pour noter quand chaque texte apparaît, puis bruitages
  await page.evaluate(({ dur, FPS }) => { for (let i = 0; i < dur * FPS; i++) window.render(i / FPS); }, { dur, FPS });
  const cues = await page.evaluate(() => window.sfxCues());
  const cuesFile = path.join(os.tmpdir(), 'sfx-cues.json'), sfxFile = path.join(os.tmpdir(), 'sfx.wav');
  fs.writeFileSync(cuesFile, JSON.stringify(cues));
  execFileSync('python3', [path.join(__dirname, 'sfx.py'), cuesFile, sfxFile, String(dur)]);
  console.log(`${cues.length} bruitages`);
  // avec une voix : la voix devant, les bruitages en dessous
  const audio = voice ? ['-i', sfxFile, '-i', path.resolve(voice)] : ['-i', sfxFile];
  const amap = voice ? ['-filter_complex', '[1:a]volume=0.55[s];[2:a]aresample=48000[v];[s][v]amix=inputs=2:normalize=0[a]', '-map', '[a]'] : ['-map', '1:a'];
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-i', '-', ...audio,
    '-map', '0:v', ...amap, '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p',
    '-c:a', 'aac', '-b:a', '192k', '-t', String(dur), '-movflags', '+faststart', out], { stdio: ['pipe', 'inherit', 'inherit'] });
  const n = Math.round(dur * FPS);
  for (let i = 0; i < n; i++) {
    await page.evaluate(t => window.render(t), i / FPS);
    const buf = await page.screenshot({ type: 'jpeg', quality: 92 });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (i % 300 === 0) console.log(`${i}/${n}`);
  }
  ff.stdin.end();
  await new Promise(r => ff.on('close', r));
  await browser.close();
  console.log('OK', out);
})();
