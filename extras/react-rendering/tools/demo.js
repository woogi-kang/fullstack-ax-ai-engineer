// Runs every my-cafe state of the 번외 deck "React 렌더링 원리" in a real Vite + React + Tailwind project and saves what
// the student sees.
// 1. PROJ (default /tmp/work/my-cafe) is made with `npm create vite@latest my-cafe -- --template react-ts`, then
//    `npm install tailwindcss @tailwindcss/vite`, tailwindcss() in vite.config.ts and 92's proxy (/api -> 8000).
// 2. Each state in tools/pages/ goes into PROJ/src, Prettier 3.8.1 saves it the way VS Code does, tsc checks it.
// 3. `npm run dev` serves it; Chromium (Playwright, Korean locale) opens http://localhost:5173/ fresh for each shot at
//    560 css px wide, does the shot's steps (real clicks, real typing), takes a 2x screenshot and keeps:
//    console messages with their time, a MutationObserver's record of what changed in the DOM after each step (injected
//    by this script, not the student's code), the page's rects, document.title, and for "fiber" the component tree React
//    keeps (names, props, hook values) read from the root, which is what React DevTools shows.
//    "prod" builds the project (`npm run build`) and opens `npm run preview` instead (no StrictMode double render).
// Saves tools/out/res.json and tools/out/shots/*.png. Usage (from tools/): python3 pages.py && node demo.js
const { chromium } = require('playwright');
const { execFileSync, spawn, spawnSync } = require('child_process');
const fs = require('fs');
const path = require('path');
const PROJ = process.env.PROJ || '/tmp/work/my-cafe';
const API = process.env.API || '/tmp/work/cafe-server';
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
  return { h1: pick('h1'), header: pick('header'), section: pick('section'), footer: pick('footer'), card: pick('div.rounded-2xl'), button: pick('button'),
           p: pick('p'), h2: pick('h2'), input: pick('input'), main: pick('main'), body: document.body.scrollHeight,
           values: [...document.querySelectorAll('input')].map((n) => n.value), focus: document.activeElement ? document.activeElement.tagName : null };
}

const OBSERVE = () => {
  window.__muts = [];
  const desc = (n) => {
    if (!n) return '';
    if (n.nodeType === 3) return '#text';
    let s = n.tagName.toLowerCase();
    if (n.getAttribute && n.getAttribute('placeholder')) s += `[placeholder=${n.getAttribute('placeholder')}]`;
    return s;
  };
  const start = () => new MutationObserver((list) => {
    for (const m of list) {
      const t = m.target;
      if (m.type === 'characterData') window.__muts.push({ type: 'text', parent: desc(t.parentNode), old: m.oldValue, now: t.data });
      else if (m.type === 'attributes') window.__muts.push({ type: 'attr', node: desc(t), name: m.attributeName, old: m.oldValue, now: t.getAttribute(m.attributeName) });
      else {
        for (const a of m.addedNodes) window.__muts.push({ type: 'add', parent: desc(t), node: desc(a), text: (a.textContent || '').slice(0, 30) });
        for (const r of m.removedNodes) window.__muts.push({ type: 'remove', parent: desc(t), node: desc(r), text: (r.textContent || '').slice(0, 30) });
      }
    }
  }).observe(document.body, { subtree: true, childList: true, characterData: true, characterDataOldValue: true, attributes: true, attributeOldValue: true });
  if (document.body) start(); else document.addEventListener('DOMContentLoaded', start);
};

function fiberTree() {
  const root = document.getElementById('root');
  const key = Object.keys(root).find((k) => k.startsWith('__reactContainer$'));
  let f = root[key];
  const plain = (v, d = 0) => {
    if (typeof v === 'function') return `ƒ ${v.name || ''}`.trim();
    if (Array.isArray(v)) return d > 1 ? `Array(${v.length})` : v.map((x) => plain(x, d + 1));
    if (v && typeof v === 'object') {
      if (v.$$typeof) return '<element>';
      if (d > 1) return '{…}';
      const o = {}; for (const k of Object.keys(v)) o[k] = plain(v[k], d + 1); return o;
    }
    return v;
  };
  const hooks = (fb) => {
    const out = []; let h = fb.memoizedState;
    while (h) {
      const q = h.queue;
      if (q && 'lastRenderedState' in q) out.push({ kind: 'State', value: plain(h.memoizedState) });
      else if (h.memoizedState && typeof h.memoizedState === 'object' && 'create' in h.memoizedState) out.push({ kind: 'Effect' });
      h = h.next;
    }
    return out;
  };
  const walk = (fb, depth, acc) => {
    while (fb) {
      if (typeof fb.type === 'function') {
        const props = {}; for (const k of Object.keys(fb.memoizedProps || {})) if (k !== 'children') props[k] = plain(fb.memoizedProps[k]);
        acc.push({ depth, name: fb.type.name, key: fb.key, props, hooks: hooks(fb) });
        walk(fb.child, depth + 1, acc);
      } else walk(fb.child, depth, acc);
      fb = fb.sibling;
    }
    return acc;
  };
  return walk(f.child, 0, []);
}

let py = null;
async function server(on) {
  if (on && !py) {
    py = spawn('python3', ['-m', 'http.server', '8000'], { cwd: API, detached: true, stdio: 'ignore' });
    await sleep(700);
  } else if (!on && py) {
    try { process.kill(-py.pid, 'SIGTERM'); } catch (e) {}
    py = null;
    await sleep(500);
  }
}

async function shoot(browser, url, shot, spec) {
  const ctx = await browser.newContext({ viewport: { width: 560, height: 900 }, deviceScaleFactor: 2, locale: 'ko-KR' });
  const page = await ctx.newPage();
  await page.addInitScript(OBSERVE);
  const sh = { console: [], t0: Date.now(), steps: [] };
  page.on('console', async (m) => {
    const rec = { type: m.type(), text: m.text(), t: Date.now() - sh.t0 };
    sh.console.push(rec);
    if (spec.objects) {
      try { rec.obj = await m.args()[0].evaluate((o) => (o && o.$$typeof ? { $$typeof: String(o.$$typeof), type: o.type, key: o.key, props: { ...o.props }, keys: Object.keys(o) } : null)); } catch (e) {}
    }
  });
  page.on('pageerror', (e) => sh.console.push({ type: 'pageerror', text: String(e.message), t: Date.now() - sh.t0 }));
  if (spec.delay) await page.route('**/api/**', async (route) => { await sleep(spec.delay); try { await route.continue(); } catch (e) {} });
  await page.goto(url, { waitUntil: spec.early ? 'domcontentloaded' : 'networkidle' });
  await sleep(spec.early ? 300 : 1000);
  if (spec.wait) await sleep(spec.wait);
  sh.loadMuts = await page.evaluate(() => window.__muts.length);
  sh.loadConsole = sh.console.length;
  for (const st of spec.steps || []) {
    const c0 = sh.console.length;
    await page.evaluate(() => { window.__muts = []; });
    if (st[0] === 'type') await page.locator(st[1]).first().pressSequentially(st[2], { delay: 60 });
    else if (st[0] === 'typekeys') { await page.locator(st[1]).first().click(); await page.keyboard.type(st[2], { delay: 120 }); }
    else await page.locator(st[0]).nth(st[1]).click();
    await sleep(900);
    sh.steps.push({ step: st, muts: await page.evaluate(() => window.__muts), console: [c0, sh.console.length] });
  }
  await page.mouse.move(2, 2);
  await sleep(300);
  sh.dom = await page.evaluate(rects);
  if (spec.title) sh.title = await page.title();
  if (spec.fiber) sh.fiber = await page.evaluate(fiberTree);
  await page.screenshot({ path: path.join(SHOTS, shot + '.png'), fullPage: true });
  sh.consoleTotal = sh.console.length;
  sh.console = sh.console.slice(0, 120);
  await ctx.close();
  console.log(' ', shot, sh.console.length, 'console', sh.steps.map((s) => s.muts.length).join(','));
  return sh;
}

(async () => {
  const res = { prettier: execFileSync('prettier', ['--version']).toString().trim(), node: process.version,
                vite: JSON.parse(fs.readFileSync(path.join(PROJ, 'node_modules/vite/package.json'))).version,
                react: JSON.parse(fs.readFileSync(path.join(PROJ, 'node_modules/react/package.json'))).version,
                typescript: strip(execFileSync('npx', ['tsc', '-v'], { cwd: PROJ }).toString().trim()),
                tailwind: JSON.parse(fs.readFileSync(path.join(PROJ, 'node_modules/tailwindcss/package.json'))).version, states: {} };
  async function startProc(args) {
    const dev = spawn('npm', args, { cwd: PROJ, detached: true, env: { ...process.env, FORCE_COLOR: '0' } });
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
  for (const [name, spec0] of Object.entries(SC)) {
    if (ONLY && !ONLY.includes(name)) continue;
    const src = path.join(PROJ, 'src');
    for (const d of ['components', 'data']) fs.rmSync(path.join(src, d), { recursive: true, force: true });
    const st = { files: {}, prettierError: {} };
    for (const f of spec0.files) {
      const to = path.join(src, f);
      fs.mkdirSync(path.dirname(to), { recursive: true });
      fs.copyFileSync(path.join(PAGES, name, f), to);
      const r = spawnSync('prettier', ['--write', to]);
      if (r.status !== 0) st.prettierError[f] = strip(r.stderr.toString());
      st.files[f] = fs.readFileSync(to, 'utf8');
    }
    fs.rmSync(path.join(PROJ, 'node_modules/.tmp'), { recursive: true, force: true });
    const t = spawnSync('npx', ['tsc', '-p', 'tsconfig.app.json', '--pretty', 'false'], { cwd: PROJ });
    st.tsc = strip(t.stdout.toString() + t.stderr.toString()).trim();
    st.shots = {};
    const devShots = Object.entries(spec0.shots).filter(([, s]) => !s.prod);
    const prodShots = Object.entries(spec0.shots).filter(([, s]) => s.prod);
    if (devShots.length) {
      const dv = await startProc(['run', 'dev', '--', '--port', '5173', '--strictPort']);
      for (const [shot, spec] of devShots) {
        const menus = path.join(API, 'api', 'menus.json');
        if (spec.api === 'missing') fs.renameSync(menus, menus + '.off');
        await server(spec.server !== 'off');
        try { st.shots[shot] = await shoot(browser, 'http://localhost:5173/', shot, spec); }
        finally { if (spec.api === 'missing') fs.renameSync(menus + '.off', menus); }
      }
      st.devLog = strip(dv.out());
      await stop(dv);
    }
    if (prodShots.length) {
      const b = spawnSync('npm', ['run', 'build'], { cwd: PROJ });
      st.build = strip(b.stdout.toString() + b.stderr.toString());
      const pv = await startProc(['run', 'preview', '--', '--port', '4173', '--strictPort']);
      for (const [shot, spec] of prodShots) { await server(true); st.shots[shot] = await shoot(browser, 'http://localhost:4173/', shot, spec); }
      st.previewLog = strip(pv.out());
      await stop(pv);
    }
    await server(false);
    res.states[name] = st;
    console.log(name, st.tsc ? 'tsc✗ ' + st.tsc.slice(0, 120) : '');
  }
  await browser.close();
  fs.writeFileSync(path.join(OUT, 'res.json'), JSON.stringify(res, null, 1));
})();
