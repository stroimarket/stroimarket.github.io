// Отладка позиционирования .hero__badge через CDP
import { spawn } from 'node:child_process';

const chrome = spawn('C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe', [
  '--headless', '--disable-gpu', '--remote-debugging-port=9223',
  '--user-data-dir=C:\\Users\\Mp\\AppData\\Local\\Temp\\chrome-dbg-profile', 'about:blank'
], { stdio: 'ignore' });

const sleep = ms => new Promise(r => setTimeout(r, ms));
await sleep(2500);

const targets = await (await fetch('http://127.0.0.1:9223/json')).json();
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

await send('Emulation.setDeviceMetricsOverride', { width: 420, height: 900, deviceScaleFactor: 1, mobile: true });
await send('Page.enable');
await send('Page.navigate', { url: 'http://localhost:7100/' });
await sleep(3500);

const r = await send('Runtime.evaluate', { returnByValue: true, expression: `
(() => {
  const b = document.querySelector('.hero__badge');
  const m = document.querySelector('.hero__media');
  const img = document.querySelector('.hero__media img');
  const cs = getComputedStyle(b);
  const mm = getComputedStyle(m);
  const br = b.getBoundingClientRect(), mr = m.getBoundingClientRect(), ir = img.getBoundingClientRect();
  return {
    badge: { left: cs.left, right: cs.right, top: cs.top, position: cs.position, maxWidth: cs.maxWidth, display: cs.display, whiteSpace: cs.whiteSpace,
             rect: { x: br.x, y: br.y, w: br.width, h: br.height } },
    media: { position: mm.position, rect: { x: mr.x, y: mr.y, w: mr.width, h: mr.height } },
    img: { rect: { x: ir.x, y: ir.y, w: ir.width, h: ir.height } },
    viewport: window.innerWidth,
    innerText: b.innerText
  };
})()` });
console.log(JSON.stringify(r.result.value, null, 2));
chrome.kill();
process.exit(0);
