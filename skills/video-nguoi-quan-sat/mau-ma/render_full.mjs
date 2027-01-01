// Render updated canh-5 (OSRM roads) + Part 3 (canh-6..9 + footage) & stitch COMPLETE 3:32.50 Hybrid 1:1 MP4
import puppeteer from 'file:///C:/Users/Admin/AppData/Roaming/npm/node_modules/hyperframes/node_modules/puppeteer-core/lib/puppeteer/puppeteer-core.js';
import { spawn, execFileSync } from 'child_process';
import fs from 'fs';
import path from 'path';

const PORT = process.env.PORT || 5198;
const PROJ = 'C:/Users/Admin/.gemini/antigravity/scratch/nqs-vinhomes-riverside';
const OUT_DIR = path.join(PROJ, 'xuat');
const ORIG_VID = 'D:/ANTIGRAVITY/NQS/snaptik.vn_7470510441936981255_wm.mp4';
const AUDIO = path.join(PROJ, 'canh/assets/audio.mp3');
fs.mkdirSync(OUT_DIR, { recursive: true });

const FPS = 30, W = 1080, H = 1920;

async function renderScene(browser, sceneNum, nFrames, outMp4) {
  const page = await browser.newPage();
  await page.setViewport({ width: 1100, height: 1000 });
  await page.evaluateOnNewDocument(() => { window.__PR = 2; window.__OVS = 2; });
  await page.goto(`http://localhost:${PORT}/canh/canh-${sceneNum}.html`, { waitUntil: 'networkidle0', timeout: 120000 });
  await page.waitForFunction('window.READY === 1', { timeout: 120000 });
  await new Promise(r => setTimeout(r, 600));
  await page.evaluate((w, h) => {
    window.__comp = Object.assign(document.createElement('canvas'), { width: w, height: h });
    window.__cg = window.__comp.getContext('2d');
  }, W, H);

  const ff = spawn('ffmpeg', [
    '-y', '-f', 'image2pipe', '-vcodec', 'mjpeg', '-framerate', String(FPS), '-i', 'pipe:0',
    '-c:v', 'libx264', '-preset', 'fast', '-crf', '17', '-pix_fmt', 'yuv420p', '-r', String(FPS),
    outMp4
  ], { stdio: ['pipe', 'ignore', 'pipe'] });
  let ffErr = '';
  ff.stderr.on('data', d => { ffErr += d.toString(); });
  const ffDone = new Promise((ok, no) => ff.on('close', c => c === 0 ? ok() : no(new Error('ffmpeg ' + c + ': ' + ffErr.slice(-400)))));

  const t0 = Date.now();
  for (let i = 0; i < nFrames; i++) {
    const t = i / FPS;
    const b64 = await page.evaluate(tt => {
      window.renderAt(tt);
      const g = window.__cg;
      g.clearRect(0, 0, window.__comp.width, window.__comp.height);
      const cvs = document.getElementById('stage').querySelectorAll('canvas');
      for (const cv of cvs) g.drawImage(cv, 0, 0, window.__comp.width, window.__comp.height);
      return window.__comp.toDataURL('image/jpeg', 0.95).split(',')[1];
    }, t);
    const buf = Buffer.from(b64, 'base64');
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (i % 150 === 0 || i === nFrames - 1) {
      console.log(`[Cảnh ${sceneNum}] ${i + 1}/${nFrames} (${((Date.now() - t0) / 1000).toFixed(1)}s)`);
    }
  }
  ff.stdin.end();
  await ffDone;
  await page.close();
  console.log(`Xong Cảnh ${sceneNum} -> ${outMp4}`);
}

function sliceOrig(ss, nFrames, outMp4) {
  execFileSync('ffmpeg', [
    '-y', '-ss', String(ss), '-i', ORIG_VID,
    '-frames:v', String(nFrames), '-an',
    '-vf', `scale=${W}:${H}:flags=lanczos,fps=${FPS}`,
    '-c:v', 'libx264', '-preset', 'fast', '-crf', '17', '-pix_fmt', 'yuv420p',
    outMp4
  ], { stdio: 'ignore' });
  console.log(`Cắt footage gốc ss=${ss} (${nFrames} frames) -> ${outMp4}`);
}

const p = n => path.join(OUT_DIR, n);
const seg8  = p('seg8_map2.mp4');
const seg9  = p('seg9_flycam2.mp4');
const seg10 = p('seg10_green.mp4');
const seg11 = p('seg11_vne.mp4');
const seg12 = p('seg12_amenities.mp4');
const seg13 = p('seg13_security.mp4');
const seg14 = p('seg14_end.mp4');

// 1. Slice Part 3 original footage (Venice flycam + Security patrol & Closing MC)
sliceOrig(128.50, 390, seg9);
sliceOrig(179.50, 990, seg14);

// 2. Render updated canh-5 (OSRM clean roads) + canh-6, canh-7, canh-8, canh-9
const browser = await puppeteer.launch({
  executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe',
  headless: 'new',
  args: ['--use-angle=d3d11', '--ignore-gpu-blocklist', '--enable-gpu', '--window-size=1100,1000']
});
try {
  await renderScene(browser, 5, 616, seg8);
  await renderScene(browser, 6, 240, seg10);
  await renderScene(browser, 7, 180, seg11);
  await renderScene(browser, 8, 360, seg12);
  await renderScene(browser, 9, 360, seg13);
} finally {
  await browser.close();
}

// 3. Concat ALL 14 segments (6375 frames = 212.50s = 3:32.50) + mux exact original voice.mp3!
const allSegs = [
  p('seg1_intro.mp4'), p('seg2_mc.mp4'), p('seg3_map.mp4'),
  p('seg4_flycam.mp4'), p('seg5_chart.mp4'), p('seg6_press.mp4'), p('seg7_mc2.mp4'), seg8,
  seg9, seg10, seg11, seg12, seg13, seg14
];
const listFull = p('concat_full.txt');
fs.writeFileSync(listFull, allSegs.map(f => `file '${f.replace(/\\/g, '/')}'`).join('\n') + '\n');

const outFull = p('nqs-vinhomes-full-1080p.mp4');
execFileSync('ffmpeg', [
  '-y', '-f', 'concat', '-safe', '0', '-i', listFull,
  '-i', AUDIO,
  '-map', '0:v:0', '-map', '1:a:0',
  '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart',
  outFull
], { stdio: 'ignore' });
console.log('HOÀN TẤT TRỌN BỘ VIDEO 3:32.50:', outFull);
