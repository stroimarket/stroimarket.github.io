import { spawn } from 'node:child_process';
import fs from 'node:fs';

const mobile = process.argv[2] === 'mobile';
const out = process.argv[3];
const chrome = spawn('C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe', [
  '--headless', '--disable-gpu', '--remote-debugging-port=9224',
  '--user-data-dir=C:\\Users\\Mp\\AppData\\Local\\Temp\\chrome-dbg-profile2', 'about:blank'
], { stdio: 'ignore' });

const sleep = ms => new Promise(r => setTimeout(r, ms));
await sleep(2500);
const targets = await (await fetch('http://127.0.0.1:9224/json')).json();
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

await send('Emulation.setDeviceMetricsOverride', { width: 420, height: 900, deviceScaleFactor: 1, mobile });
await send('Page.enable');
await send('Page.navigate', { url: 'http://localhost:7100/' });
await sleep(3500);

const badge = await send('Runtime.evaluate', { returnByValue: true, expression: `document.querySelector('.hero__badge').getBoundingClientRect().toJSON()` });
console.log('badge rect:', JSON.stringify(badge.result.value));

const shot = await send('Page.captureScreenshot', { format: 'png' });
fs.writeFileSync(out, Buffer.from(shot.data, 'base64'));
console.log('saved', out);
chrome.kill();
process.exit(0);
