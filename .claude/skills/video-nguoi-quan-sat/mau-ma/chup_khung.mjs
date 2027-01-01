// Xuất 1 khung hình 1080x1920 (PNG) của một cảnh tại giây t để duyệt.
// Dùng: node chup_khung.mjs <cảnh> <giây> <file-ra.png>
import puppeteer from 'file:///C:/Users/Admin/AppData/Roaming/npm/node_modules/hyperframes/node_modules/puppeteer-core/lib/puppeteer/puppeteer-core.js';
import fs from 'fs';
const PORT = process.env.PORT || 5173;
const [S, T, OUT] = [process.argv[2], +process.argv[3], process.argv[4]];
const browser = await puppeteer.launch({ executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe', headless: 'new',
  args: ['--use-angle=d3d11', '--ignore-gpu-blocklist', '--enable-gpu', '--window-size=1100,1000'] });
const page = await browser.newPage(); await page.setViewport({ width: 1100, height: 1000 });
await page.evaluateOnNewDocument(() => { window.__PR = 2; });
await page.goto(`http://localhost:${PORT}/canh/canh-${S}.html`, { waitUntil: 'networkidle0', timeout: 120000 });
await page.waitForFunction('window.READY === 1', { timeout: 120000 });
await new Promise(r => setTimeout(r, 800));
const b64 = await page.evaluate(tt => { window.renderAt(tt); window.renderAt(tt); const cvs = document.getElementById('stage').querySelectorAll('canvas');
  const c = Object.assign(document.createElement('canvas'), { width: 1080, height: 1920 }); const g = c.getContext('2d');
  for (const cv of cvs) g.drawImage(cv, 0, 0, 1080, 1920); return c.toDataURL('image/png').split(',')[1]; }, T);
fs.writeFileSync(OUT, Buffer.from(b64, 'base64')); console.log('đã lưu', OUT);
await browser.close();
