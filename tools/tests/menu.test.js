const fs = require('fs');
const { JSDOM, VirtualConsole } = require('jsdom');
const path = require('path');
const ROOT = path.resolve(__dirname, '..', '..');
const html = fs.readFileSync(path.join(ROOT, 'jlSQ5K1m_ScyVFaCPHHpnRIl8pkr2xUbeyb0dTrMKd4.html'), 'utf8');
const vc = new VirtualConsole(); const logs = [];
vc.on('jsdomError', e => logs.push('err: ' + (e.message || e)));
function fakeCtx() {
  const grad = { addColorStop() {} };
  return new Proxy({}, {
    get(t, k) { if (k in t) return t[k]; if (k === 'canvas') return { width: 800, height: 600 };
      return (t[k] = function () { if (String(k).startsWith('create')) return grad; return undefined; }); },
    set(t, k, v) { t[k] = v; return true; }
  });
}
const dom = new JSDOM(html, { runScripts: 'dangerously', pretendToBeVisual: true, virtualConsole: vc, url: 'http://localhost/',
  beforeParse(win) {
    win.HTMLCanvasElement.prototype.getContext = () => fakeCtx();
    win.matchMedia = q => ({ matches: false, media: q, addEventListener() {}, removeEventListener() {} });
    win.ResizeObserver = class { observe() {} unobserve() {} disconnect() {} };
    win.IntersectionObserver = class { observe() {} unobserve() {} disconnect() {} };
    win.scrollTo = function () {};
    win.HTMLElement.prototype.scrollIntoView = function () {};
    win.HTMLDialogElement.prototype.showModal = function () { this.setAttribute('open', ''); };
    win.HTMLDialogElement.prototype.close = function () { this.removeAttribute('open'); };
  } });
const w = dom.window;
w.fetch = () => Promise.reject(new Error('offline'));
setTimeout(() => {
  const ok = [], fail = [];
  const t = (n, c, x) => (c ? ok : fail).push(n + (x ? ' :: ' + x : ''));
  try {
    // open the hamburger menu, click "Search questions"
    w.document.getElementById('menu-btn').dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
    const menu = w.document.getElementById('menu-dialog');
    t('menu open', menu.hasAttribute('open'));
    const menuSearch = menu.querySelector('[data-action="search"]');
    t('menu entry present', !!menuSearch, menuSearch && menuSearch.textContent);
    menuSearch.dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
    t('menu closes', !menu.hasAttribute('open'));
    t('search opens', w.document.getElementById('search-dialog').hasAttribute('open'));
    // close, then use the settings shortcut
    w.document.querySelector('#search-dialog .close').dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
    w.document.getElementById('settings-btn').dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
    const set = w.document.getElementById('settings-dialog');
    const setSearch = set.querySelector('[data-action="search"]');
    t('settings shortcut', !!setSearch, setSearch && setSearch.textContent);
    setSearch.dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
    t('opens from settings', w.document.getElementById('search-dialog').hasAttribute('open'));
    // random question
    w.document.getElementById('browse-random').dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
    t('random plays', !!w.document.getElementById('play-input'), w.document.querySelector('#search-dialog .rule') && w.document.querySelector('#search-dialog .rule').textContent);
    // escape closes cleanly via the game helper
    w.__okOpenDialog('search-dialog');
    t('reopen ok', w.document.getElementById('search-dialog').hasAttribute('open'));
    t('no errors', logs.length === 0, logs.slice(0, 2).join(' | '));
  } catch (e) { fail.push('EXC ' + e.message + ' @ ' + (e.stack || '').split('\n')[1]); }
  console.log('PASS ' + ok.length + '\n' + ok.map(x => '  ✓ ' + x).join('\n'));
  console.log('FAIL ' + fail.length + '\n' + fail.map(x => '  ✗ ' + x).join('\n'));
  if (fail.length) process.exitCode = 1;
  setTimeout(() => { w.close(); process.exit(0); }, 50);
}, 900);
