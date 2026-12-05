const fs = require('fs');
const { JSDOM, VirtualConsole } = require('jsdom');
const path = require('path');
const ROOT = path.resolve(__dirname, '..', '..');
const html = fs.readFileSync(path.join(ROOT, 'jlSQ5K1m_ScyVFaCPHHpnRIl8pkr2xUbeyb0dTrMKd4.html'), 'utf8');
const vc = new VirtualConsole();
const logs = [];
vc.on('jsdomError', e => logs.push('err: ' + (e.message || e)));
function fakeCtx() {
  const grad = { addColorStop() {} };
  const handler = {
    get(t, k) {
      if (k in t) return t[k];
      if (k === 'canvas') return { width: 800, height: 600 };
      return (t[k] = function () {
        if (String(k).startsWith('create')) return grad;
        if (k === 'getImageData') return { data: new Uint8ClampedArray(4) };
        if (k === 'measureText') return { width: 10 };
        return undefined;
      });
    },
    set(t, k, v) { t[k] = v; return true; }
  };
  return new Proxy({}, handler);
}
const dom = new JSDOM(html, {
  runScripts: 'dangerously', pretendToBeVisual: true, virtualConsole: vc, url: 'http://localhost/',
  beforeParse(win) {
    win.HTMLCanvasElement.prototype.getContext = function () { return fakeCtx(); };
    win.matchMedia = function (q) { return { matches: false, media: q, addEventListener() {}, removeEventListener() {} }; };
    win.ResizeObserver = class { observe() {} unobserve() {} disconnect() {} };
    win.IntersectionObserver = class { observe() {} unobserve() {} disconnect() {} };
    win.scrollTo = function () {};
    win.HTMLDialogElement.prototype.showModal = function () { this.setAttribute('open', ''); };
    win.HTMLDialogElement.prototype.close = function () { this.removeAttribute('open'); };
  }
});
const w = dom.window;
const click = el => el.dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
w.fetch = () => Promise.reject(new Error('offline'));
setTimeout(() => {
  const ok = [];
  const fail = [];
  const t = (name, cond, extra) => (cond ? ok : fail).push(name + (extra ? ' :: ' + extra : ''));
  try {
    t('api exposed', !!w.__okSearchApi);
    const b = w.__okSearchApi.bank();
    t('bank length', b.length === 242, b.length);
    w.__okSearch.open();
    const dlg = w.document.getElementById('search-dialog');
    t('dialog open', dlg.hasAttribute('open'));
    const list = w.document.getElementById('question-list');
    t('all rows', list.querySelectorAll('li').length === 242, list.querySelectorAll('li').length);
    const count0 = w.document.getElementById('question-count').textContent;
    t('count text', /242 questions/.test(count0), count0);
    const input = w.document.getElementById('question-search');
    input.value = 'pokemon';
    input.dispatchEvent(new w.Event('input', { bubbles: true }));
    const hits = [...list.querySelectorAll('.question-button .q-text')].map(x => x.textContent);
    t('search hits', hits.length >= 3, JSON.stringify(hits.slice(0, 5)));
    // search by answer text
    input.value = 'pikachu';
    input.dispatchEvent(new w.Event('input', { bubbles: true }));
    const ansHits = [...list.querySelectorAll('.question-button .q-text')].map(x => x.textContent);
    t('answer search hits', ansHits.length >= 1, JSON.stringify(ansHits.slice(0, 3)));
    // expand
    const btn = list.querySelector('.question-button');
    btn.dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
    const body = btn.parentElement.querySelector('.question-body');
    t('expanded', !body.hidden);
    const rows = body.querySelectorAll('.browse-list li').length;
    t('answer rows', rows > 100, rows);
    t('legend', body.querySelector('.tier-legend').children.length >= 3);
    t('tally', /0 \/ \d+ found/.test(body.querySelector('.answer-tally').textContent), body.querySelector('.answer-tally').textContent);
    // tick
    body.querySelector('button.answer-hit').dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
    t('tick updates tally', /^1 \//.test(body.querySelector('.answer-tally').textContent), body.querySelector('.answer-tally').textContent);
    t('tick marks row', body.querySelectorAll('li.found').length === 1);
    // untick
    body.querySelector('button.answer-hit').dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
    t('untick', /^0 \//.test(body.querySelector('.answer-tally').textContent));
    // try answer
    const ti = body.querySelector('.try-answer');
    ti.value = 'zzzz-not-real';
    ti.dispatchEvent(new w.KeyboardEvent('keydown', { key: 'Enter', bubbles: true }));
    t('reject', /not an accepted answer/.test(body.querySelector('[role=status]').textContent), body.querySelector('[role=status]').textContent.trim());
    ti.value = 'pikachu';
    ti.dispatchEvent(new w.KeyboardEvent('keydown', { key: 'Enter', bubbles: true }));
    const st = body.querySelector('[role=status]').textContent.trim();
    t('accept + tier', /accepted/.test(st) && /Pikachu/.test(st), st);
    // filter
    const af = body.querySelector('.answer-filter');
    af.value = 'chu';
    af.dispatchEvent(new w.Event('input', { bubbles: true }));
    const vis = [...body.querySelectorAll('.browse-list li')].filter(li => !li.hidden).length;
    t('filter narrows', vis > 0 && vis < rows, vis + '/' + rows);
    // mini round
    body.querySelector('[data-play]').dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
    const pin = w.document.getElementById('play-input');
    t('round started', !!pin, w.document.getElementById('play-clock').textContent);
    pin.value = 'notarealanswer';
    pin.dispatchEvent(new w.KeyboardEvent('keydown', { key: 'Enter', bubbles: true }));
    t('round reject', /not one of them/.test(w.document.getElementById('play-status').textContent));
    pin.value = 'pikachu';
    pin.dispatchEvent(new w.KeyboardEvent('keydown', { key: 'Enter', bubbles: true }));
    t('round accept', /Pikachu/.test(w.document.getElementById('play-status').textContent), w.document.getElementById('play-status').textContent.trim());
    w.document.getElementById('play-stop').dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
    t('round summary', body.textContent.includes('ROUND OVER'), body.querySelector('.rule') && body.querySelector('.rule').textContent);
    // close + reopen
    w.document.querySelector('#search-dialog .close').dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
    t('closes', !w.document.getElementById('search-dialog').hasAttribute('open'));
    t('settings hint filled', /all 242 prompts and 47,415 answers/.test(w.document.getElementById('search-hint').textContent), w.document.getElementById('search-hint').textContent);
    // ticks persist when collapsing and re-expanding (fresh prompt, so nothing is pre-ticked)
    w.__okSearch.open();
    const inp2 = w.document.getElementById('question-search');
    inp2.value = 'furry';
    inp2.dispatchEvent(new w.Event('input', { bubbles: true }));
    const btn2 = [...w.document.querySelectorAll('#question-list .question-button')]
      .find(b => /furry/i.test(b.querySelector('.q-text').textContent));
    click(btn2);
    let b2 = btn2.parentElement.querySelector('.question-body');
    const before = b2.querySelectorAll('li.found').length;
    const row = [...b2.querySelectorAll('.browse-list li')].find(li => !li.classList.contains('found'));
    click(row.querySelector('button.answer-hit'));
    t('tick applied', b2.querySelectorAll('li.found').length === before + 1);
    t('badge updates', /^1\//.test(btn2.querySelector('.q-count').textContent), btn2.querySelector('.q-count').textContent);
    click(btn2);
    t('collapse', b2.hidden);
    click(btn2);
    b2 = btn2.parentElement.querySelector('.question-body');
    t('ticks persist', b2.querySelectorAll('li.found').length === before + 1,
      'found=' + b2.querySelectorAll('li.found').length + ' tally=' + b2.querySelector('.answer-tally').textContent);
    t('filter persists', (function () {
      const af2 = b2.querySelector('.answer-filter');
      af2.value = 'o'; af2.dispatchEvent(new w.Event('input', { bubbles: true }));
      click(btn2); click(btn2);
      const b3 = btn2.parentElement.querySelector('.question-body');
      return b3.querySelector('.answer-filter').value === 'o';
    })());
    t('no errors', logs.length === 0, logs.slice(0, 2).join(' | '));
  } catch (e) {
    fail.push('EXCEPTION ' + e.message + ' @ ' + (e.stack || '').split('\n')[1]);
  }
  console.log('PASS ' + ok.length + '\n' + ok.map(x => '  ✓ ' + x).join('\n'));
  console.log('FAIL ' + fail.length + '\n' + fail.map(x => '  ✗ ' + x).join('\n'));
  if (fail.length) process.exitCode = 1;
  setTimeout(() => { w.close(); process.exit(0); }, 50);
}, 800);
