/* OM Enterprises — site behaviour. No libraries. */
(function () {
  'use strict';
  var d = document, root = d.documentElement, W = window;
  var WA = '919594105903';
  var mr = root.lang === 'mr';
  var reduce = W.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var $ = function (s, c) { return (c || d).querySelector(s); };
  var $$ = function (s, c) { return [].slice.call((c || d).querySelectorAll(s)); };
  var waLink = function (text) { return 'https://wa.me/' + WA + '?text=' + encodeURIComponent(text); };

  /* ---------- header: solid after hero, hides on scroll down ---------- */
  var head = $('.site-head'), lastY = scrollY, prog = $('.progress');
  function onScroll() {
    var y = scrollY;
    if (head) {
      head.classList.toggle('solid', y > 40);
      head.classList.toggle('hide', y > 400 && y > lastY && !d.body.classList.contains('menu-open'));
    }
    lastY = y;
    if (prog) { var h = root.scrollHeight - innerHeight; prog.style.transform = 'scaleX(' + (h > 0 ? y / h : 0).toFixed(4) + ')'; }
    heroParallax(y);
  }
  var ticking = false;
  addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(function () { onScroll(); ticking = false; }); } }, { passive: true });

  /* ---------- mobile menu ---------- */
  var mb = $('.menu-btn');
  if (mb) {
    mb.addEventListener('click', function () {
      var open = d.body.classList.toggle('menu-open');
      mb.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    $$('.nav a').forEach(function (a) { a.addEventListener('click', function () { d.body.classList.remove('menu-open'); mb.setAttribute('aria-expanded', 'false'); }); });
  }

  /* ---------- hero: words rise, image drifts as you scroll ---------- */
  var heroMedia = $('.hero-media'), heroInner = $('.hero-inner');
  function heroParallax(y) {
    if (reduce || !heroMedia) return;
    var k = Math.min(1, y / innerHeight);
    heroMedia.style.transform = 'translateY(' + (k * 18) + '%) scale(' + (1 + k * .08) + ')';
    if (heroInner) { heroInner.style.transform = 'translateY(' + (-k * 60) + 'px)'; heroInner.style.opacity = String(1 - k * 1.2); }
  }
  $$('.split-words').forEach(function (h) {
    if (reduce) return;
    var html = '', i = 0;
    h.childNodes.forEach(function (n) {
      if (n.nodeType === 3) {
        n.textContent.split(/(\s+)/).forEach(function (p) {
          if (!p) return;
          if (/^\s+$/.test(p)) { html += ' '; return; }
          html += '<span class="w"><span style="--d:' + (0.15 + i++ * 0.07) + 's">' + p.replace(/&/g, '&amp;').replace(/</g, '&lt;') + '</span></span>';
        });
      } else if (n.nodeType === 1) {
        if (n.tagName === 'BR') { html += '<br>'; return; }
        n.textContent.split(/\s+/).filter(Boolean).forEach(function (p, j) {
          html += (j ? ' ' : '') + '<span class="w"><span style="--d:' + (0.15 + i++ * 0.07) + 's"><' + n.tagName.toLowerCase() + '>' + p.replace(/</g, '&lt;') + '</' + n.tagName.toLowerCase() + '></span></span>';
        });
      }
    });
    h.setAttribute('aria-label', h.textContent.replace(/\s+/g, ' ').trim());
    h.innerHTML = html;
  });

  /* ---------- floating WhatsApp + call ---------- */
  if (!$('.float')) {
    var f = d.createElement('div'); f.className = 'float';
    f.innerHTML = '<a class="call" href="tel:+919594105903" aria-label="' + (mr ? 'कॉल करा' : 'Call OM Enterprises') + '"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg><span>' + (mr ? 'कॉल करा' : 'Call') + '</span></a>' +
      '<a class="wa" target="_blank" rel="noopener" href="' + waLink(mr ? 'नमस्कार OM Enterprises, मला कामाबद्दल माहिती हवी आहे.' : 'Hello OM Enterprises, I would like to know more about your services.') + '" aria-label="WhatsApp OM Enterprises"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.7 11.7 0 0 0 4.5 4c1.7.7 2.3.8 3.1.7a2.6 2.6 0 0 0 1.7-1.2 2.1 2.1 0 0 0 .2-1.2c-.1-.1-.3-.2-.5-.3z"/></svg><span>' + (mr ? 'WhatsApp करा' : 'WhatsApp us') + '</span></a>';
    d.body.appendChild(f);
  }
  $$('[data-year]').forEach(function (el) { el.textContent = new Date().getFullYear(); });

  /* ---------- story: steps drive the pinned photo ---------- */
  var steps = $$('.story-step'), figs = $$('.story-frame figure'), bars = $$('.story-bar i');
  function setStep(i) {
    steps.forEach(function (s, k) { s.classList.toggle('on', k === i); });
    figs.forEach(function (fg, k) { fg.classList.toggle('on', k === i); });
    bars.forEach(function (b, k) { b.classList.toggle('done', k <= i); });
  }
  if (steps.length) {
    setStep(0);
    if ('IntersectionObserver' in W) {
      var so = new IntersectionObserver(function (es) {
        es.forEach(function (e) { if (e.isIntersecting) setStep(steps.indexOf(e.target)); });
      }, { rootMargin: '-45% 0px -45% 0px' });
      steps.forEach(function (s) { so.observe(s); });
    }
  }

  /* ---------- pick a part of the building ---------- */
  var pick = $('#pick-data');
  if (pick) {
    var data = JSON.parse(pick.textContent), photo = $('.pick-photo'), tabs = $('.pick-tabs'), panel = $('.pick-panel');
    photo.insertAdjacentHTML('beforeend', data.map(function (p, i) {
      return '<button type="button" class="hs" data-i="' + i + '" style="left:' + p.x + '%;top:' + p.y + '%" aria-label="' + p.t + '">' + (i + 1) + '</button><span class="hs-tag" data-i="' + i + '" style="--x:' + p.x + '%;--y:' + p.y + '%">' + p.t + '</span>';
    }).join(''));
    tabs.innerHTML = data.map(function (p, i) { return '<button type="button" data-i="' + i + '">' + (i + 1) + '. ' + p.t + '</button>'; }).join('');
    var show = function (i) {
      var p = data[i];
      panel.innerHTML = '<div class="swap"><h3>' + p.h + '</h3><ul>' + p.l.map(function (x) { return '<li>' + x + '</li>'; }).join('') + '</ul><a class="btn btn-primary" href="' + waLink((mr ? 'नमस्कार OM Enterprises, मला याबद्दल माहिती हवी आहे: ' : 'Hello OM Enterprises, I need help with: ') + p.h) + '" target="_blank" rel="noopener">' + (mr ? 'या कामासाठी विचारा' : 'Ask about this') + '</a></div>';
      $$('[data-i]', photo.parentElement.parentElement).forEach(function (b) {
        if (b.classList.contains('hs-tag')) b.classList.toggle('on', +b.dataset.i === i);
        else if (b.tagName === 'BUTTON') b.setAttribute('aria-pressed', +b.dataset.i === i ? 'true' : 'false');
      });
    };
    photo.parentElement.parentElement.addEventListener('click', function (e) { var b = e.target.closest('button[data-i]'); if (b) show(+b.dataset.i); });
    show(0);
  }

  /* ---------- projects strip arrows ---------- */
  $$('[data-strip]').forEach(function (nav) {
    var s = $('#' + nav.dataset.strip);
    $$('button', nav).forEach(function (b) {
      b.addEventListener('click', function () { s.scrollBy({ left: (b.dataset.dir === 'next' ? 1 : -1) * s.clientWidth * .8, behavior: reduce ? 'auto' : 'smooth' }); });
    });
  });

  /* ---------- monsoon slider ---------- */
  var rain = $('#rain');
  if (rain) {
    var damp = $('#damp'), out = $('#rainv'), cv = $('#rc'), ctx = cv.getContext('2d'), drops = [], vis = false;
    var labels = mr ? ['कोरडं हवामान', 'हलका पाऊस', 'जोरदार पाऊस', 'मुंबईचा पावसाळा'] : ['Dry weather', 'Light rain', 'Heavy rain', 'Mumbai monsoon'];
    var months = mr ? ['मार्च', 'जून', 'जुलै', 'ऑगस्ट'] : ['March', 'June', 'July', 'August'];
    var setR = function () { var v = +rain.value, k = v < 15 ? 0 : v < 45 ? 1 : v < 75 ? 2 : 3; damp.style.opacity = Math.pow(v / 100, .8); out.textContent = labels[k]; $('#rainm').textContent = months[k]; };
    rain.addEventListener('input', setR); setR();
    var tick = function () {
      if (vis && !reduce) {
        var w = cv.width = cv.clientWidth, h = cv.height = cv.clientHeight, n = Math.round(+rain.value * 2.4);
        while (drops.length < n) drops.push({ x: Math.random() * w, y: Math.random() * h, v: 7 + Math.random() * 7 });
        drops.length = n; ctx.strokeStyle = 'rgba(214,234,255,.6)'; ctx.lineWidth = 1.4; ctx.beginPath();
        drops.forEach(function (p) { ctx.moveTo(p.x, p.y); ctx.lineTo(p.x - 2, p.y + 13); p.y += p.v; if (p.y > h) { p.y = -13; p.x = Math.random() * w; } });
        ctx.stroke();
      }
      requestAnimationFrame(tick);
    };
    if ('IntersectionObserver' in W) new IntersectionObserver(function (e) { vis = e[0].isIntersecting; }).observe(cv); else vis = true;
    tick();
  }

  /* ---------- inspection form -> WhatsApp ---------- */
  $$('form[data-wa]').forEach(function (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var v = function (n) { return ((form.elements[n] || {}).value || '').trim(); };
      var err = $('.err', form);
      if (!v('name') || !v('phone')) { if (err) err.hidden = false; return; }
      if (err) err.hidden = true;
      var L = mr
        ? ['नमस्कार OM Enterprises, मला मोफत साइट इन्स्पेक्शन हवं आहे.', 'नाव: ' + v('name'), 'फोन: ' + v('phone'), 'सोसायटी / इमारत: ' + v('society'), 'परिसर: ' + v('area'), 'काम: ' + v('work'), v('note') && 'माहिती: ' + v('note')]
        : ['Hello OM Enterprises, I would like a free site inspection.', 'Name: ' + v('name'), 'Phone: ' + v('phone'), 'Society / building: ' + v('society'), 'Area: ' + v('area'), 'Work needed: ' + v('work'), v('note') && 'Details: ' + v('note')];
      W.open(waLink(L.filter(Boolean).join('\n')), '_blank', 'noopener');
    });
  });

  /* ---------- projects: filter + lightbox ---------- */
  var gal = $('.gallery');
  if (gal) {
    var items = $$('figure', gal), fb = $$('.filters button');
    fb.forEach(function (b) {
      b.addEventListener('click', function () {
        fb.forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
        items.forEach(function (it) { it.hidden = !(b.dataset.f === 'all' || it.dataset.cat === b.dataset.f); });
      });
    });
    var lb = $('.lightbox'), lbImg = $('img', lb), lbCap = $('p', lb), cur = 0;
    var vis2 = function () { return items.filter(function (it) { return !it.hidden; }); };
    var openLb = function (it) {
      var list = vis2(); cur = list.indexOf(it);
      var im = $('img', it); lbImg.src = im.currentSrc || im.src; lbImg.alt = im.alt;
      var fc = $('figcaption', it); lbCap.textContent = fc ? [].map.call(fc.childNodes, function (n) { return n.textContent.trim(); }).filter(Boolean).join(' · ') : '';
      lb.hidden = false; d.body.style.overflow = 'hidden'; $('.lb-x', lb).focus();
    };
    var close = function () { lb.hidden = true; d.body.style.overflow = ''; };
    var go = function (k) { var list = vis2(); openLb(list[(cur + k + list.length) % list.length]); };
    items.forEach(function (it) { it.tabIndex = 0; it.addEventListener('click', function () { openLb(it); }); it.addEventListener('keydown', function (e) { if (e.key === 'Enter') openLb(it); }); });
    $('.lb-x', lb).addEventListener('click', close);
    $('.lb-p', lb).addEventListener('click', function () { go(-1); });
    $('.lb-n', lb).addEventListener('click', function () { go(1); });
    lb.addEventListener('click', function (e) { if (e.target === lb) close(); });
    d.addEventListener('keydown', function (e) { if (lb.hidden) return; if (e.key === 'Escape') close(); if (e.key === 'ArrowRight') go(1); if (e.key === 'ArrowLeft') go(-1); });
  }

  onScroll();
  if (reduce || !('IntersectionObserver' in W)) return;

  /* ---------- reveal on scroll ---------- */
  root.classList.add('js');
  var groups = new Map();
  $$('[data-rv], .rv-auto > *').forEach(function (el) {
    el.classList.add(el.dataset.rv === 'img' ? 'rv-img' : 'rv');
    var p = el.parentElement, n = groups.get(p) || 0; groups.set(p, n + 1);
    if (n && !el.dataset.rv) el.style.transitionDelay = Math.min(n * .09, .54) + 's';
  });
  var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }); }, { threshold: .12, rootMargin: '0px 0px -6% 0px' });
  $$('.rv,.rv-img').forEach(function (el) { io.observe(el); });

  /* ---------- numbers count up ---------- */
  var no = new IntersectionObserver(function (es) {
    es.forEach(function (e) {
      if (!e.isIntersecting) return; no.unobserve(e.target);
      var el = e.target, end = +el.dataset.count, t0 = null, dur = end > 50 ? 1600 : 1200;
      (function step(ts) { if (!t0) t0 = ts; var k = Math.min(1, (ts - t0) / dur); el.textContent = Math.round(end * (1 - Math.pow(1 - k, 3))); if (k < 1) requestAnimationFrame(step); })(performance.now());
    });
  }, { threshold: .6 });
  $$('[data-count]').forEach(function (el) { no.observe(el); });
})();
