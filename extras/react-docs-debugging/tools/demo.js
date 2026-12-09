// Runs every my-cafe state of the extra deck "React 번외 4: 공식 문서와 디버깅" in a real Vite + React + Tailwind project
// and saves what the browser and its developer tools report.
// 1. PROJ (default /tmp/work/my-cafe) is the project 81 made with `npm create vite@latest my-cafe -- --template react-ts`,
//    84 set up with Tailwind and 92 gave the /api proxy (vite.config.ts). tools/pages/ holds the src files of each state
//    and three server folders (tools/pages/_api/NAME/api/menus.json) that `python3 -m http.server 8000` serves like 92.
// 2. For each state the files go into PROJ/src, Prettier saves them the way VS Code does, and
//    `tsc -p tsconfig.app.json` reports what VS Code underlines in red.
// 3. `npm run dev` serves the project; Chromium (Playwright, Korean locale) opens http://localhost:5173/ at 560 css px
//    wide and keeps, through the DevTools protocol (the same protocol the F12 window uses):
//    - Console messages and uncaught errors with their stack frames, mapped back to the .tsx lines through the source
//      maps Vite serves (what the Console shows next to each frame),
//    - the Network tab's rows: url, method, status, type, size and time of every request,
//    - when `pause` is set, the scope of the `debugger;` line where the page stopped (the Sources tab's Scope pane),
//    - when `fiber` is set, the component tree with props and hook values that React DevTools reads from React,
//    - Vite's red error screen text and a screenshot of it.
// Saves tools/out/res.json and tools/out/shots/*.png. Usage (extra folder): python3 tools/pages.py && node tools/demo.js
const { chromium } = require('playwright');
const { execFileSync, spawn, spawnSync } = require('child_process');
const { SourceMap } = require('module');
const fs = require('fs');
const path = require('path');
const PROJ = process.env.PROJ || '/tmp/work/my-cafe';
const PAGES = path.join(__dirname, 'pages');
const OUT = path.join(__dirname, 'out');
const SHOTS = path.join(OUT, 'shots');
fs.mkdirSync(SHOTS, { recursive: true });
const SC = JSON.parse(fs.readFileSync(path.join(PAGES, 'scenarios.json'), 'utf8'));
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const strip = (s) => s.replace(/\x1b\[[0-9;]*m/g, '');

function rects() {
  const pick = (sel) => [...document.querySelectorAll(sel)].map((n) => {
    const b = n.getBoundingClientRect();
    return { tag: n.tagName.toLowerCase(), text: n.textContent.trim().slice(0, 40), rect: [b.x + window.scrollX, b.y + window.scrollY, b.width, b.height] };
  });
  return { h1: pick('h1'), header: pick('header'), section: pick('section'), card: pick('div.rounded-2xl'), button: pick('button'),
           p: pick('p'), h2: pick('h2'), input: pick('input'), main: pick('main'), body: document.body.scrollHeight };
}

// The component tree React DevTools shows: names, props, and the values of useState hooks, read from React's fibers.
function fibers() {
  const root = document.getElementById('root');
  const key = Object.keys(root).find((k) => k.startsWith('__reactContainer$'));
  let f = root[key];
  const val = (v) => {
    if (typeof v === 'function') return 'ƒ ' + (v.name || '()');
    if (Array.isArray(v)) return v.length > 4 ? `Array(${v.length})` : v.map(val);
    if (v && typeof v === 'object') { const o = {}; for (const [k, x] of Object.entries(v)) if (k !== 'children') o[k] = val(x); return o; }
    return v === undefined ? 'undefined' : v;
  };
  const out = [];
  function walk(node, depth) {
    for (let n = node; n; n = n.sibling) {
      let d = depth;
      if (typeof n.type === 'function') {
        const hooks = [];
        for (let h = n.memoizedState; h; h = h.next) if (h.queue && 'lastRenderedState' in h.queue) hooks.push(val(h.memoizedState));
        const props = {};
        for (const [k, x] of Object.entries(n.memoizedProps || {})) if (k !== 'children') props[k] = val(x);
        out.push({ name: n.type.name, depth, key: n.key, props, hooks });
        d = depth + 1;
      }
      if (n.child) walk(n.child, d);
    }
  }
  walk(f.child, 0);
  return out;
}

let py = null;
async function server(on, api = 'ok') {
  if (py && (!on || py.api !== api)) {
    try { process.kill(-py.pid, 'SIGTERM'); } catch (e) {}
    py = null;
    await sleep(800);
  }
  if (on && !py) {
    spawnSync('pkill', ['-f', 'http.server 8000']);
    await sleep(300);
    py = spawn('python3', ['-m', 'http.server', '8000'], { cwd: path.join(PAGES, '_api', api), detached: true, stdio: 'ignore' });
    py.api = api;
    await sleep(700);
  }
}

const maps = {};
async function mapFrame(url, line, col) {
  // url like http://localhost:5173/src/components/MenuList.tsx?t=123: Vite serves the module with an inline source map
  const clean = url.split('?')[0];
  if (!clean.startsWith('http://localhost:5173/src/')) return { file: clean.replace('http://localhost:5173/', ''), line: line + 1, col: col + 1, mine: false };
  if (!maps[url]) {
    const body = await (await fetch(url)).text();
    const m = body.match(/sourceMappingURL=data:application\/json;(?:charset=utf-8;)?base64,(\S+)/);
    maps[url] = m ? new SourceMap(JSON.parse(Buffer.from(m[1], 'base64').toString())) : null;
  }
  const sm = maps[url];
  const e = sm && sm.findEntry(line, col);
  const file = clean.replace('http://localhost:5173/', '');
  return e && e.originalLine !== undefined ? { file, line: e.originalLine + 1, col: e.originalColumn + 1, mine: true } : { file, line: line + 1, col: col + 1, mine: true };
}

async function mapText(t) {
  // the stack text inside an Error (what console.error(err) prints), each frame mapped like the Console shows it
  const out = [];
  for (const m of t.matchAll(/at (\S+) \((http[^)]+):(\d+):(\d+)\)/g)) out.push({ fn: m[1], ...(await mapFrame(m[2], +m[3] - 1, +m[4] - 1)) });
  return out;
}

async function frames(st) {
  if (!st) return [];
  const out = [];
  for (const c of st.callFrames.slice(0, 12)) out.push({ fn: c.functionName || '(anonymous)', ...(await mapFrame(c.url, c.lineNumber !== undefined ? c.lineNumber : c.location.lineNumber, c.columnNumber !== undefined ? c.columnNumber : c.location.columnNumber)) });
  return out;
}

(async () => {
  const res = { node: process.version, prettier: execFileSync('prettier', ['--version']).toString().trim(),
                vite: JSON.parse(fs.readFileSync(path.join(PROJ, 'node_modules/vite/package.json'))).version,
                react: JSON.parse(fs.readFileSync(path.join(PROJ, 'node_modules/react/package.json'))).version,
                typescript: strip(execFileSync('npx', ['tsc', '-v'], { cwd: PROJ }).toString().trim()),
                tailwind: JSON.parse(fs.readFileSync(path.join(PROJ, 'node_modules/tailwindcss/package.json'))).version, states: {} };
  async function startDev() {
    const dev = spawn('npm', ['run', 'dev', '--', '--port', '5173', '--strictPort'], { cwd: PROJ, detached: true });
    let out = '';
    dev.stdout.on('data', (d) => { out += d; });
    dev.stderr.on('data', (d) => { out += d; });
    for (let i = 0; i < 100 && !strip(out).includes('Local:'); i++) await sleep(200);
    await sleep(300);
    return { dev, out: () => out };
  }
  const stop = async (d) => { try { process.kill(-d.dev.pid, 'SIGTERM'); } catch (e) {} await sleep(500); };
  const browser = await chromium.launch();
  res.chromium = browser.version();
  const ONLY = process.env.ONLY ? process.env.ONLY.split(',') : null;
  if (ONLY && fs.existsSync(path.join(OUT, 'res.json'))) res.states = JSON.parse(fs.readFileSync(path.join(OUT, 'res.json'), 'utf8')).states;
  for (const [name, files] of Object.entries(SC)) {
    if (ONLY && !ONLY.includes(name)) continue;
    const src = path.join(PROJ, 'src');
    fs.rmSync(path.join(src, 'components'), { recursive: true, force: true });
    fs.rmSync(path.join(src, 'data'), { recursive: true, force: true });
    const st = { files: {}, prettierError: {} };
    for (const f of files.files) {
      const to = path.join(src, f);
      fs.mkdirSync(path.dirname(to), { recursive: true });
      fs.copyFileSync(path.join(PAGES, name, f), to);
      const r = spawnSync('prettier', ['--write', to]);
      if (r.status !== 0) st.prettierError[f] = strip(r.stderr.toString()).replace(to, 'src/' + f);
      st.files[f] = fs.readFileSync(to, 'utf8');
    }
    fs.rmSync(path.join(PROJ, 'node_modules/.tmp'), { recursive: true, force: true });
    const t = spawnSync('npx', ['tsc', '-p', 'tsconfig.app.json', '--pretty', 'false'], { cwd: PROJ });
    st.tsc = strip(t.stdout.toString() + t.stderr.toString()).trim();
    const dv = await startDev();
    st.shots = {};
    for (const [shot, spec] of Object.entries(SC[name].shots)) {
      await server(spec.server !== 'off', spec.api || 'ok');
      const ctx = await browser.newContext({ viewport: { width: 560, height: 900 }, deviceScaleFactor: 2, locale: 'ko-KR' });
      const page = await ctx.newPage();
      const cdp = await ctx.newCDPSession(page);
      const sh = { console: [], net: [], t0: Date.now() };
      const reqs = {};
      await cdp.send('Runtime.enable');
      await cdp.send('Network.enable');
      await cdp.send('Network.setCacheDisabled', { cacheDisabled: false });
      if (spec.latency) await cdp.send('Network.emulateNetworkConditions', { offline: false, latency: spec.latency, downloadThroughput: -1, uploadThroughput: -1 });
      const pending = [];
      cdp.on('Runtime.consoleAPICalled', (e) => pending.push((async () => {
        const args = e.args.map((a) => a.value !== undefined ? String(a.value) : (a.description || a.type));
        sh.console.push({ type: e.type, args, t: Date.now() - sh.t0, frames: await frames(e.stackTrace), textFrames: await mapText(args.join('\n')) });
      })()));
      cdp.on('Runtime.exceptionThrown', (e) => pending.push((async () => {
        const d = e.exceptionDetails;
        const a0 = d.exception ? d.exception.description : d.text;
        sh.console.push({ type: 'uncaught', args: [a0], t: Date.now() - sh.t0, frames: await frames(d.stackTrace), textFrames: await mapText(a0) });
      })()));
      cdp.on('Network.requestWillBeSent', (e) => { reqs[e.requestId] = { url: e.request.url, method: e.request.method, type: e.type, start: e.timestamp, initiator: e.initiator.type }; });
      cdp.on('Network.responseReceived', (e) => { const r = reqs[e.requestId]; if (r) Object.assign(r, { status: e.response.status, statusText: e.response.statusText, mime: e.response.mimeType, headers: e.response.headers, fromCache: e.response.fromDiskCache }); });
      cdp.on('Network.loadingFinished', (e) => { const r = reqs[e.requestId]; if (r) Object.assign(r, { size: e.encodedDataLength, ms: Math.round((e.timestamp - r.start) * 1000) }); });
      cdp.on('Network.loadingFailed', (e) => { const r = reqs[e.requestId]; if (r) Object.assign(r, { failed: e.errorText, ms: Math.round((e.timestamp - r.start) * 1000) }); });
      if (spec.pause) {
        const scripts = {};
        cdp.on('Debugger.scriptParsed', (e) => { scripts[e.scriptId] = e.url; });
        await cdp.send('Debugger.enable');
        cdp.on('Debugger.paused', async (e) => {
          const top = e.callFrames[0];
          const scope = [];
          for (const s of top.scopeChain.filter((x) => x.type === 'local' || x.type === 'block' || x.type === 'closure').slice(0, 3)) {
            const { result } = await cdp.send('Runtime.getProperties', { objectId: s.object.objectId, ownProperties: true });
            scope.push({ type: s.type, vars: result.map((p) => ({ name: p.name, value: p.value ? (p.value.description || String(p.value.value)) : '' })) });
          }
          const where = await mapFrame(top.url || scripts[top.location.scriptId], top.location.lineNumber, top.location.columnNumber);
          for (const c of e.callFrames) if (!c.url) c.url = scripts[c.location.scriptId] || '';
          if (!sh.paused) {
            sh.paused = { reason: e.reason, fn: top.functionName, where, scope, stack: await frames({ callFrames: e.callFrames }) };
          }
          await cdp.send('Debugger.resume');
        });
      }
      await page.goto('http://localhost:5173/', { waitUntil: spec.early ? 'domcontentloaded' : 'networkidle' }).catch((e) => { sh.gotoError = String(e); });
      await sleep(spec.early ? 900 : 1200);
      if (spec.early) {
        await page.mouse.move(2, 2);
        await page.screenshot({ path: path.join(SHOTS, shot + '-early.png'), fullPage: true });
        await sleep(spec.latency + 1500);
      }
      for (const st_ of spec.steps || []) {
        await page.locator(st_[0]).nth(st_[1]).click();
        await sleep(900);
      }
      await page.mouse.move(2, 2);
      await sleep(400);
      await Promise.all(pending);
      sh.dom = await page.evaluate(rects);
      if (spec.fiber) sh.fiber = await page.evaluate(fibers).catch((e) => String(e));
      // response bodies of the api requests (the Network tab's Response pane)
      for (const [id, r] of Object.entries(reqs)) {
        if (r.url.includes('/api/')) {
          try { r.body = (await cdp.send('Network.getResponseBody', { requestId: id })).body; } catch (e) { r.body = null; }
        }
      }
      sh.net = Object.values(reqs).map((r) => ({ ...r, headers: r.url.includes('/api/') ? r.headers : undefined }));
      const ov = await page.$('vite-error-overlay');
      if (ov) {
        sh.overlay = await page.evaluate(() => {
          const r = document.querySelector('vite-error-overlay').shadowRoot;
          const g = (s) => (r.querySelector(s) ? r.querySelector(s).textContent : '');
          return { plugin: g('.plugin'), message: g('.message-body'), file: g('.file'), frame: g('.frame'), tip: g('.tip') };
        });
        await page.setViewportSize({ width: 1100, height: 700 });
        await sleep(300);
        await page.screenshot({ path: path.join(SHOTS, shot + '-overlay.png') });
        await page.setViewportSize({ width: 560, height: 900 });
      }
      await page.screenshot({ path: path.join(SHOTS, shot + '.png'), fullPage: true });
      st.shots[shot] = sh;
      await ctx.close();
      console.log(' ', shot, ov ? 'overlay' : '', sh.console.length, 'console', sh.net.length, 'net', sh.paused ? 'paused' : '');
    }
    res.states[name] = st;
    st.devLog = strip(dv.out());
    await stop(dv);
    console.log(name, st.tsc ? 'tsc✗' : '');
  }
  await server(false);
  await browser.close();
  fs.writeFileSync(path.join(OUT, 'res.json'), JSON.stringify(res, null, 1));
})();
