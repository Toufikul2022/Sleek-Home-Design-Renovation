/* Sleek Home Design & Renovation — site behaviour
   Header theme switching, mobile menu, scroll reveals, stacking panels (home),
   reviews carousel, before/after sliders, work filters and the contact form. */
(function () {
  var d = document, b = d.body;
  b.classList.add('js');
  requestAnimationFrame(function () { requestAnimationFrame(function () { b.classList.add('loaded'); }); });
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------- Header colour follows the section underneath it ---------- */
  var h = d.querySelector('.site-header');
  var zones = [].slice.call(d.querySelectorAll('.panel,.section,.page-hero,.site-footer,.proj-hero'));
  function zoneTheme(z) {
    var c = z.className;
    if (/\bhero\b/.test(c) && !/page-hero/.test(c)) return 'photo';
    return /\b(dark|ink|site-footer)\b/.test(c) ? 'dark' : 'light';
  }
  var tPending = false;
  function themeCheck() {
    var y = h.offsetHeight / 2, t = 'light';
    zones.forEach(function (z) { var r = z.getBoundingClientRect(); if (r.top <= y && r.bottom > y) t = zoneTheme(z); });
    h.classList.toggle('on-dark', t !== 'light');
    h.classList.toggle('on-photo', t === 'photo');
    h.classList.toggle('scrolled', window.scrollY > 40);
    tPending = false;
  }
  function onTheme() { if (!tPending) { tPending = true; requestAnimationFrame(themeCheck); } }
  window.addEventListener('scroll', onTheme, { passive: true });
  window.addEventListener('resize', onTheme);
  window.addEventListener('load', onTheme);
  themeCheck();

  /* ---------- Mobile menu ---------- */
  var mb = d.querySelector('.menu-btn');
  if (mb) {
    mb.addEventListener('click', function () {
      var open = b.classList.toggle('menu-open');
      mb.setAttribute('aria-expanded', open ? 'true' : 'false');
      mb.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    });
    d.querySelectorAll('.mobile-nav a').forEach(function (a) {
      a.addEventListener('click', function () { b.classList.remove('menu-open'); mb.setAttribute('aria-expanded', 'false'); });
    });
    d.addEventListener('keydown', function (e) { if (e.key === 'Escape' && b.classList.contains('menu-open')) mb.click(); });
  }

  /* ---------- Scroll reveals ---------- */
  var els = [].slice.call(d.querySelectorAll('.reveal,.rise')), pending = false;
  function check() {
    var vh = window.innerHeight, keep = [];
    els.forEach(function (e) { var r = e.getBoundingClientRect(); if (r.top < vh * 0.94 || r.bottom < 0) e.classList.add('in'); else keep.push(e); });
    els = keep; pending = false;
    if (!els.length) { window.removeEventListener('scroll', onReveal); window.removeEventListener('resize', onReveal); }
  }
  function onReveal() { if (!pending) { pending = true; requestAnimationFrame(check); } }
  if (reduce) { els.forEach(function (e) { e.classList.add('in'); }); els = []; }
  else { window.addEventListener('scroll', onReveal, { passive: true }); window.addEventListener('resize', onReveal); window.addEventListener('load', onReveal); check(); }

  /* ---------- Image fade-in once the file has arrived ---------- */
  [].forEach.call(d.querySelectorAll('img.fx'), function (im) {
    function done() { im.classList.add('is-loaded'); }
    if (im.complete && im.naturalWidth > 0) done(); else { im.addEventListener('load', done); im.addEventListener('error', done); }
  });

  /* ---------- Home: stacking panels ----------
     Sections pin at the top; the next one slides over and the pinned one recedes (desktop: scales back
     and darkens; touch screens: darkens only, because scaling a pinned element shakes on mobile Safari).
     Positions are cached once, the scroll position is read each animation frame, and the shading eases
     towards its target, so momentum scrolling on phones stays smooth instead of flickering. */
  var stack = d.querySelector('.stack');
  if (stack && !reduce) {
    var panels = [].slice.call(stack.querySelectorAll('.panel'));
    var touch = window.matchMedia('(max-width: 900px), (pointer: coarse)').matches;
    if (touch) b.classList.add('stack-touch');
    var vh = window.innerHeight, starts = [], cur = panels.map(function () { return 0; }), running = false, lastY = -1;
    var layout = function () {
      vh = window.innerHeight;
      var y = stack.getBoundingClientRect().top + window.scrollY;
      starts = [];
      panels.forEach(function (p, i) {
        p.style.zIndex = i + 1;
        var hgt = p.offsetHeight;
        p.style.top = (hgt > vh ? vh - hgt : 0) + 'px';
        starts.push(y); y += hgt;
      });
      starts.push(y); /* where the footer begins */
      kick();
    };
    var frame = function () {
      var sy = window.scrollY, moving = false, ease = touch ? 0.22 : 0.35;
      for (var i = 0; i < panels.length; i++) {
        var v = 1 - (starts[i + 1] - sy) / vh;
        v = v < 0 ? 0 : (v > 1 ? 1 : v);
        var c = cur[i] + (v - cur[i]) * ease;
        if (Math.abs(v - c) < 0.002) c = v; else moving = true;
        if (c !== cur[i]) { cur[i] = c; panels[i].style.setProperty('--p', c.toFixed(3)); }
      }
      if (moving || sy !== lastY) { lastY = sy; requestAnimationFrame(frame); } else running = false;
    };
    var kick = function () { if (!running) { running = true; requestAnimationFrame(frame); } };
    window.addEventListener('scroll', kick, { passive: true });
    window.addEventListener('touchmove', kick, { passive: true });
    var lastW = window.innerWidth;
    /* ignore height-only resizes on phones (address bar showing/hiding) */
    window.addEventListener('resize', function () { if (!touch || window.innerWidth !== lastW) { lastW = window.innerWidth; layout(); } });
    window.addEventListener('load', layout);
    if (d.fonts && d.fonts.ready) d.fonts.ready.then(layout);
    [].forEach.call(stack.querySelectorAll('img'), function (im) { if (!im.complete) im.addEventListener('load', layout); });
    layout();
  }

  /* ---------- Reviews carousel arrows ---------- */
  var track = d.querySelector('.quotes'), qnav = d.querySelector('.q-nav');
  if (track && qnav) {
    var qbtns = [].slice.call(qnav.querySelectorAll('.q-btn')), qPending = false;
    var qSync = function () {
      var overflow = track.scrollWidth - track.clientWidth;
      qnav.hidden = overflow < 2;
      qbtns[0].disabled = track.scrollLeft < 2;
      qbtns[1].disabled = track.scrollLeft >= overflow - 2;
      qPending = false;
    };
    qbtns.forEach(function (btn) {
      btn.addEventListener('click', function () {
        track.scrollBy({ left: track.clientWidth * parseInt(btn.getAttribute('data-dir'), 10), behavior: reduce ? 'auto' : 'smooth' });
      });
    });
    track.addEventListener('scroll', function () { if (!qPending) { qPending = true; requestAnimationFrame(qSync); } }, { passive: true });
    window.addEventListener('resize', qSync); window.addEventListener('load', qSync);
    qSync();
  }

  /* ---------- Before / after sliders ---------- */
  [].forEach.call(d.querySelectorAll('.compare'), function (c) {
    var r = c.querySelector('input[type=range]');
    function set(v) { c.style.setProperty('--pos', v + '%'); }
    if (r) { r.addEventListener('input', function () { set(r.value); }); set(r.value); }
  });

  /* ---------- Work page filters ---------- */
  var filters = d.querySelector('.filters');
  if (filters) {
    var tiles = [].slice.call(d.querySelectorAll('.work.index .tile'));
    filters.addEventListener('click', function (e) {
      var btn = e.target.closest('button'); if (!btn) return;
      var f = btn.getAttribute('data-filter');
      filters.querySelectorAll('button').forEach(function (x) { x.setAttribute('aria-pressed', x === btn ? 'true' : 'false'); });
      tiles.forEach(function (t) { t.hidden = !(f === 'all' || t.getAttribute('data-cat') === f); });
      /* keep the editorial rhythm: re-number the visible tiles */
      var n = 0;
      tiles.forEach(function (t) {
        t.classList.remove('p1', 'p2', 'p3', 'p4', 'p5', 'p6');
        if (!t.hidden) { t.classList.add('p' + ((n++ % 6) + 1)); }
      });
      d.querySelectorAll('.work.index .tile:not([hidden]) img.reveal').forEach(function (im) { im.classList.add('in'); });
    });
  }

  /* ---------- Contact form: opens the visitor's email app with the message ready to send ---------- */
  var f = d.getElementById('project-form');
  if (f) {
    f.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var g = function (n) { var el = f.elements[n]; return el ? String(el.value || '').trim() : ''; };
      var ok = d.getElementById('form-ok');
      var to = f.getAttribute('data-mailto') || 'sleekhomereno@gmail.com';
      var name = (g('first') + ' ' + g('last')).trim();
      if (!g('first') || !g('email') || !g('message')) {
        ok.hidden = false; ok.textContent = 'Please add your name, email and a few words about the project.'; return;
      }
      var body = ['Name: ' + name, 'Email: ' + g('email'), 'Phone: ' + g('phone'), 'Project type: ' + g('project'),
        'Interested in: ' + g('interest'), 'Address / area: ' + g('location'), '', g('message')].join('\n');
      window.location.href = 'mailto:' + to + '?subject=' + encodeURIComponent((g('subject') || 'Project inquiry') + ' - ' + name) + '&body=' + encodeURIComponent(body);
      ok.hidden = false; ok.textContent = 'Your email app should open with the message ready to send. If it does not, write to us at ' + to + '.';
    });
  }

  /* Mobile call button: hidden while the home hero (which has its own buttons) is on screen */
  var fab = d.querySelector('.call-fab'), heroEl = d.querySelector('.hero');
  if (fab && heroEl) {
    var fabCheck = function () { fab.classList.toggle('hide', heroEl.getBoundingClientRect().bottom > window.innerHeight * 0.6); };
    window.addEventListener('scroll', fabCheck, { passive: true }); fabCheck();
  }

  /* footer year */
  [].forEach.call(d.querySelectorAll('[data-year]'), function (el) { el.textContent = new Date().getFullYear(); });
})();
