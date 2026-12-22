/* Hijra Bank: behaviour shared by the generated pages. Every block checks that its markup is on the page.
   pin() is the homepage's (../home/js/home.js): it fits the app onto the phone in the download photo. */
(function () {
  'use strict';
  var R = window.HB ? HB.REDUCED : matchMedia('(prefers-reduced-motion: reduce)').matches;
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  /* ---------- reveal ---------- */
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
  }, { rootMargin: '0px 0px -8% 0px' });
  $$('.rv').forEach(function (el) { io.observe(el); });

  /* ---------- download phone ---------- */
  function solve(A, b) {
    var n = b.length, i, j, k;
    for (i = 0; i < n; i++) {
      var m = i;
      for (j = i + 1; j < n; j++) if (Math.abs(A[j][i]) > Math.abs(A[m][i])) m = j;
      var t = A[i]; A[i] = A[m]; A[m] = t; t = b[i]; b[i] = b[m]; b[m] = t;
      for (j = i + 1; j < n; j++) { var f = A[j][i] / A[i][i]; for (k = i; k < n; k++) A[j][k] -= f * A[i][k]; b[j] -= f * b[i]; }
    }
    var x = new Array(n);
    for (i = n - 1; i >= 0; i--) { var s = b[i]; for (j = i + 1; j < n; j++) s -= A[i][j] * x[j]; x[i] = s / A[i][i]; }
    return x;
  }
  function matrix3d(W, H, q) {
    var src = [[0, 0], [W, 0], [W, H], [0, H]], A = [], b = [];
    for (var i = 0; i < 4; i++) {
      var x = src[i][0], y = src[i][1], u = q[i][0], v = q[i][1];
      A.push([x, y, 1, 0, 0, 0, -u * x, -u * y]); b.push(u);
      A.push([0, 0, 0, x, y, 1, -v * x, -v * y]); b.push(v);
    }
    var h = solve(A, b);
    return 'matrix3d(' + [h[0], h[3], 0, h[6], h[1], h[4], 0, h[7], 0, 0, 1, 0, h[2], h[5], 0, 1].join(',') + ')';
  }
  function pin(box, screen, quad, g) {
    if (!box || !screen) return;
    var W = screen.offsetWidth || 390, H = screen.offsetHeight || 844;
    function apply() {
      var w = box.clientWidth, h = box.clientHeight; if (!w) return;
      var p = quad.map(function (q) { return [q[0] * w, q[1] * h]; });
      var cx = (p[0][0] + p[2][0]) / 2, cy = (p[0][1] + p[2][1]) / 2;
      screen.style.transform = matrix3d(W, H, p.map(function (q) { return [cx + (q[0] - cx) * g, cy + (q[1] - cy) * g]; }));
    }
    apply();
    if (window.ResizeObserver) new ResizeObserver(apply).observe(box);
  }
  pin($('[data-dl-art]'), $('[data-dl-screen]'), [[0.57049, 0.1224], [0.69586, 0.1224], [0.69586, 0.5944], [0.57049, 0.5944]], 1.006);

  /* ---------- QRIS Soundbox: the homepage's product photo with the live receipt ---------- */
  (function soundbox() {
    var art = $('[data-pr-art]'), scr = $('[data-pr-screen]'), b = $('[data-sb]'), out = $('[data-sb-amt]');
    if (!art || !scr) return;
    var list = ['25.000', '18.500', '42.000', '9.000', '120.000'], i = 0;
    scr.classList.add('rc--clean');
    scr.innerHTML = '<div class="rc__bar"><span>09.41</span><i></i><span class="rc__sig"><b></b><b></b><b></b><b></b></span></div>' +
      '<img class="rcc__logo" src="' + (window.HB_ROOT || '') + 'shared/assets/brand/hijra-logo.png" alt="">' +
      '<div class="rcc__ok"><svg viewBox="0 0 100 100"><path d="M27 52 L44 68 L74 35"/></svg></div>' +
      '<div class="rcc__t">Pembayaran berhasil</div><div class="rcc__d">17 Des 2026 · 07.42 WIB</div>' +
      '<div class="rc__amt rcc__amt"><span>Rp</span>' + list[0] + '</div>' +
      '<div class="rcc__list"><div><span>Ke</span><b>NETZME OFFICIAL</b></div><div><span>Dari</span><b>Box Utama</b></div><div><span>Metode</span><b>QRIS</b></div><div><span>No. Ref</span><b class="rcc__mono">HJR7Q2N9XK4M</b></div></div>' +
      '<div class="rcc__share">Bagikan bukti</div><div class="rc__done">Selesai</div>';
    pin(art, scr, [[0.53749, 0.13572], [0.65322, 0.11829], [0.59128, 0.65763], [0.47551, 0.64353]], 1.015);
    if (R) return;
    var t = 0, amt = $('.rc__amt', scr);
    function tick() {
      i = (i + 1) % list.length;
      amt.innerHTML = '<span>Rp</span>' + list[i];
      setTimeout(function () { out.textContent = 'Rp' + list[i]; b.classList.remove('pop'); void b.offsetWidth; b.classList.add('pop'); }, 450);
    }
    new IntersectionObserver(function (e) { clearInterval(t); if (e[0].isIntersecting) t = setInterval(tick, 3200); }).observe(art);
  })();

  var ua = navigator.userAgent;
  if (/iPhone|iPad|iPod/.test(ua)) document.body.dataset.os = 'ios';
  else if (/Android/.test(ua)) document.body.dataset.os = 'android';

  /* ---------- line around the step photo: size the rect to the frame, length for the dash ---------- */
  var lines = $$('.sf__line');
  function fit() {
    lines.forEach(function (svg) {
      var f = svg.parentNode, w = f.clientWidth, h = f.clientHeight;
      if (!w || !h) return;
      var r = parseFloat(getComputedStyle(f).borderTopLeftRadius) || 0, sw = 3, x = sw / 2, rr = Math.max(0, r - x);
      $$('rect', svg).forEach(function (el) { el.setAttribute('x', x); el.setAttribute('y', x); el.setAttribute('width', w - sw); el.setAttribute('height', h - sw); el.setAttribute('rx', rr); });
      f.style.setProperty('--len', (2 * (w - sw + h - sw) - 8 * rr + 2 * Math.PI * rr + 2).toFixed(1));
    });
  }
  if (lines.length) { fit(); addEventListener('resize', fit); if (window.ResizeObserver) lines.forEach(function (l) { new ResizeObserver(fit).observe(l.parentNode); }); }

  /* ---------- steps: plays through once, then the visitor is in charge ---------- */
  $$('[data-steps]').forEach(function (box) {
    var items = $$('[data-step]', box), shots = $$('[data-shot]', box), again = $('[data-steps-play]', box);
    var DUR = 3600, at = 0, timer = 0, playing = false, started = false;
    box.style.setProperty('--dur', DUR + 'ms');
    function show(i) {
      at = i;
      items.forEach(function (el, k) { el.classList.toggle('is-on', k === i); el.classList.toggle('is-done', k < i); $('button', el).setAttribute('aria-expanded', k === i ? 'true' : 'false'); });
      shots.forEach(function (el, k) { el.classList.toggle('is-on', k === i); if (k === i) el.removeAttribute('aria-hidden'); else el.setAttribute('aria-hidden', 'true'); });
    }
    function stop() { clearTimeout(timer); playing = false; box.classList.remove('is-playing'); again.hidden = R; }
    function next() { timer = setTimeout(function () { if (at < items.length - 1) { show(at + 1); if (at < items.length - 1) next(); else stop(); } }, DUR); }
    function play() { clearTimeout(timer); show(0); playing = true; again.hidden = true; box.classList.remove('is-playing'); void box.offsetWidth; box.classList.add('is-playing'); next(); }
    items.forEach(function (el, i) { $('button', el).addEventListener('click', function () { stop(); show(i); }); });
    again.addEventListener('click', play);
    show(0);
    if (R) return;
    new IntersectionObserver(function (e) {
      var v = e[0].isIntersecting;
      if (v && !started) { started = true; play(); }
      else if (!v && playing) { stop(); started = false; }
    }, { rootMargin: '-25% 0px -35% 0px' }).observe(box);
  });

  /* ---------- navbar: nav.js waits a full screen before the white bar; heroes here are shorter ---------- */
  (function () {
    var nav = $('[data-nav]'), tick = false;
    if (nav.hasAttribute('data-nav-solid')) return;
    function run() { tick = false; nav.classList.toggle('solid', scrollY > 36); }
    addEventListener('scroll', function () { if (!tick) { tick = true; requestAnimationFrame(run); } }, { passive: true });
    run();
  })();

  /* ---------- tabs ---------- */
  $$('[data-tabs]').forEach(function (box) {
    var tabs = $$('[role="tab"]', box), panels = $$('[data-panel]', box);
    function show(i, focus) {
      tabs.forEach(function (t, k) { t.setAttribute('aria-selected', k === i ? 'true' : 'false'); t.tabIndex = k === i ? 0 : -1; });
      panels.forEach(function (p, k) { p.hidden = k !== i; });
      if (focus) tabs[i].focus();
    }
    tabs.forEach(function (t, i) {
      t.addEventListener('click', function () { show(i); });
      t.addEventListener('keydown', function (e) {
        var d = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0;
        if (d) { e.preventDefault(); show((i + d + tabs.length) % tabs.length, true); }
      });
    });
    show(0);
  });

  /* ---------- deposit calculator: equivalent rate, minus 20% tax ---------- */
  (function () {
    var f = $('[data-calc]'); if (!f) return;
    var inp = $('[data-amt]', f), rng = $('[data-rng]', f), err = $('[data-err]', f), hint = err.textContent;
    var MIN = +f.dataset.min, fmt = new Intl.NumberFormat('id-ID');
    var amount = 10000000;
    var STOPS = [1, 2, 3, 5, 7.5, 10, 15, 20, 25, 50, 75, 100, 150, 200, 250, 300, 400, 500, 750, 1000, 1500, 2000].map(function (n) { return n * 1e6; });
    rng.max = STOPS.length - 1;
    function near() { var b = 0; STOPS.forEach(function (s, i) { if (Math.abs(s - amount) < Math.abs(STOPS[b] - amount)) b = i; }); return b; }
    function out() {
      var t = $('input[name="tenor"]:checked', f), n = +t.value, rate = +t.dataset.rate, ok = amount >= MIN;
      var month = ok ? Math.floor(amount * rate / 100 / 12 * .8) : 0;
      err.classList.toggle('bad', !ok);
      err.textContent = ok ? hint : 'Penempatan deposito mulai dari Rp' + fmt.format(MIN) + '.';
      $('[data-o="month"]', f).textContent = 'Rp' + fmt.format(month);
      $('[data-o="total"]', f).textContent = 'Rp' + fmt.format(ok ? amount + month * n : 0);
      $('[data-o="rate"]', f).textContent = String(t.dataset.rate).replace('.', ',') + '%';
      $('[data-o="ten"]', f).textContent = n;
    }
    inp.addEventListener('input', function () {
      var d = inp.value.replace(/\D/g, '').slice(0, 12); amount = +d || 0;
      inp.value = d ? fmt.format(amount) : ''; rng.value = near(); out();
    });
    rng.addEventListener('input', function () { amount = STOPS[rng.value]; rng.setAttribute('aria-valuetext', 'Rp' + fmt.format(amount)); inp.value = fmt.format(amount); out(); });
    f.addEventListener('change', out);
    f.addEventListener('submit', function (e) { e.preventDefault(); });
    inp.value = fmt.format(amount); rng.value = near(); out();
  })();

  /* ---------- help centre search ---------- */
  (function () {
    var q = $('[data-faq-q]'); if (!q) return;
    var box = $('[data-faq]'), secs = $$('section', box), none = $('[data-faq-none]', box), live = $('[data-faq-live]');
    function norm(s) { return s.toLowerCase().replace(/\s+/g, ' ').trim(); }
    function run() {
      var words = norm(q.value).split(' ').filter(Boolean), total = 0;
      secs.forEach(function (s) {
        var n = 0;
        $$('details', s).forEach(function (d) {
          var t = d._t || (d._t = norm(d.textContent + ' ' + $('h2', s).textContent));
          var ok = words.every(function (w) { return t.indexOf(w) > -1; });
          d.hidden = !ok; if (ok) n++;
        });
        s.hidden = !n; total += n;
        var a = $('.hp__nav a[href="#' + s.id + '"]'); if (a) a.hidden = !n;
      });
      none.hidden = total > 0;
      live.textContent = words.length ? total + ' jawaban ditemukan' : '';
    }
    q.addEventListener('input', run);
    q.form.addEventListener('submit', function (e) { e.preventDefault(); box.scrollIntoView({ behavior: R ? 'auto' : 'smooth' }); });
    run();
  })();

  /* ---------- report form (preview: nothing is sent or stored) ---------- */
  (function () {
    var f = $('[data-form]'); if (!f) return;
    var sets = $$('fieldset', f), marks = $$('.fm__st li', f), at = 0;
    function show(i, focus) {
      at = i;
      sets.forEach(function (s, k) { s.hidden = k !== i; });
      marks.forEach(function (m, k) { m.classList.toggle('is-on', k <= i); if (k === i) m.setAttribute('aria-current', 'step'); else m.removeAttribute('aria-current'); });
      $('[data-prev]', f).hidden = i === 0;
      $('[data-next]', f).textContent = i === sets.length - 1 ? 'Kirim Laporan' : 'Selanjutnya';
      if (focus) { var el = $('input, select, textarea', sets[i]); if (el) el.focus(); }
    }
    $('[data-prev]', f).addEventListener('click', function () { show(at - 1, true); });
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var bad = $$('input, select, textarea', sets[at]).filter(function (el) { return !el.checkValidity(); })[0];
      if (bad) { bad.reportValidity(); return; }
      if (at < sets.length - 1) return show(at + 1, true);
      f.reset(); f.hidden = true;
      var ok = $('[data-form-ok]'); ok.hidden = false; ok.focus();
    });
    show(0);
  })();

  /* ---------- blog & articles: navbar leaves while reading down, returns on the way up ---------- */
  (function () {
    var nav = $('.nav--baca'); if (!nav) return;
    var root = document.documentElement, last = Math.max(0, scrollY), from = last, dir = 0, tick = false;
    function away(on) { root.classList.toggle('nav-away', on); }
    function busy() { return nav.classList.contains('open') || $('.is-open', nav) || nav.contains(document.activeElement) && document.activeElement.matches(':focus-visible'); }
    function run() {
      tick = false;
      var y = Math.max(0, Math.min(scrollY, root.scrollHeight - innerHeight)), d = y > last ? 1 : y < last ? -1 : dir;
      if (d !== dir) { dir = d; from = last; }
      last = y;
      if (y < 90 || busy()) away(false);
      else if (dir > 0 && y - from > 12) away(true);
      else if (dir < 0 && from - y > 12) away(false);
    }
    addEventListener('scroll', function () { if (!tick) { tick = true; requestAnimationFrame(run); } }, { passive: true });
    nav.addEventListener('focusin', function () { away(false); });
  })();

  /* ---------- blog: category, search, load more ---------- */
  (function () {
    var box = $('[data-blog]'); if (!box) return;
    var cards = $$('article', box), btns = $$('[data-cat]', $('[data-blog-cats]')), q = $('[data-blog-q]'), more = $('[data-blog-more]'), none = $('[data-blog-none]');
    var STEP = 12, cat = new URLSearchParams(location.search).get('kategori') || '', lim = STEP;
    if (!btns.some(function (b) { return b.dataset.cat === cat; })) cat = '';
    function run() {
      var w = q.value.toLowerCase().trim(), n = 0;
      cards.forEach(function (c) {
        var ok = (!cat || c.dataset.cats.split(' ').indexOf(cat) > -1) && (!w || c.textContent.toLowerCase().indexOf(w) > -1);
        c.hidden = !ok || n >= lim; if (ok) n++;
      });
      btns.forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.cat === cat ? 'true' : 'false'); });
      more.hidden = n <= lim; none.hidden = n > 0;
    }
    btns.forEach(function (b) { b.addEventListener('click', function () { cat = b.dataset.cat; lim = STEP; history.replaceState(null, '', cat ? '?kategori=' + cat : location.pathname); run(); }); });
    q.addEventListener('input', function () { lim = STEP; run(); });
    more.addEventListener('click', function () { lim += STEP; run(); });
    run();
  })();

  /* ---------- article: progress, contents, share ---------- */
  (function () {
    var m = $('[data-article]'); if (!m) return;
    var bar = $('.rd'), links = $$('.ar__toc a'), heads = links.map(function (a) { return $(a.getAttribute('href')); }), tick = false;
    function run() {
      tick = false;
      var r = m.getBoundingClientRect(), on = 0;
      if (bar) bar.style.transform = 'scaleX(' + Math.max(0, Math.min(1, (innerHeight * .4 - r.top) / r.height)) + ')';
      heads.forEach(function (h, i) { if (h.getBoundingClientRect().top < innerHeight * .3) on = i; });
      links.forEach(function (a, i) { a.classList.toggle('is-on', i === on); });
    }
    addEventListener('scroll', function () { if (!tick) { tick = true; requestAnimationFrame(run); } }, { passive: true });
    run();
    var c = $('[data-copy]');
    if (c) c.addEventListener('click', function () {
      navigator.clipboard.writeText(c.dataset.copy).then(function () { c.textContent = 'Tautan tersalin'; setTimeout(function () { c.textContent = 'Salin tautan'; }, 2200); });
    });
    var box = $('[data-tick]'), msg = $('[data-tick-n]');
    if (box) box.addEventListener('change', function () { var n = $$(':checked', box).length; msg.textContent = n === 5 ? 'Lengkap. Keuanganmu bulan ini sudah tertata.' : n + ' dari 5 sudah dicek.'; });
  })();
})();
