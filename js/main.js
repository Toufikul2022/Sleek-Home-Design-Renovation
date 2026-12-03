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

  /* ---------- Giant words (page titles, footer) fit the full width exactly ---------- */
  var fits = [].slice.call(d.querySelectorAll('.fit')), fitW = 0;
  function fitAll() {
    /* write all, read all, write all: one layout pass instead of one per word */
    fits.forEach(function (f) { f.style.fontSize = '100px'; });
    var m = fits.map(function (f) { return [f.parentNode.clientWidth, f.getBoundingClientRect().width]; });
    fits.forEach(function (f, i) { if (m[i][0] && m[i][1]) f.style.fontSize = (100 * m[i][0] / m[i][1] * 0.995).toFixed(2) + 'px'; });
    fitW = window.innerWidth;
  }
  if (fits.length) {
    fitAll();
    window.addEventListener('resize', function () { if (window.innerWidth !== fitW) fitAll(); });
    window.addEventListener('load', fitAll);
    if (d.fonts && d.fonts.ready) d.fonts.ready.then(fitAll);
  }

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
    requestAnimationFrame(layout); /* after first paint, so start-up does not force an extra layout */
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

  /* ---------- Products: floating product parallax ---------- */
  var floats = [].slice.call(d.querySelectorAll('.pp-float'));
  if (floats.length && !reduce) {
    var fs = floats.map(function (el) { return { el: el, s: parseFloat(el.getAttribute('data-speed')) || 0.08, y: 0, card: el.closest('.pp-card') }; });
    var fRun = false;
    var fTick = function () {
      var vh = window.innerHeight, moving = false;
      fs.forEach(function (f) {
        var r = f.card.getBoundingClientRect();
        if (r.bottom < -200 || r.top > vh + 200) return;
        var target = ((r.top + r.height / 2) - vh / 2) * -f.s * 0.8;
        target = target > 44 ? 44 : (target < -44 ? -44 : target);
        f.y += (target - f.y) * 0.12;
        if (Math.abs(target - f.y) > 0.15) moving = true;
        f.el.style.transform = 'translate3d(0,' + f.y.toFixed(2) + 'px,0) rotate(' + (f.y * 0.04).toFixed(2) + 'deg)';
      });
      if (moving) requestAnimationFrame(fTick); else fRun = false;
    };
    var fGo = function () { if (!fRun) { fRun = true; requestAnimationFrame(fTick); } };
    window.addEventListener('scroll', fGo, { passive: true });
    window.addEventListener('resize', fGo);
    fGo();
  }

  /* ---------- Products: sticky range sub-nav ---------- */
  var sub = d.querySelector('.pp-subnav');
  if (sub) {
    var heroEl = d.querySelector('.pp-hero'), footEl = d.querySelector('.site-footer');
    var subLinks = [].slice.call(sub.querySelectorAll('a[href^="#"]'));
    var secs = subLinks.map(function (a) { return d.getElementById(a.getAttribute('href').slice(1)); });
    var sPending = false;
    var sCheck = function () {
      var vh = window.innerHeight;
      var show = heroEl.getBoundingClientRect().bottom < 0 && footEl.getBoundingClientRect().top > vh;
      b.classList.toggle('pp-show', show);
      var cur = -1;
      secs.forEach(function (s, i) { if (s && s.getBoundingClientRect().top < vh * 0.5) cur = i; });
      subLinks.forEach(function (a, i) { a.classList.toggle('on', i === cur); });
      sPending = false;
    };
    window.addEventListener('scroll', function () { if (!sPending) { sPending = true; requestAnimationFrame(sCheck); } }, { passive: true });
    window.addEventListener('resize', sCheck);
    sCheck();
  }

  /* ---------- Products: colour swatch full-screen panel ---------- */
  var modal = d.getElementById('pp-modal');
  if (modal) {
    var mImg = modal.querySelector('img'), mClose = modal.querySelector('.pp-close'), lastBtn = null;
    var lum = function (hex) {
      var n = parseInt(hex.slice(1), 16), c = [(n >> 16) & 255, (n >> 8) & 255, n & 255].map(function (v) { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); });
      return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2];
    };
    var closeM = function () {
      modal.classList.remove('open'); b.classList.remove('modal-open');
      setTimeout(function () { if (!modal.classList.contains('open')) modal.hidden = true; }, reduce ? 0 : 700);
      if (lastBtn) lastBtn.focus();
    };
    [].forEach.call(d.querySelectorAll('.swatch'), function (btn) {
      btn.addEventListener('click', function (ev) {
        lastBtn = btn;
        var bg = btn.getAttribute('data-bg'), light = lum(bg) > 0.3;
        modal.style.setProperty('--m-bg', bg);
        modal.style.setProperty('--m-fg', light ? '#0B0B0C' : '#FFFFFF');
        modal.classList.toggle('light-bg', light);
        modal.style.setProperty('--mx', (ev.clientX || window.innerWidth / 2) + 'px');
        modal.style.setProperty('--my', (ev.clientY || window.innerHeight / 2) + 'px');
        mImg.src = btn.getAttribute('data-img'); mImg.alt = btn.getAttribute('data-name') + ' ' + btn.getAttribute('data-range');
        d.getElementById('pp-m-name').textContent = btn.getAttribute('data-name');
        d.getElementById('pp-m-desc').textContent = btn.getAttribute('data-desc');
        d.getElementById('pp-m-range').textContent = btn.getAttribute('data-range');
        modal.hidden = false; modal.scrollTop = 0; b.classList.add('modal-open');
        requestAnimationFrame(function () { requestAnimationFrame(function () { modal.classList.add('open'); mClose.focus({ preventScroll: true }); }); });
      });
    });
    mClose.addEventListener('click', closeM);
    d.addEventListener('keydown', function (e) {
      if (modal.hidden) return;
      if (e.key === 'Escape') closeM();
      if (e.key === 'Tab') { /* keep focus inside the panel */
        var f = [].slice.call(modal.querySelectorAll('a,button')), first = f[0], last = f[f.length - 1];
        if (e.shiftKey && d.activeElement === first) { e.preventDefault(); last.focus(); }
        else if (!e.shiftKey && d.activeElement === last) { e.preventDefault(); first.focus(); }
      }
    });
  }

  /* footer year */
  [].forEach.call(d.querySelectorAll('[data-year]'), function (el) { el.textContent = new Date().getFullYear(); });
})();
