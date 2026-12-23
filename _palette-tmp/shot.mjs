// Универсальный скриншотер: node shot.mjs <url> <out.png> <width> <height> [mobile] [fullpage]
import { spawn } from 'node:child_process';
import fs from 'node:fs';

const [url, out, w = '1440', h = '1000', mobile = '', fullpage = ''] = process.argv.slice(2);
const width = parseInt(w), height = parseInt(h);
const PORT = 9230 + Math.floor(Math.random() * 50);

const chrome = spawn('C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe', [
  '--headless', '--disable-gpu', `--remote-debugging-port=${PORT}`,
  `--user-data-dir=C:\\Users\\Mp\\AppData\\Local\\Temp\\chrome-shot-${PORT}`, 'about:blank'
], { stdio: 'ignore' });

const sleep = ms => new Promise(r => setTimeout(r, ms));
await sleep(2500);
const targets = await (await fetch(`http://127.0.0.1:${PORT}/json`)).json();
const page = targets.find(t => t.type === 'page');
const ws = new WebSocket(page.webSocketDebuggerUrl);
await new Promise(r => ws.onopen = r);

let id = 0;
const send = (method, params = {}) => new Promise(res => {
  const mid = ++id;
  const h = e => {
    const m = JSON.parse(e.data);
    if (m.id === mid) { ws.removeEventListener('message', h); res(m.result); }
  };
  ws.addEventListener('message', h);
  ws.send(JSON.stringify({ id: mid, method, params }));
});

await send('Emulation.setDeviceMetricsOverride', { width, height, deviceScaleFactor: 1, mobile: mobile === 'mobile' });
await send('Page.enable');
await send('Page.navigate', { url });
await sleep(4000);

let shotParams = { format: 'png' };
if (fullpage === 'full') {
  const m = await send('Page.getLayoutMetrics');
  const fullH = Math.min(Math.ceil(m.cssContentSize.height), 16000);
  await send('Emulation.setDeviceMetricsOverride', { width, height: fullH, deviceScaleFactor: 1, mobile: mobile === 'mobile' });
  await sleep(1500);
  shotParams = { format: 'png', captureBeyondViewport: true };
}

const shot = await send('Page.captureScreenshot', shotParams);
fs.writeFileSync(out, Buffer.from(shot.data, 'base64'));
console.log('saved', out);
chrome.kill();
process.exit(0);
