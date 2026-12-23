// Скриншотер с прокруткой и отключением анимаций
import { spawn } from 'node:child_process';
import fs from 'node:fs';

const [url, out, w = '1440', h = '1000', mobile = ''] = process.argv.slice(2);
const width = parseInt(w), height = parseInt(h);
const PORT = 9230 + Math.floor(Math.random() * 50);

const chrome = spawn('C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe', [
  '--headless', '--disable-gpu', `--remote-debugging-port=${PORT}`,
  `--user-data-dir=C:\\Users\\Mp\\AppData\\Local\\Temp\\chrome-shot2-${PORT}`, 'about:blank'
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

await send('Emulation.setDeviceMetricsOverride', { width, height, deviceScaleFactor: 1, mobile: mobile === 'mobile' });
await send('Page.enable');
await send('Page.navigate', { url });
await sleep(4000);

// отключить анимации/переходы и форсировать видимость
await evl(`(function(){
  const st=document.createElement('style');
  st.textContent='*,*::before,*::after{animation:none!important;transition:none!important;opacity:1!important;transform:none!important;filter:none!important}';
  document.head.appendChild(st);
  document.querySelectorAll('[data-animate]').forEach(e=>{e.style.opacity=1;e.style.transform='none'});
  return 'ok';
})()`);

// прокрутка вниз-вверх для lazy-load
const totalH = await evl('document.documentElement.scrollHeight');
for (let y = 0; y <= totalH; y += 700) { await evl(`window.scrollTo(0,${y})`); await sleep(120); }
await evl('window.scrollTo(0,0)');
await sleep(2500);

// дожидаемся загрузки картинок
await evl(`Promise.all([...document.images].map(i=>i.complete?1:new Promise(r=>{i.onload=i.onerror=r})))`);
await sleep(500);

const m = await send('Page.getLayoutMetrics');
const fullH = Math.min(Math.ceil(m.cssContentSize.height), 16000);
await send('Emulation.setDeviceMetricsOverride', { width, height: fullH, deviceScaleFactor: 1, mobile: mobile === 'mobile' });
await sleep(2000);
await evl(`(function(){
  document.querySelectorAll('[data-animate]').forEach(e=>{e.style.opacity=1;e.style.transform='none'});
  return 'ok';
})()`);

const shot = await send('Page.captureScreenshot', { format: 'png', captureBeyondViewport: true });
fs.writeFileSync(out, Buffer.from(shot.data, 'base64'));
console.log('saved', out, fullH);
chrome.kill();
process.exit(0);
