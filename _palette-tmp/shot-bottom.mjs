// Скриншот нижней части страницы после прокрутки
import { spawn } from 'node:child_process';
import fs from 'node:fs';

const [url, out, w = '1440', h = '1100'] = process.argv.slice(2);
const width = parseInt(w), height = parseInt(h);
const PORT = 9300 + Math.floor(Math.random() * 50);

const chrome = spawn('C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe', [
  '--headless', '--disable-gpu', `--remote-debugging-port=${PORT}`,
  `--user-data-dir=C:\\Users\\Mp\\AppData\\Local\\Temp\\chrome-shotb-${PORT}`, 'about:blank'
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
const evl = async expr => (await send('Runtime.evaluate', { returnByValue: true, expression: expr })).result.value;

await send('Emulation.setDeviceMetricsOverride', { width, height, deviceScaleFactor: 1, mobile: false });
await send('Page.enable');
await send('Page.navigate', { url });
await sleep(4000);
await evl(`(function(){const st=document.createElement('style');st.textContent='*,*::before,*::after{animation:none!important;transition:none!important}';document.head.appendChild(st);})()`);
await evl('window.scrollTo(0, document.documentElement.scrollHeight)');
await sleep(3500);
const shot = await send('Page.captureScreenshot', { format: 'png' });
fs.writeFileSync(out, Buffer.from(shot.data, 'base64'));
console.log('saved', out);
chrome.kill();
process.exit(0);
