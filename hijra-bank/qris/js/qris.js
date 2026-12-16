/* Hijra Bank QRIS page. pin(), receiptClean() and qrisReceipt() are the homepage's (../home/js/home.js). */
(function () {
  'use strict';
  var R = HB.REDUCED;
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  function onScreen(el, fn, margin) {
    new IntersectionObserver(function (e) { fn(e[0].isIntersecting); }, { rootMargin: margin || '0px' }).observe(el);
  }

  /* ---------- homography: pin a 390×844 screen onto four points of a photo ---------- */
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
  // quad: fractions of the photo, clockwise from top-left. grow pushes the edge just under the frame.
  function pin(box, screen, quad, grow) {
    var W = screen.offsetWidth || 390, H = screen.offsetHeight || 844;
    function apply() {
      var w = box.clientWidth, h = box.clientHeight; if (!w) return;
      var p = quad.map(function (q) { return [q[0] * w, q[1] * h]; });
      var cx = (p[0][0] + p[2][0]) / 2, cy = (p[0][1] + p[2][1]) / 2, g = grow || 1.01;
      screen.style.transform = matrix3d(W, H, p.map(function (q) { return [cx + (q[0] - cx) * g, cy + (q[1] - cy) * g]; }));
    }
    apply();
    if (window.ResizeObserver) new ResizeObserver(apply).observe(box);
  }

  function receiptClean(el, amount) {
    var logo = (window.HB_ROOT || '') + 'shared/assets/brand/hijra-logo.png';
    el.classList.add('rc--clean');
    el.innerHTML =
      '<div class="rc__bar"><span>09.41</span><i></i><span class="rc__sig"><b></b><b></b><b></b><b></b></span></div>' +
      '<img class="rcc__logo" src="' + logo + '" alt="">' +
      '<div class="rcc__ok"><svg viewBox="0 0 100 100"><path d="M27 52 L44 68 L74 35"/></svg></div>' +
      '<div class="rcc__t">Pembayaran berhasil</div><div class="rcc__d">4 Des 2026 · 07.42 WIB</div>' +
      '<div class="rc__amt rcc__amt"><span>Rp</span>' + amount + '</div>' +
      '<div class="rcc__list">' +
        '<div><span>Ke</span><b>NETZME OFFICIAL</b></div>' +
        '<div><span>Dari</span><b>Box Utama</b></div>' +
        '<div><span>Metode</span><b>QRIS</b></div>' +
        '<div><span>No. Ref</span><b class="rcc__mono">HJR7Q2N9XK4M</b></div>' +
      '</div>' +
      '<div class="rcc__share">Bagikan bukti</div><div class="rc__done">Selesai</div>';
    return $('.rc__amt', el);
  }
  (function qrisReceipt() {
    var art = $('[data-qris-art]'), el = $('[data-qris-screen]');
    if (!art || !el) return;
    /* two screens in one: the camera scan, then the clean receipt; liveChips() flips data-st (scan → proc → done) */
    var qr = '', seed = 7, n, x, y;
    function rnd() { seed = (seed * 9301 + 49297) % 233280; return seed / 233280; }
    for (y = 0; y < 21; y++) for (x = 0; x < 21; x++) {
      var fin = (x < 7 && y < 7) || (x > 13 && y < 7) || (x < 7 && y > 13);
      if (!fin && rnd() > .52) qr += 'M' + x + ' ' + y + 'h1v1h-1z';
    }
    var fp = function (a, b) { return 'M' + a + ' ' + b + 'h7v7h-7zM' + (a + 1) + ' ' + (b + 1) + 'v5h5v-5zM' + (a + 2) + ' ' + (b + 2) + 'h3v3h-3z'; };
    el.innerHTML =
      '<div class="rcx rcx--scan">' +
        '<div class="rc__bar"><span>09.41</span><i></i><span class="rc__sig"><b></b><b></b><b></b><b></b></span></div>' +
        '<div class="rcs__top">Pindai QRIS</div>' +
        '<div class="rcs__frame"><svg class="rcs__qr" viewBox="-2 -2 25 25"><rect x="-2" y="-2" width="25" height="25" rx="2" fill="#fff"/><path fill="#011419" fill-rule="evenodd" d="' + fp(0, 0) + fp(14, 0) + fp(0, 14) + qr + '"/></svg><b class="rcs__line"></b><i></i><i></i><i></i><i></i></div>' +
        '<div class="rcs__hint">Arahkan kamera ke kode QR</div>' +
        '<div class="rcs__proc"><span></span>Memproses…</div>' +
      '</div><div class="rcx rcx--ok"></div>';
    receiptClean($('.rcx--ok', el), '38.000');
    el.dataset.st = 'done';
    pin(art, el, [[0.41669, 0.46768], [0.47001, 0.45932], [0.53598, 0.65486], [0.48085, 0.66231]], 1.012);
  })();

  /* the hero phone loops scan → processing → receipt; the toast lands with the receipt. A tap on the photo replays it. */
  (function scene() {
    var el = $('[data-qris-screen]'), toast = $('[data-qris-toast]'), hero = $('[data-hero-qris]'), t = [], on = false;
    if (R) return;
    function clear() { t.forEach(clearTimeout); t = []; }
    function at(ms, fn) { t.push(setTimeout(fn, ms)); }
    function run() {
      clear(); if (!on) return;
      el.dataset.st = 'scan'; toast.classList.add('out');
      at(2400, function () { el.dataset.st = 'proc'; });
      at(3600, function () { el.dataset.st = 'done'; });
      at(3900, function () { toast.classList.remove('out'); });
      at(10500, run);
    }
    onScreen(hero, function (v) { on = v; if (v) run(); else clear(); });
    $('[data-qris-art]').addEventListener('click', run);
  })();

  /* ---------- pick the Hijra Box that pays ---------- */
  $('[data-pick]').addEventListener('change', function (e) { $('[data-pick-n]').textContent = e.target.value; });

  /* ---------- four steps: plays through once, then the visitor is in charge ---------- */
  (function steps() {
    var box = $('[data-steps]'), items = $$('[data-step]', box), shots = $$('[data-shot]', box), again = $('[data-steps-play]', box);
    var DUR = 3600, at = 0, timer = 0, playing = false, started = false;
    box.style.setProperty('--dur', DUR + 'ms');
    function show(i) {
      at = i; box.dataset.at = i + 1;
      items.forEach(function (el, k) { el.classList.toggle('is-on', k === i); $('button', el).setAttribute('aria-expanded', k === i ? 'true' : 'false'); });
      shots.forEach(function (el, k) { el.classList.toggle('is-on', k === i); if (k === i) el.removeAttribute('aria-hidden'); else el.setAttribute('aria-hidden', 'true'); });
    }
    function stop() { clearTimeout(timer); playing = false; box.classList.remove('is-playing'); again.hidden = R; }
    function next() { timer = setTimeout(function () { if (at < items.length - 1) { show(at + 1); if (at < items.length - 1) next(); else stop(); } }, DUR); }
    function play() { clearTimeout(timer); show(0); playing = true; again.hidden = true; box.classList.remove('is-playing'); void box.offsetWidth; box.classList.add('is-playing'); next(); }
    items.forEach(function (el, i) { $('button', el).addEventListener('click', function () { stop(); show(i); }); });
    again.addEventListener('click', play);
    show(0);
    if (R) return;
    onScreen(box, function (v) {
      if (v && !started) { started = true; play(); }
      else if (!v && playing) { stop(); started = false; }
    }, '-25% 0px -35% 0px');
  })();

  /* ---------- reveal ---------- */
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
  }, { rootMargin: '0px 0px -8% 0px' });
  $$('.rv').forEach(function (el) { io.observe(el); });

  /* ---------- unduh ---------- */
  var ua = navigator.userAgent;
  if (/iPhone|iPad|iPod/.test(ua)) document.body.dataset.os = 'ios';
  else if (/Android/.test(ua)) document.body.dataset.os = 'android';
  pin($('[data-dl-art]'), $('[data-dl-screen]'), [[0.57049, 0.1224], [0.69586, 0.1224], [0.69586, 0.5944], [0.57049, 0.5944]], 1.006);
})();
