/* OM Enterprises — Colour Studio. Pick a room, pick a surface, tap a shade. */
(function () {
  'use strict';
  var d = document, $ = function (s, c) { return (c || d).querySelector(s); }, $$ = function (s, c) { return [].slice.call((c || d).querySelectorAll(s)); };
  var app = $('#studio'); if (!app) return;
  var mr = d.documentElement.lang === 'mr';
  var stage = $('.st-canvas', app), chipsBox = $('.st-surfaces', app), selName = $('.st-sel', app), custom = $('#st-custom', app);
  var tabs = $$('.st-rooms button', app), swatches = $$('.sw', app);
  var NAMES = {}; swatches.forEach(function (s) { NAMES[s.dataset.c.toLowerCase()] = s.dataset.name; });
  var PRESETS = JSON.parse($('#st-presets').textContent);
  var state = {}, room = null, key = null, svg = null, undo = [];

  function load(id) {
    var tpl = $('#room-' + id); if (!tpl) return;
    room = id; stage.innerHTML = tpl.innerHTML; svg = $('svg', stage);
    if (!state[id]) {
      state[id] = { defaults: {} };
      $$('.p', svg).forEach(function (p) { if (!(p.dataset.k in state[id].defaults)) state[id].defaults[p.dataset.k] = p.getAttribute('fill'); });
      state[id].cur = Object.assign({}, state[id].defaults);
    }
    Object.keys(state[id].cur).forEach(function (k) { paint(k, state[id].cur[k], true); });
    undo = [];
    tabs.forEach(function (t) { t.setAttribute('aria-selected', t.dataset.room === id ? 'true' : 'false'); });
    var on = $('.st-rooms button[data-room="' + id + '"]'), bar = on && on.parentElement;
    if (bar && bar.scrollWidth > bar.clientWidth) bar.scrollLeft = on.offsetLeft - (bar.clientWidth - on.offsetWidth) / 2;
    var seen = {}, html = '';
    $$('.p', svg).forEach(function (p) {
      var k = p.dataset.k; if (seen[k]) return; seen[k] = 1;
      html += '<button type="button" data-k="' + k + '"><i style="background:' + state[id].cur[k] + '"></i>' + p.dataset.n + '</button>';
    });
    chipsBox.innerHTML = html;
    select('back' in seen ? 'back' : Object.keys(seen)[0]);
    if (location.hash.slice(1) !== id) history.replaceState(null, '', '#' + id);
  }

  function select(k) {
    key = k;
    $$('.p', svg).forEach(function (p) { p.classList.toggle('sel', p.dataset.k === k); });
    $$('button', chipsBox).forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.k === k ? 'true' : 'false'); });
    var first = $('.p[data-k="' + k + '"]', svg);
    selName.textContent = first ? first.dataset.n : '';
    var c = state[room].cur[k]; custom.value = /^#[0-9a-f]{6}$/i.test(c) ? c : '#ffffff';
    swatches.forEach(function (s) { s.setAttribute('aria-pressed', s.dataset.c.toLowerCase() === (c || '').toLowerCase() ? 'true' : 'false'); });
  }

  function paint(k, c, silent) {
    $$('.p[data-k="' + k + '"]', svg).forEach(function (p) { p.setAttribute('fill', c); });
    if (!silent) { undo.push([k, state[room].cur[k]]); state[room].cur[k] = c; }
    var chip = $('button[data-k="' + k + '"] i', chipsBox); if (chip) chip.style.background = c;
  }

  function apply(c) {
    if (!key) return; paint(key, c);
    swatches.forEach(function (s) { s.setAttribute('aria-pressed', s.dataset.c.toLowerCase() === c.toLowerCase() ? 'true' : 'false'); });
    custom.value = c;
  }

  tabs.forEach(function (t) { t.addEventListener('click', function () { load(t.dataset.room); }); });
  chipsBox.addEventListener('click', function (e) { var b = e.target.closest('button'); if (b) select(b.dataset.k); });
  stage.addEventListener('click', function (e) { var p = e.target.closest('.p'); if (p) select(p.dataset.k); });
  swatches.forEach(function (s) { s.addEventListener('click', function () { apply(s.dataset.c); }); });
  custom.addEventListener('input', function () { apply(custom.value); });

  $$('[data-preset]', app).forEach(function (b) {
    b.addEventListener('click', function () {
      var p = PRESETS[b.dataset.preset], ks = Object.keys(state[room].cur), acc = 0;
      ks.forEach(function (k) {
        var c = p[k] || (k === 'trim' ? '#ffffff' : null);
        if (!c && p.accents && ['back', 'side', 'ceiling', 'floor'].indexOf(k) < 0) c = p.accents[acc++ % p.accents.length];
        if (c) paint(k, c);
      });
      select(key);
    });
  });
  $('[data-act=undo]', app).addEventListener('click', function () { var u = undo.pop(); if (!u) return; paint(u[0], u[1], true); state[room].cur[u[0]] = u[1]; select(key); });
  $('[data-act=reset]', app).addEventListener('click', function () { var df = state[room].defaults; Object.keys(df).forEach(function (k) { paint(k, df[k], true); state[room].cur[k] = df[k]; }); undo = []; select(key); });

  $('[data-act=png]', app).addEventListener('click', function () {
    var clone = svg.cloneNode(true); clone.setAttribute('xmlns', 'http://www.w3.org/2000/svg'); clone.setAttribute('width', 1800); clone.setAttribute('height', 1170);
    $$('.sel', clone).forEach(function (p) { p.classList.remove('sel'); });
    var url = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(new XMLSerializer().serializeToString(clone));
    var im = new Image();
    im.onload = function () {
      var cv = d.createElement('canvas'); cv.width = 1800; cv.height = 1170; var cx = cv.getContext('2d');
      cx.fillStyle = '#fff'; cx.fillRect(0, 0, 1800, 1170); cx.drawImage(im, 0, 0, 1800, 1170);
      cx.fillStyle = 'rgba(28,19,11,.75)'; cx.fillRect(0, 1110, 1800, 60); cx.fillStyle = '#fff'; cx.font = '600 28px Inter, sans-serif';
      cx.fillText('OM Enterprises · Colour Studio · +91 95941 05903', 30, 1150);
      var a = d.createElement('a'); a.download = 'om-colour-studio-' + room + '.png'; a.href = cv.toDataURL('image/png'); d.body.appendChild(a); a.click(); a.remove();
    };
    im.src = url;
  });

  $('[data-act=wa]', app).addEventListener('click', function () {
    var roomName = $('.st-rooms button[data-room="' + room + '"]').textContent.trim();
    var seen = {}, lines = [];
    $$('.p', svg).forEach(function (p) {
      var k = p.dataset.k; if (seen[k]) return; seen[k] = 1;
      var c = state[room].cur[k]; if (c === state[room].defaults[k]) return;
      lines.push('• ' + p.dataset.n + ': ' + (NAMES[c.toLowerCase()] ? NAMES[c.toLowerCase()] + ' (' + c.toUpperCase() + ')' : c.toUpperCase()));
    });
    var head = mr ? 'नमस्कार OM Enterprises, मी Colour Studio मध्ये हे रंग निवडले (' + roomName + '):' : 'Hello OM Enterprises, I picked these colours in the Colour Studio (' + roomName + '):';
    var tail = mr ? 'कृपया योग्य shade आणि कोटेशनबद्दल सांगा.' : 'Please advise on the right shade and a quote.';
    var msg = [head].concat(lines.length ? lines : [mr ? '(अजून बदल केलेले नाहीत)' : '(no changes yet)'], [tail]).join('\n');
    window.open('https://wa.me/919594105903?text=' + encodeURIComponent(msg), '_blank', 'noopener');
  });

  d.addEventListener('keydown', function (e) { if ((e.ctrlKey || e.metaKey) && e.key === 'z') { e.preventDefault(); $('[data-act=undo]', app).click(); } });
  var start = location.hash.slice(1);
  load($('#room-' + start) ? start : 'living');
  addEventListener('hashchange', function () { var h = location.hash.slice(1); if (h !== room && $('#room-' + h)) load(h); });
})();
