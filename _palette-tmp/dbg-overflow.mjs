import { spawn } from 'node:child_process';

const chrome = spawn('C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe', [
  '--headless', '--disable-gpu', '--remote-debugging-port=9225',
  '--user-data-dir=C:\\Users\\Mp\\AppData\\Local\\Temp\\chrome-dbg-profile3', 'about:blank'
], { stdio: 'ignore' });

const sleep = ms => new Promise(r => setTimeout(r, ms));
await sleep(2500);
const targets = await (await fetch('http://127.0.0.1:9225/json')).json();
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
  const de = document.documentElement;
  const out = { clientWidth: de.clientWidth, scrollWidth: de.scrollWidth, offenders: [] };
  document.querySelectorAll('*').forEach(el => {
    const r = el.getBoundingClientRect();
    if (r.right > de.clientWidth + 1 || r.left < -1) {
      const cs = getComputedStyle(el);
      if (cs.position === 'fixed') return;
      out.offenders.push({ tag: el.tagName, cls: (el.className||'').toString().slice(0,60), left: Math.round(r.left), right: Math.round(r.right), w: Math.round(r.width) });
    }
  });
  out.offenders = out.offenders.slice(0, 25);
  return out;
})()` });
console.log(JSON.stringify(r.result.value, null, 2));
chrome.kill();
process.exit(0);
