/* OM Enterprises — premium layer: mobile menu, floating WhatsApp/call,
   scroll progress, reveal-on-scroll, counting stats, monsoon test and the
   free-inspection form that opens WhatsApp. */
(function () {
  var WA = '919594105903';
  var doc = document, root = doc.documentElement;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var isMr = root.lang === 'mr';

  /* ---- mobile menu ---- */
  var bar = doc.querySelector('.header .nav-bar'), links = doc.querySelector('.header .nav-links');
  if (bar && links) {
    links.id = links.id || 'site-menu';
    var t = doc.createElement('button');
    t.type = 'button'; t.className = 'menu-toggle'; t.setAttribute('aria-controls', links.id);
    t.setAttribute('aria-expanded', 'false'); t.setAttribute('aria-label', isMr ? 'मेनू' : 'Menu');
    t.innerHTML = '<span></span>';
    bar.appendChild(t);
    t.addEventListener('click', function () {
      var open = doc.body.classList.toggle('menu-open');
      t.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    links.addEventListener('click', function (e) { if (e.target.closest('a')) { doc.body.classList.remove('menu-open'); t.setAttribute('aria-expanded', 'false'); } });
  }

  /* ---- floating WhatsApp + call ---- */
  if (!doc.querySelector('.om-float')) {
    var f = doc.createElement('div');
    f.className = 'om-float';
    var msg = encodeURIComponent(isMr ? 'नमस्कार OM Enterprises, मला कामाबद्दल माहिती हवी आहे.' : 'Hello OM Enterprises, I would like to know more about your services.');
    f.innerHTML =
      '<a class="call" href="tel:+919594105903" aria-label="Call OM Enterprises"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg><span>' + (isMr ? 'कॉल करा' : 'Call us') + '</span></a>' +
      '<a class="wa" href="https://wa.me/' + WA + '?text=' + msg + '" target="_blank" rel="noopener" aria-label="Chat with OM Enterprises on WhatsApp"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.7 11.7 0 0 0 4.5 4c1.7.7 2.3.8 3.1.7a2.6 2.6 0 0 0 1.7-1.2 2.1 2.1 0 0 0 .2-1.2c-.1-.1-.3-.2-.5-.3z"/></svg><span>' + (isMr ? 'WhatsApp करा' : 'WhatsApp us') + '</span></a>';
    doc.body.appendChild(f);
  }

  /* ---- footer credit (one line on every page) ---- */
  var cp = doc.querySelector('.copyright');
  if (cp) {
    cp.innerHTML = '<p>&copy; ' + new Date().getFullYear() + ' OM Enterprises, Mumbai. All rights reserved.</p>' +
      '<p>Website by <a href="https://ingoviq.vercel.app/" target="_blank" rel="noopener">INGOVIQ AI</a></p>';
  }

  /* ---- header shadow + scroll progress ---- */
  var head = doc.querySelector('.header'), prog = doc.createElement('div'), ticking = false;
  prog.className = 'om-progress'; prog.setAttribute('aria-hidden', 'true'); doc.body.appendChild(prog);
  function onScroll() {
    var h = root.scrollHeight - innerHeight;
    prog.style.transform = 'scaleX(' + (h > 0 ? scrollY / h : 0).toFixed(4) + ')';
    if (head) head.classList.toggle('scrolled', scrollY > 10);
    ticking = false;
  }
  addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, { passive: true });
  onScroll();

  /* ---- monsoon test ---- */
  var rain = doc.getElementById('rain');
  if (rain) {
    var damp = doc.getElementById('damp'), out = doc.getElementById('rainv'), cv = doc.getElementById('rc'), ctx = cv.getContext('2d'), drops = [], vis = false;
    var labels = isMr ? ['कोरडं', 'हलका पाऊस', 'जोरदार पाऊस', 'मुंबईचा पावसाळा'] : ['Dry', 'Light rain', 'Heavy rain', 'Mumbai monsoon'];
    function setR() { var v = +rain.value; damp.style.opacity = Math.pow(v / 100, .8); out.textContent = labels[v < 15 ? 0 : v < 45 ? 1 : v < 75 ? 2 : 3]; }
    rain.addEventListener('input', setR); setR();
    function tick() {
      if (vis && !reduce) {
        var W = cv.width = cv.clientWidth, H = cv.height = cv.clientHeight, n = Math.round(+rain.value * 2.2);
        while (drops.length < n) drops.push({ x: Math.random() * W, y: Math.random() * H, v: 6 + Math.random() * 6 });
        drops.length = n; ctx.strokeStyle = 'rgba(207,230,255,.6)'; ctx.lineWidth = 1.4; ctx.beginPath();
        drops.forEach(function (d) { ctx.moveTo(d.x, d.y); ctx.lineTo(d.x - 2, d.y + 12); d.y += d.v; if (d.y > H) { d.y = -12; d.x = Math.random() * W; } });
        ctx.stroke();
      }
      requestAnimationFrame(tick);
    }
    if ('IntersectionObserver' in window) new IntersectionObserver(function (e) { vis = e[0].isIntersecting; }).observe(cv); else vis = true;
    tick();
  }

  /* ---- free inspection form -> WhatsApp ---- */
  var form = doc.getElementById('inspect-form');
  if (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var v = function (n) { return (form.elements[n] && form.elements[n].value || '').trim(); };
      if (!v('name') || !v('phone')) { var er = doc.getElementById('inspect-err'); er.hidden = false; return; }
      var lines = isMr
        ? ['नमस्कार OM Enterprises, मला मोफत साइट इन्स्पेक्शन हवं आहे.', 'नाव: ' + v('name'), 'फोन: ' + v('phone'), 'सोसायटी / इमारत: ' + v('society'), 'परिसर: ' + v('area'), 'काम: ' + v('work'), v('note') ? 'माहिती: ' + v('note') : '']
        : ['Hello OM Enterprises, I would like a free site inspection.', 'Name: ' + v('name'), 'Phone: ' + v('phone'), 'Society / building: ' + v('society'), 'Area: ' + v('area'), 'Work needed: ' + v('work'), v('note') ? 'Details: ' + v('note') : ''];
      window.open('https://wa.me/' + WA + '?text=' + encodeURIComponent(lines.filter(Boolean).join('\n')), '_blank', 'noopener');
    });
  }

  if (reduce) return;

  /* ---- hero intro ---- */
  if (doc.querySelector('.hero .hero-content')) root.classList.add('om-intro');

  if (!('IntersectionObserver' in window)) return;
  root.classList.add('om-js');

  /* ---- reveal on scroll, cards one after another ---- */
  var sel = '.section-title, .section-lead, .feature-card, .stat-item, .service-item, .client, .process li, .faq details, .inspect > *, .info-card, .timeline-item, .profile-card, .contact-card, .project-image-item, .project-intro, .service-page-grid > *, .rain-wrap, .map-container, .detailed-form-column, #projects .container > p, #projects .btn';
  var groups = new Map();
  doc.querySelectorAll(sel).forEach(function (el) {
    if (el.closest('.hero') || el.closest('.header')) return;
    el.classList.add('rv');
    var p = el.parentElement, n = groups.get(p) || 0; groups.set(p, n + 1);
    if (n) {
      el.style.transitionDelay = Math.min(n * 0.08, 0.48) + 's';
      el.addEventListener('transitionend', function c() { el.style.transitionDelay = ''; el.removeEventListener('transitionend', c); });
    }
  });
  var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }); }, { threshold: .12, rootMargin: '0px 0px -5% 0px' });
  doc.querySelectorAll('.rv').forEach(function (el) { io.observe(el); });
  setTimeout(function () { doc.querySelectorAll('.rv').forEach(function (el) { el.classList.add('in'); }); }, 6000);

  /* ---- stats count up: 12+, 15, 7, 100+ ---- */
  function count(el) {
    var m = el.textContent.trim().match(/^(\d+)(.*)$/); if (!m) return;
    var end = +m[1], suf = m[2], t0 = null, d = end > 50 ? 1400 : 1000;
    (function step(ts) { if (!t0) t0 = ts; var k = Math.min(1, (ts - t0) / d); el.textContent = Math.round(end * (1 - Math.pow(1 - k, 3))) + suf; if (k < 1) requestAnimationFrame(step); })(performance.now());
  }
  var no = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { count(e.target); no.unobserve(e.target); } }); }, { threshold: .6 });
  doc.querySelectorAll('.stat-number').forEach(function (el) { no.observe(el); });
})();
