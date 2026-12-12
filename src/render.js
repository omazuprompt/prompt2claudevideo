// Render video.html frame demi frame (30fps) dan sambung dengan audio guna ffmpeg.
// Guna: node render.js <audio.wav> <output.mp4>      |  node render.js --preview <dir> t1 t2 ...
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const path = require('path');
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await page.goto('file://' + path.join(__dirname, 'video.html'));
  await page.evaluate(async () => {
    const faces = ['500 10px Jakarta', '700 10px Jakarta', '800 10px Jakarta', '10px InstSerif', 'italic 10px InstSerif'];
    await Promise.all(faces.map(f => document.fonts.load(f)));
    await document.fonts.ready;
  });
  if (process.argv[2] === '--preview') {
    const dir = process.argv[3];
    for (const t of process.argv.slice(4)) {
      await page.evaluate(t => render(t), +t);
      await page.screenshot({ path: `${dir}/t${t}.png` });
    }
    return browser.close();
  }
  const [audio, out] = process.argv.slice(2);
  const FPS = 30, DUR = 30;
  const ff = spawn('ffmpeg', ['-y', '-v', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-i', '-',
    '-i', audio, '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p',
    '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out], { stdio: ['pipe', 'inherit', 'inherit'] });
  for (let f = 0; f < FPS * DUR; f++) {
    await page.evaluate(t => render(t), f / FPS);
    const buf = await page.screenshot({ type: 'jpeg', quality: 93 });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (f % 150 === 0) console.log('frame', f);
  }
  ff.stdin.end();
  await new Promise(r => ff.on('close', r));
  await browser.close();
})();
