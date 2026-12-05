#!/usr/bin/env python3
"""Patch the single-file game with a "search questions" browser.

Adds:
  * a Search questions entry in the hamburger menu and the settings panel
  * a full-screen dialog listing every prompt in the bank
  * live filtering by question text, answer text or id
  * per-question answer lists you can search, click to tick off, and play
    through as a mini round (your answers are checked with the game's own
    matcher, so aliases and typos behave exactly like a real dive)

The script is idempotent: running it twice is a no-op. Run it after
tools/build_bank.py so the injected bank is the one that gets browsed.

Usage:  python3 tools/patch_search.py [--dry-run]
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HTML = os.path.join(ROOT, "jlSQ5K1m_ScyVFaCPHHpnRIl8pkr2xUbeyb0dTrMKd4.html")

# ---------------------------------------------------------------- css
CSS = (
    '.search-tools{display:flex;gap:8px;margin:0 0 6px}'
    '.search-tools input{flex:1;min-width:0;background:#0b192a;border:1px solid #354c68;'
    'padding:9px 11px;color:var(--foam);font-size:19px}'
    '.search-tools input::placeholder{color:#5f7a99}'
    '.search-count{color:var(--muted);font-size:15px;margin:0 0 14px;letter-spacing:.04em}'
    '.question-list{list-style:none;margin:0;padding:0}'
    '.question-list>li{border-bottom:1px solid #26374e}'
    '.question-button{display:flex;align-items:center;gap:12px;width:100%;text-align:left;'
    'padding:13px 0;background:none;border:0;color:var(--foam);font-size:19px;line-height:1.25}'
    '.question-button:hover{color:var(--cyan)}'
    '.question-button .q-text{flex:1}'
    '.question-button .q-count{color:var(--muted);font-size:16px;flex:none}'
    '.question-button .q-sign{color:var(--muted);font-size:22px;flex:none;width:14px;text-align:center}'
    '.q-tiers{display:flex;gap:2px;flex:none;align-items:center;width:36px;justify-content:flex-end}'
    '.q-tiers i{display:block;width:4px;height:16px}'
    '.question-button:hover .q-count{color:var(--cyan)}'
    '.question-body{padding:0 0 16px}'
    '.question-meta{display:flex;align-items:center;gap:10px;flex-wrap:wrap;margin:0 0 8px;'
    'color:var(--muted);font-size:15px}'
    '.question-meta .quiet{padding:4px 10px;font-size:15px}'
    '.answer-tally{color:var(--cyan)}'
    '.tier-legend{display:flex;flex-wrap:wrap;gap:6px 12px;margin:0 0 10px;font-size:14px;'
    'color:var(--muted)}'
    '.tier-legend span{display:flex;align-items:center;gap:5px}'
    '.tier-legend i{width:9px;height:9px;display:block}'
    '.browse-list{list-style:none;padding:6px 8px;margin:0;max-height:46dvh;overflow:auto;'
    'background:#0b17254d}'
    '.browse-list li{display:flex;align-items:baseline;gap:8px;padding:5px 4px;'
    'border-bottom:1px solid #7d93b817;font-size:17px;line-height:1.3}'
    '.browse-list li[hidden]{display:none}'
    '.browse-list button.answer-hit{flex:1;display:flex;align-items:baseline;gap:8px;'
    'text-align:left;background:none;border:0;color:inherit;font:inherit;padding:0}'
    '.browse-list button.answer-hit:hover{text-decoration:underline}'
    '.browse-list li.found{background:#123c2c;box-shadow:inset 2px 0 0 #3ddc97}'
    '.browse-list li.found .hit-mark{color:#3ddc97}'
    '.hit-mark{width:14px;flex:none;color:#39506c}'
    '.browse-name{flex:1}'
    '.browse-name small{display:block;color:var(--muted);font-size:14px;margin-top:2px}'
    '.browse-value{color:var(--muted);font-size:14px;flex:none}'
    '.browse-list li .tier-dot{width:9px;height:9px;flex:none;margin-top:4px}'
    '.browse-empty{color:var(--muted);font-size:16px;padding:10px 2px}'
    '.search-actions{display:flex;gap:8px;flex-wrap:wrap;margin:16px 0 0}'
    '.search-actions>*{flex:1;min-width:120px}'
    '.search-note{color:var(--muted);font-size:15px;line-height:1.45;margin:12px 0 0}'
    '@media (max-width:520px){.panel.search-panel{max-width:none;width:100vw;height:100dvh;'
    'max-height:100dvh;border:0;padding:22px 16px 30px}}'
)

# ---------------------------------------------------------------- markup
BUTTON = ('<button data-action="search">⌕ Search questions</button>')
SETTINGS_LINK = ('<p class="rule">EVERY QUESTION</p>'
                 '<button class="quiet" data-action="search">⌕ Search questions →</button>'
                 '<p class="muted" id="search-hint">Browse every prompt, see all of its accepted '
                 'answers and play any of them.</p>')


def dialog(n_prompts, n_answers):
    return (
        '<dialog id="search-dialog" class="panel search-panel">'
        '<button class="close" data-close aria-label="Close search">×</button>'
        '<p class="eyebrow">EVERY QUESTION IN THE BANK</p>'
        '<h2>Search questions</h2>'
        '<div class="search-tools">'
        '<input id="question-search" type="search" autocomplete="off" '
        'placeholder="search a question or an answer…" '
        'aria-label="Search questions and answers">'
        '</div>'
        f'<p class="search-count" id="question-count">{n_prompts} questions · '
        f'{n_answers:,} answers</p>'
        '<ul class="question-list" id="question-list"></ul>'
        '<p class="search-note">Tap a question to see every answer it accepts. '
        'Click an answer to tick it off — or play the question as a mini round and '
        'your answers are checked exactly like a real dive.</p>'
        '<div class="search-actions">'
        '<button class="quiet" id="browse-random">▷ Play a random question</button>'
        '<button class="quiet" data-action="search-close">Close</button>'
        '</div>'
        '</dialog>'
    )

# ---------------------------------------------------------------- script
SCRIPT = r'''
<script>
(() => {
  "use strict";
  var bank = null;
  function api() { return window.__okSearchApi || null; }
  function prompts() {
    if (!bank) {
      var a = api();
      if (a && Array.isArray(a.bank())) bank = a.bank();
    }
    return bank;
  }
  function tiers() {
    var a = api();
    if (a && a.tiers) return a.tiers;
    return window.T || {};
  }
  var ge = function (s) {
    return String(s == null ? "" : s).normalize("NFKD").replace(/[\u0300-\u036f]/g, "")
      .toLowerCase().replace(/&/g, "and").replace(/[^a-z0-9]/g, "");
  };
  var timer = null, PLAY = null, FOUND = {}, LAST = null;

  function el(id) { return document.getElementById(id); }
  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  function tierKey(t) {
    return String(t || "").toLowerCase().replace(/[^a-z]/g, "");
  }
  function dot(t) {
    var k = tierKey(t);
    return '<i class="tier-dot" style="background:' + ((tiers()[k] || {}).color || "#43556b") + '"></i>';
  }
  function tierName(t) {
    var k = tierKey(t);
    return (tiers()[k] || {}).name || t || "";
  }
  function plural(n, word) { return n + " " + word + (n === 1 ? "" : "s"); }

  // ---- matching: use the game's own matcher when we can reach it
  function matcher() {
    var a = api();
    if (a && typeof a.matcher === "function") {
      return function (typed, answers) { return a.matcher(typed, answers); };
    }
    return function (typed, answers) {
      var q = ge(typed);
      if (!q) return null;
      for (var i = 0; i < answers.length; i++) {
        var a = answers[i];
        if (ge(a.answer) === q) return a;
        var al = a.aliases || [];
        for (var j = 0; j < al.length; j++) if (ge(al[j]) === q) return a;
      }
      return null;
    };
  }

  // ---- state for the current open question
  function foundFor(p) {
    if (!FOUND[p.id]) FOUND[p.id] = [];
    return FOUND[p.id];
  }
  function newRun(p) {
    return { prompt: p, found: foundFor(p), typed: [], score: 0, started: Date.now(), done: false };
  }

  function openDialog(initial) {
    var d = el("search-dialog");
    if (!d) return false;
    var a = api();
    if (a && typeof a.open === "function") a.open("search-dialog");
    else if (d.showModal) d.showModal();
    else d.setAttribute("open", "");
    render();
    var input = el("question-search");
    if (initial != null) { input.value = initial; render(); }
    setTimeout(function () { try { input.focus({ preventScroll: true }); } catch (e) {} }, 40);
    return true;
  }

  function render() {
    var list = el("question-list");
    var q = el("question-search").value.trim().toLowerCase();
    var gq = ge(q);
    var all = prompts();
    if (!list) return;
    if (!all) { list.innerHTML = '<li class="browse-empty">Question bank not loaded.</li>'; return; }
    var hits = [];
    all.forEach(function (p, i) {
      var inText = !q || p.text.toLowerCase().indexOf(q) >= 0;
      var inId = !q || p.id.toLowerCase().indexOf(q) >= 0;
      var inAns = false;
      if (gq) {
        for (var k = 0; k < p.answers.length && !inAns; k++) {
          var a = p.answers[k];
          if (ge(a.answer).indexOf(gq) >= 0) inAns = true;
          else if (a.aliases) for (var j = 0; j < a.aliases.length; j++)
            if (ge(a.aliases[j]).indexOf(gq) >= 0) { inAns = true; break; }
        }
      }
      if (inText || inId || inAns) hits.push([p, i]);
    });
    var total = all.reduce(function (s, p) { return s + p.answers.length; }, 0);
    el("question-count").textContent = q
      ? plural(hits.length, "question") + " match · " + total.toLocaleString("en-GB") + " answers in the bank"
      : all.length + " questions · " + total.toLocaleString("en-GB") + " answers";
    if (!hits.length) {
      list.innerHTML = '<li class="browse-empty">Nothing matches “' + esc(q) + '”. Try a shorter word.</li>';
      return;
    }
    list.innerHTML = hits.map(function (h) {
      var p = h[0], i = h[1];
      return '<li><button class="question-button" data-q="' + i + '" aria-expanded="false">' +
        '<span class="q-sign">+</span><span class="q-text">' + esc(p.text) + '</span>' +
        '<span class="q-count">' + (foundFor(p).length ? foundFor(p).length + "/" : "") +
        p.answers.length + '</span>' +
        '<span class="q-tiers">' + tierStrip(p) + '</span></button>' +
        '<div class="question-body" hidden></div></li>';
    }).join("");
    if (PLAY) expand(PLAY.prompt, true);
  }

  function tierStrip(p) {
    var seen = {}, order = [];
    p.answers.forEach(function (a) {
      var k = tierKey(a.tier);
      if (!seen[k]) { seen[k] = 0; order.push(k); }
      seen[k] += 1;
    });
    return order.map(function (k) {
      var meta = tiers()[k] || {};
      return '<i style="background:' + (meta.color || "#43556b") + '" title="' +
        esc(meta.name || k) + ': ' + seen[k] + ' answers"></i>';
    }).join("");
  }

  function bankIndex(p) {
    // the prompt id is stable; indexOf fails for cloned objects
    var i = prompts().indexOf(p);
    if (i >= 0) return i;
    for (var k = 0; k < prompts().length; k++) if (prompts()[k].id === p.id) return k;
    return -1;
  }

  function expand(p, keep) {
    var idx = bankIndex(p);
    var btn = document.querySelector('#question-list .question-button[data-q="' + idx + '"]');
    if (!btn) return;
    var li = btn.parentElement;
    var body = li.querySelector(".question-body");
    // the row may have been rebuilt since the click, so track the last target
    var open = !body.hidden && LAST === p.id;
    if (open && keep !== true) {
      body.hidden = true; btn.setAttribute("aria-expanded", "false");
      btn.querySelector(".q-sign").textContent = "+";
      LAST = null;
      return;
    }
    LAST = p.id;
    btn.setAttribute("aria-expanded", "true");
    btn.querySelector(".q-sign").textContent = "−";
    body.hidden = false;
    if (!PLAY || PLAY.prompt.id !== p.id) PLAY = newRun(p);
    drawBody(body);
    if (body.scrollIntoView) body.scrollIntoView({ block: "nearest" });
  }


  function drawBody(body) {
    var p = PLAY.prompt;
    var idx = bankIndex(p);
    var prevFilter = el("answer-filter-" + idx);
    var run = PLAY;
    var found = run.found;
    var tierMap = {}, order = [];
    p.answers.forEach(function (a) {
      var k = tierKey(a.tier);
      if (!(k in tierMap)) { tierMap[k] = a.tier; order.push(k); }
    });
    var legend = order.map(function (k) {
      return '<span>' + dot(tierMap[k]) + tierName(tierMap[k]) + '</span>';
    }).join("");
    var filterText = prevFilter ? prevFilter.value : "";
    var q = ge(filterText);
    var rows = p.answers.map(function (a) {
      var hit = found.indexOf(a.answer) >= 0;
      var match = !q || ge(a.answer).indexOf(q) >= 0 ||
        (a.aliases || []).some(function (x) { return ge(x).indexOf(q) >= 0; });
      var tier = tierMap[tierKey(a.tier)];
      return '<li data-answer="' + esc(a.answer.toLowerCase()) + '"' + (match ? "" : " hidden") +
        (hit ? ' class="found"' : "") + '>' +
        '<span class="hit-mark">' + (hit ? "\u2713" : "\u25cb") + '</span>' +
        dot(a.tier) +
        '<button class="answer-hit" data-answer-name="' + esc(a.answer) + '">' +
        '<span class="browse-name">' + esc(a.answer) +
        (a.aliases && a.aliases.length ? '<small>also: ' + esc(a.aliases.join(", ")) + '</small>' : "") +
        '</span><span class="browse-value">' + (tier ? "+" + tiers()[tierKey(tier)].score : "") +
        '</span></button></li>';
    }).join("");
    body.innerHTML =
      '<div class="tier-legend">' + legend + '</div>' +
      '<div class="search-tools"><input id="answer-filter-' + idx + '" class="answer-filter" ' +
      'type="search" autocomplete="off" value="' + esc(filterText) + '" placeholder="filter ' +
      p.answers.length + ' answers…" aria-label="Filter answers for this question"></div>' +
      '<ul class="browse-list" id="browse-list-' + idx + '">' + rows + '</ul>' +
      '<div class="question-meta"><span class="answer-tally" id="tally-' + idx + '">' +
      found.length + ' / ' + p.answers.length + ' found</span>' +
      '<span>·</span><span>tap an answer to tick it off</span></div>' +
      '<div class="search-tools"><input id="try-' + idx + '" class="try-answer" ' +
      'type="text" autocomplete="off" placeholder="type an answer to check it…" ' +
      'aria-label="Try an answer for this question"></div>' +
      '<p class="search-note" id="try-status-' + idx + '" role="status"></p>' +
      '<div class="search-actions"><button class="quiet" data-play="' + idx + '">' +
      '▷ Play this question</button>' +
      '<button class="quiet" data-clear="' + idx + '">↺ Clear my ticks</button></div>';
  }

  function refreshTally() {
    var p = PLAY.prompt, i = bankIndex(p);
    var t = el("tally-" + i);
    if (t) t.textContent = PLAY.found.length + " / " + p.answers.length + " found";
    var badge = document.querySelector('#question-list .question-button[data-q="' + i + '"] .q-count');
    if (badge) badge.textContent = (PLAY.found.length ? PLAY.found.length + "/" : "") + p.answers.length;
  }

  function toggleAnswer(name) {
    var p = PLAY.prompt;
    var idx = PLAY.found.indexOf(name);
    if (idx >= 0) PLAY.found.splice(idx, 1); else PLAY.found.push(name);
    var i = bankIndex(p);
    var li = document.querySelector('#browse-list-' + i + ' button[data-answer-name="' +
      (window.CSS && CSS.escape ? CSS.escape(name) : name.replace(/"/g, '\\"')) + '"]');
    if (li) {
      var row = li.closest("li");
      var hit = PLAY.found.indexOf(name) >= 0;
      row.classList.toggle("found", hit);
      row.querySelector(".hit-mark").textContent = hit ? "✓" : "○";
    }
    refreshTally();
  }

  function tryAnswer(value) {
    var p = PLAY.prompt, i = bankIndex(p);
    var status = el("try-status-" + i);
    var found = matcher()(value, p.answers);
    var tier = found ? (tiers())[tierKey(found.tier)] : null;
    if (!found) {
      status.innerHTML = '\u2715 \u201c' + esc(value) + '\u201d is not an accepted answer here.';
      return;
    }
    var already = PLAY.found.indexOf(found.answer) >= 0;
    if (!already) PLAY.found.push(found.answer);
    refreshTally();
    var row = document.querySelector('#browse-list-' + i + ' li[data-answer="' +
      esc(found.answer.toLowerCase()) + '"]');
    if (row) { row.classList.add("found"); row.querySelector(".hit-mark").textContent = "✓"; }
    status.innerHTML = (already ? "✓ already ticked — " : "✓ accepted — ") +
      '<b style="color:var(--cyan)">' + esc(found.answer) + "</b> · " +
      esc(tier ? tier.name : found.tier) + (tier ? " · +" + tier.score : "") +
      (found.aliases && found.aliases.length ? ' <small>(also: ' + esc(found.aliases.join(", ")) + ")</small>" : "");
    el("try-" + i).value = "";
  }

  // ---- mini round: run the question with the real 25s clock and the real matcher
  function startPlay(i) {
    var p = prompts()[i];
    FOUND[p.id] = [];
    PLAY = newRun(p);
    var secs = 25, left = secs;
    var body = document.querySelector("#question-list .question-button[data-q='" + i + "']")
      ?.parentElement.querySelector(".question-body");
    if (!body) return;
    var answers = p.answers;
    function panel() {
      body.innerHTML =
        '<p class="question-meta"><strong style="font-size:22px;color:var(--foam)">' + esc(p.text) +
        '</strong></p>' +
        '<div class="search-tools"><input id="play-input" type="text" autocomplete="off" ' +
        'placeholder="type an answer and press enter…" aria-label="Your answer"></div>' +
        '<div class="question-meta"><span id="play-clock" class="answer-tally">' + left +
        's</span><span>·</span><span id="play-score">0 found</span>' +
        '<span>·</span><button class="quiet" id="play-stop">■ End round</button></div>' +
        '<ul class="browse-list" id="play-list"></ul>' +
        '<p class="search-note" id="play-status" role="status">25 seconds on the clock, ' +
        'same scoring as a real dive. Every answer you find is listed below.</p>';
      el("play-input").focus({ preventScroll: true });
      renderFound();
    }
    function renderFound() {
      var list = el("play-list");
      if (!list) return;
      list.innerHTML = PLAY.found.length ? PLAY.found.map(function (name) {
        var a = answers.find(function (x) { return x.answer === name; }) || { answer: name, tier: "rare" };
        var t = (tiers())[tierKey(a.tier)] || {};
        return '<li class="found"><span class="hit-mark">✓</span>' + dot(a.tier) +
          '<span class="browse-name">' + esc(a.answer) + '</span>' +
          '<span class="browse-value">+' + (t.score || 0) + '</span></li>';
      }).join("") : '<li class="browse-empty">Nothing yet — go on.</li>';
      el("play-score").textContent = PLAY.found.length + " found";
    }
    function guess(value) {
      if (!value.trim() || PLAY.done) return;
      var found = matcher()(value, answers);
      var status = el("play-status");
      if (!found) { status.innerHTML = '✕ “' + esc(value.trim()) + '” — not one of them.'; return; }
      if (PLAY.found.indexOf(found.answer) >= 0) {
        status.innerHTML = '↺ already got <b>' + esc(found.answer) + '</b>';
        return;
      }
      PLAY.found.push(found.answer);
      var t = (tiers())[tierKey(found.tier)] || {};
      status.innerHTML = '✓ <b style="color:var(--cyan)">' + esc(found.answer) + "</b> · " +
        esc(t.name || found.tier) + " · +" + (t.score || 0);
      renderFound();
    }
    function stop() {
      if (PLAY.done) return;
      PLAY.done = true;
      clearInterval(timer);
      var total = PLAY.found.reduce(function (s, name) {
        var a = answers.find(function (x) { return x.answer === name; });
        var t = (tiers())[tierKey(a && a.tier)] || {};
        return s + (t.score || 0);
      }, 0);
      body.innerHTML =
        '<p class="question-meta"><strong style="font-size:22px;color:var(--foam)">' + esc(p.text) +
        '</strong></p><p class="rule">ROUND OVER · ' + PLAY.found.length + " / " +
        answers.length + ' ANSWERS · ' + total + ' PTS</p>' +
        '<ul class="browse-list">' + PLAY.found.map(function (name) {
          var a = answers.find(function (x) { return x.answer === name; }) || { answer: name };
          var t = (tiers())[tierKey(a.tier)] || {};
          return '<li class="found"><span class="hit-mark">✓</span>' + dot(a.tier) +
            '<span class="browse-name">' + esc(a.answer) + '</span>' +
            '<span class="browse-value">+' + (t.score || 0) + '</span></li>';
        }).join("") + "</ul>" +
        '<details><summary class="quiet" style="display:block;margin-top:12px">show every answer (' +
        answers.length + ")</summary>" + answerTable(p) + "</details>" +
        '<div class="search-actions">' +
        '<button class="quiet" data-play="' + i + '">▷ Play again</button>' +
        '<button class="quiet" data-clear="' + i + '">↺ Back to browse</button></div>';
    }
    PLAY.stop = stop;
    panel();
    clearInterval(timer);
    timer = setInterval(function () {
      left -= 1;
      var c = el("play-clock");
      if (c) c.textContent = Math.max(0, left) + "s";
      if (left <= 0) { clearInterval(timer); stop(); }
    }, 1000);
    body._guess = guess;
  }

  function answerTable(p) {
    return '<ul class="browse-list">' + p.answers.map(function (a) {
      var t = (tiers())[tierKey(a.tier)] || {};
      return '<li>' + dot(a.tier) + '<span class="browse-name">' + esc(a.answer) +
        (a.aliases && a.aliases.length ? '<small>also: ' + esc(a.aliases.join(", ")) + "</small>" : "") +
        '</span><span class="browse-value">+' + (t.score || 0) + "</span></li>";
    }).join("") + "</ul>";
  }

  function setCounts() {
    var link = document.querySelector('[data-action="search"][data-count]');
    if (link) link.dataset.count = prompts() ? prompts().length : "";
  }

  // ---- events
  document.addEventListener("click", function (e) {
    var b;
    if ((b = e.target.closest(".question-button"))) {
      var idx = Number(b.dataset.q);
      expand(prompts()[idx]);
      return;
    }
    if ((b = e.target.closest("[data-answer-name]"))) { toggleAnswer(b.dataset.answerName); return; }
    if ((b = e.target.closest("[data-play]"))) { startPlay(Number(b.dataset.play)); return; }
    if ((b = e.target.closest("[data-clear]"))) {
      clearInterval(timer);
      var cp = prompts()[Number(b.dataset.clear)];
      FOUND[cp.id] = [];
      PLAY = newRun(cp);
      expand(PLAY.prompt);
      return;
    }
    if (e.target.closest("#browse-random")) {
      var all = prompts();
      var pick = Math.floor(Math.random() * all.length);
      el("question-search").value = "";
      render();
      startPlay(pick);
      return;
    }
    if (e.target.closest("#play-stop")) { PLAY && PLAY.stop && PLAY.stop(); return; }
    if (e.target.closest('[data-action="search"]')) {
      e.preventDefault();
      openDialog();
    }
  });

  document.addEventListener("input", function (e) {
    if (e.target.id === "question-search") { render(); return; }
    if (e.target.classList.contains("answer-filter")) {
      var q = e.target.value.toLowerCase().trim();
      var list = e.target.closest(".question-body").querySelector(".browse-list");
      Array.prototype.forEach.call(list.querySelectorAll("li"), function (li) {
        li.hidden = q && li.dataset.answer.indexOf(q) < 0;
      });
      return;
    }
  });

  document.addEventListener("keydown", function (e) {
    if (e.target.id === "play-input" && e.key === "Enter") {
      var body = e.target.closest(".question-body");
      e.preventDefault();
      if (body && body._guess) body._guess(e.target.value);
      e.target.value = "";
      return;
    }
    if (e.target.classList.contains("try-answer") && e.key === "Enter") {
      e.preventDefault();
      tryAnswer(e.target.value);
    }
  });

  document.addEventListener("close", function (e) {
    if (e.target && e.target.id === "search-dialog") { clearInterval(timer); PLAY = null; }
  }, true);

  function fillCounts() {
    var all = prompts();
    if (!all) return false;
    var total = all.reduce(function (s, p) { return s + p.answers.length; }, 0);
    var hint = document.getElementById("search-hint");
    if (hint) hint.textContent = "Browse all " + all.length + " prompts and " +
      total.toLocaleString("en-GB") + " answers, and play any of them.";
    var head = document.querySelector("#search-dialog .search-count");
    if (head) head.textContent = all.length + " questions · " +
      total.toLocaleString("en-GB") + " answers · " +
      all.reduce(function (s, p) { return s + (p.answers.length >= 300 ? 1 : 0); }, 0) + " at the 300 cap";
    return true;
  }
  var tries = 0;
  (function waitForBank() {
    if (fillCounts() || tries > 40) return;
    tries += 1;
    setTimeout(waitForBank, 150);
  })();

  window.__okSearch = { open: openDialog };
})();
</script>
'''


def build_dialog_counts(bank_prompts, bank_answers):
    return dialog(bank_prompts, bank_answers)


def main():
    dry = "--dry-run" in sys.argv
    src = open(HTML, encoding="utf-8").read()
    if 'id="search-dialog"' in src:
        print("search dialog already present - nothing to do")
        return
    changed = 0

    # 1. menu entry, right after the logbook link
    old = '<button data-action="logbook">⟲ My logbook</button>'
    assert src.count(old) == 1, "logbook menu button not found"
    src = src.replace(old, old + BUTTON)
    changed += 1

    # 2. settings panel shortcut (counts filled in later from the real bank)
    old2 = '<p class="rule">YOUR LOGBOOK</p>'
    assert src.count(old2) == 1
    src = src.replace(old2, SETTINGS_LINK.replace("{n}", "242") + old2)
    changed += 1

    # 3. css
    hook = '.search-answers{'
    i = src.index(hook)
    src = src[:i] + CSS + src[i:]
    changed += 1

    # 4. dialog markup before the logbook dialog
    anchor = '<dialog id="logbook-dialog"'
    src = src.replace(anchor, dialog(242, 47415) + "\n  " + anchor, 1)
    changed += 1

    # 5. expose the bank / matcher / dialog helper to the search panel
    inner_anchor = "window.__okOpenDialog=_;})();"
    assert src.count(inner_anchor) == 1, "game bootstrap tail not found"
    src = src.replace(inner_anchor, "window.__okOpenDialog=_;window.__okSearchApi={bank:()=>ae,matcher:Ue,tiers:T,open:_};})();")
    changed += 1

    # 6. script just before </body>
    src = src.replace("</body>", SCRIPT + "</body>", 1)
    changed += 1

    if dry:
        print("dry run ok -", changed, "edits")
        return
    open(HTML, "w", encoding="utf-8").write(src)
    print("patched", HTML, "-", changed, "edits")


if __name__ == "__main__":
    main()
