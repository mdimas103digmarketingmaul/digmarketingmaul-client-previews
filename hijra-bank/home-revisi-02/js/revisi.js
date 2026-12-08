/* Hijra Bank home, revisi 01. Uses HB from ../home-exploration/shared/core.js. */
(function () {
  'use strict';
  var R = HB.REDUCED;
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var query = new URLSearchParams(location.search);

  function onScreen(el, fn, margin) {
    new IntersectionObserver(function (e) { fn(e[0].isIntersecting); }, { rootMargin: margin || '0px' }).observe(el);
  }
  function loop(ms, fn, el) {
    var vis = !el, t = 0;
    if (el) onScreen(el, function (v) { vis = v; });
    (function tick() { t = setTimeout(function () { if (vis && !document.hidden) fn(); tick(); }, ms); })();
  }

  /* ---------- Hijra Box tile: the reflective render, with live name, balance and progress on its face ---------- */
  function tile(id) {
    var b = HB.byId(id), el = document.createElement('div');
    el.className = 'tile'; el.style.setProperty('--c', b.hex);
    el.innerHTML = '<img src="assets/photo/tile-' + id + '-v3.webp?v=4" alt="" width="566" height="539" loading="lazy">' +
      '<div class="tile__face"><span class="tile__n">' + b.name + '</span><b class="tile__a"></b>' +
      '<span class="tile__bar"><i></i></span><span class="tile__t"><span class="tile__pct"></span><span>' + HB.fmt(b.target) + '</span></span></div><i class="tile__glare"></i><i class="shine"></i>';
    var sh = $('.shine', el), mu = 'url("' + new URL('assets/photo/tile-' + id + '-v3.webp?v=4', location.href).href + '")';
    sh.style.webkitMaskImage = mu; sh.style.maskImage = mu;
    el._b = { amount: b.amount, target: b.target, full: b.amount };
    paintTile(el);
    return el;
  }
  function paintTile(el) {
    var b = el._b, p = Math.min(1, b.amount / b.target);
    el.querySelector('.tile__a').textContent = HB.fmt(b.amount);
    el.querySelector('.tile__pct').textContent = Math.round(p * 100) + '%';
    el.style.setProperty('--p', p.toFixed(4));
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

  /* ---------- hero: A Genggam (default), B Studio, then the minimal v11 set C–F (internal codes 1, 3, 4–7) ---------- */
  // ?hero=1..6 → A–F. Langit (old code 2) is retired, so the URL number maps onto the internal code below.
  var HERO_CODES = ['1', '3', '4', '5', '6', '7'];
  var hero = $('[data-hero]'), heroNo = HERO_CODES[(+query.get('hero') || 1) - 1] || '1';
  var nav = $('[data-nav]'), art = $('[data-art]'), img = $('[data-hero-img]');
  /* v11 options: photo, screen quad (TL TR BR BL), stage focal point, and whether the copy is white (dark photo) */
  var V11 = {
    '4': { cls: 'hero--kaca', dark: true, src: 'hero-kaca.webp?v=6', q: [[0.47226, 0.29961], [0.57241, 0.24789], [0.67996, 0.69453], [0.5718, 0.74846]], F: { x: .573, y: .50, s: .75 },
      alt: 'Tangan memegang ponsel yang membuka daftar Hijra Box di aplikasi Hijra Bank, di depan partisi kaca bergaris dengan cahaya biru cerulean' },
    '5': { cls: 'hero--plester', dark: false, src: 'hero-plester.webp?v=5', q: [[0.47123, 0.29466], [0.57133, 0.24024], [0.6672, 0.6849], [0.57444, 0.75536]], F: { x: .573, y: .49, s: .75 },
      alt: 'Tangan memegang ponsel yang membuka daftar Hijra Box di aplikasi Hijra Bank, di depan dinding plester biru keabuan dengan bayangan jendela pagi' },
    '6': { cls: 'hero--backdrop', dark: true, src: 'hero-backdrop.webp?v=5', q: [[0.37805, 0.25579], [0.48892, 0.20423], [0.60774, 0.63691], [0.49866, 0.69551]], F: { x: .493, y: .448, s: .75 },
      alt: 'Tangan memegang ponsel yang membuka daftar Hijra Box di aplikasi Hijra Bank, di studio dengan latar biru cerulean polos' },
    '7': { cls: 'hero--beton', dark: false, src: 'hero-beton.webp?v=5', q: [[0.47433, 0.29417], [0.57598, 0.25694], [0.67914, 0.68236], [0.57485, 0.7474]], F: { x: .578, y: .50, s: .75 },
      alt: 'Tangan memegang ponsel yang membuka daftar Hijra Box di aplikasi Hijra Bank, di depan dinding beton putih dan langit biru cerah' }
  }[heroNo];
  var heroDark = heroNo === '1' || heroNo === '3' || !!(V11 && V11.dark);
  if (!heroDark) nav.classList.add('nav--ink');
  if (heroNo === '2') {
    hero.classList.add('hero--langit');
    img.src = 'assets/photo/hero-langit-v4.webp'; img.width = 2400; img.height = 1340;
    img.alt = 'Pria muda berkemeja putih berdiri dengan latar langit biru cerah, melihat ponselnya';
    $('[data-hero-t]').innerHTML = 'Uang tertata.<br>Hidup lebih lapang.';
    $('.hero__lead').textContent = 'Bayar, menabung, dan atur setiap tujuan dari satu aplikasi yang sesuai syariah.';
  } else {
    var screen = $('[data-hero-screen]');
    if (heroDark) hero.classList.add('hero--ink');
    if (heroNo === '1') hero.classList.add('hero--senja');
    if (V11) {
      hero.classList.add('hero--v11', V11.cls);
      img.src = 'assets/photo/' + V11.src; img.alt = V11.alt;
    }
    if (heroNo === '3') {
      img.src = 'assets/photo/hero-studio.webp';
      img.alt = 'Tangan memegang ponsel yang membuka daftar Hijra Box di aplikasi Hijra Bank, di studio biru tinta dengan cahaya cerulean';
    }
    pin(art, screen, V11 ? V11.q : heroNo === '3' ? [[0.52328, 0.27729], [0.62028, 0.25566], [0.7194, 0.67521], [0.61752, 0.71806]] : [[0.4745, 0.2995], [0.5732, 0.2459], [0.6714, 0.6787], [0.5727, 0.7324]], 1.006);
    var app = HB.phone(screen, ['haji', 'qurban', 'rumah', 'darurat', 'sedekah', 'didik', 'liburan', 'nikah']);
    screen.insertAdjacentHTML('beforeend', '<i class="island"></i>');
    if (!R) {
      var max = 0;
      requestAnimationFrame(function () {
        max = app.scroll.offsetHeight - app.scroll.parentNode.offsetHeight;
        if (max > 0) app.scroll.animate([
          { transform: 'translateY(0)' }, { transform: 'translateY(0)', offset: .1 },
          { transform: 'translateY(' + -max + 'px)', offset: .5 }, { transform: 'translateY(' + -max + 'px)', offset: .6 },
          { transform: 'translateY(0)' }
        ], { duration: 24000, iterations: Infinity, easing: 'ease-in-out' });
      });
    }
  }

  /* ---------- QRIS receipt on the café phone: the app's success screen, as in the QRIS Soundbox film ---------- */
  /* a calmer, larger receipt for the product still life: few lines, big type, so it reads cleanly on a phone seen at an angle */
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
  function receipt(el, amount) {
    var logo = (window.HB_ROOT || '') + 'shared/assets/brand/hijra-logo.png', wm = [[30, 60], [200, 60], [120, 250], [250, 270], [20, 370], [190, 410]];
    el.innerHTML =
      '<div class="rc__bar"><span>09.41</span><i></i><span>●●● ▮</span></div>' +
      '<div class="rc__card">' +
        wm.map(function (p) { return '<img class="rc__wm" src="' + logo + '" alt="" style="left:' + p[0] + 'px;top:' + p[1] + 'px">'; }).join('') +
        '<div class="rc__head"><img src="' + logo + '" alt="">' +
          '<div class="rc__ok"><i><svg viewBox="0 0 100 100"><path d="M20 52 L42 73 L82 30"/></svg></i>QRIS Payment Successful</div>' +
          '<p>4 Des 2026, 07.42 WIB</p><p>Transaction No <b>#7f3a9c21e04b5d18</b></p></div>' +
        '<div class="rc__tear"></div>' +
        '<div class="rc__body">' +
          '<div class="rc__l">Payment</div><div class="rc__v">NETZME OFFICIAL</div><div class="rc__s">JAKARTA</div>' +
          '<div class="rc__l">Pay From</div><div class="rc__v">Main Box</div><div class="rc__s">Hijra Bank • <span>Show Box</span></div>' +
          '<div class="rc__tot"><div class="rc__l">Total Payment</div><div class="rc__amt"><span>Rp</span>' + amount + '</div>' +
            '<div class="rc__row"><span>NMID</span><span>ID1025413282258</span></div>' +
            '<div class="rc__row"><span>Terminal ID</span><span>A01</span></div>' +
            '<div class="rc__row"><span>Reff ID</span><span>HJR7Q2N9XK4M</span></div></div>' +
        '</div>' +
      '</div>' +
      '<div class="rc__acts"><span>➤ New QR Scan</span><span>⤴ Share Now</span></div>' +
      '<div class="rc__done">Done</div>';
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

  /* ---------- scroll stage: hero photo → the middle Hijra Box card, side cards slide in (Revolut-style) ---------- */
  (function stage() {
    var sec = $('[data-hs]'), st = $('[data-hs-stage]'), media = $('[data-hs-media]'), frame = $('[data-hs-frame]');
    var next = $('[data-hs-next]'), copy = $('.hero__copy', sec), toastEl = $('[data-toast]'), cards = $$('[data-hs-card]');
    var F = V11 ? V11.F : heroNo === '2' ? { x: .665, y: .47, s: .8 } : heroNo === '1' ? { x: .575, y: .49, s: .75 } : { x: .62, y: .5, s: .75 };
    var G = {}, K = { l2: -2, l1: -1, r1: 1, r2: 2 };
    art.style.transformOrigin = (F.x * 100) + '% ' + (F.y * 100) + '%';
    function clamp(v) { return v < 0 ? 0 : v > 1 ? 1 : v; }
    function ease(t) { return t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; }
    function measure() {
      art.style.transform = '';
      var base = getComputedStyle(art).transform;
      G.base = base === 'none' ? '' : base + ' ';
      var W = st.clientWidth, H = st.clientHeight, ar = art.getBoundingClientRect(), sr = st.getBoundingClientRect();
      G.W = W; G.H = H; G.mob = W < 720;
      G.sx = ar.left - sr.left + ar.width * F.x; G.sy = ar.top - sr.top + ar.height * F.y;
      var cw = G.mob ? W * .6 : Math.max(250, Math.min(W * .23, 400)), ch = cw * 1.38, mh = H * (G.mob ? .5 : .58);
      if (ch > mh) { ch = mh; cw = ch / 1.38; }
      G.cw = cw; G.ch = ch; G.cx = W / 2; G.cy = H - (G.mob ? 24 : Math.max(28, H * .06)) - ch / 2;
      G.gap = G.mob ? 12 : Math.max(18, W * .018); G.sw = cw * .92; G.sh = ch * .9;
      G.s1 = cw / 2 + G.gap + G.sw / 2; G.s2 = G.sw + G.gap; G.ox = G.mob ? snapX(idx) : 0;
      next.style.top = Math.max(0, G.cy - ch / 2 - next.offsetHeight - (G.mob ? 18 : 30)) + 'px';
      G.run = Math.max(1, sec.offsetHeight - H);
      cards.forEach(function (c) {
        var k = K[c.dataset.hsCard], sg = k < 0 ? -1 : 1, x = G.cx + sg * (cw / 2 + G.gap + G.sw / 2) + sg * (Math.abs(k) - 1) * (G.sw + G.gap);
        c.style.width = G.sw + 'px'; c.style.height = G.sh + 'px'; c._x = x - G.sw / 2; c._y = G.cy - G.sh / 2; c._k = Math.abs(k);
      });
    }
    function render(p) {
      var e = ease(clamp((p - .04) / .7)), e2 = ease(clamp((p - .5) / .4)), ec = clamp(p / .28);
      var off = (G.ox || 0) * e2, sc = 1 + (F.s - 1) * e, dx = (G.cx - G.sx) * e + off, dy = (G.cy - G.sy) * e;
      art.style.transform = G.base + 'translate(' + dx.toFixed(1) + 'px,' + dy.toFixed(1) + 'px) scale(' + sc.toFixed(4) + ')';
      var fw = G.cw * sc / F.s, fh = G.ch * sc / F.s, fx = G.sx + dx - fw / 2, fy = G.sy + dy - fh / 2;
      frame.style.width = fw + 'px'; frame.style.height = fh + 'px';
      frame.style.transform = 'translate(' + fx.toFixed(1) + 'px,' + fy.toFixed(1) + 'px)';
      frame.style.opacity = (G.mob || heroNo !== '2') ? e : 1;
      var t = fy * e, l = fx * e, rr = (G.W - fx - fw) * e, bb = (G.H - fy - fh) * e;
      media.style.clipPath = e > 0 ? 'inset(' + t.toFixed(1) + 'px ' + rr.toFixed(1) + 'px ' + bb.toFixed(1) + 'px ' + l.toFixed(1) + 'px round ' + (26 * e).toFixed(1) + 'px)' : '';
      copy.style.opacity = 1 - ec; copy.style.transform = 'translateY(' + (-40 * ec).toFixed(1) + 'px)';
      copy.style.visibility = ec >= 1 ? 'hidden' : '';
      toastEl.style.setProperty('--hs-o', (1 - clamp(p / .12)).toFixed(3));
      next.style.opacity = e2; next.style.transform = 'translateY(' + (30 * (1 - e2)).toFixed(1) + 'px)';
      cards.forEach(function (c) {
        var q = c._k === 1 ? e2 : ease(clamp((p - .6) / .36));
        c.style.opacity = q; c.style.transform = 'translate(' + (c._x + off).toFixed(1) + 'px,' + (c._y + 70 * (1 - q)).toFixed(1) + 'px) scale(' + (.94 + .06 * q).toFixed(3) + ')';
      });
      sec.classList.toggle('is-on', e2 > .5);
      /* light heroes (B, E, G) keep an ink nav; dark ones (A, C, D, F) turn it ink once the photo leaves */
      if (heroDark) nav.classList.toggle('nav--ink', e > .3);
    }
    /* on a phone the finished row can be swiped sideways, one card at a time */
    var idx = 0, drag = null, dots = document.createElement('div');
    function snapX(k) { return k === 0 ? 0 : -(k < 0 ? -1 : 1) * (G.s1 + (Math.abs(k) - 1) * G.s2); }
    function nearest(o) { var best = 0, d = Infinity; for (var k = -2; k <= 2; k++) { var dd = Math.abs(snapX(k) - o); if (dd < d) { d = dd; best = k; } } return best; }
    function paintDots() { $$('i', dots).forEach(function (d, n) { d.classList.toggle('is-on', n === idx + 2); }); }
    dots.className = 'hs__dots'; dots.setAttribute('aria-hidden', 'true'); dots.innerHTML = '<i></i><i></i><i></i><i></i><i></i>';
    st.appendChild(dots); paintDots();
    function settle(k) {
      idx = k; paintDots();
      var f = G.ox, to = snapX(k);
      HB.tween(R ? 1 : 420, function (q) { G.ox = f + (to - f) * q; if (last >= 0) render(last); });
    }
    st.addEventListener('pointerdown', function (e) {
      if (!G.mob || !sec.classList.contains('is-on')) return;
      drag = { x: e.clientX, y: e.clientY, o: G.ox, on: false };
    });
    st.addEventListener('pointermove', function (e) {
      if (!drag) return;
      var mx = e.clientX - drag.x, my = e.clientY - drag.y;
      if (!drag.on) { if (Math.abs(mx) < 8) return; if (Math.abs(my) > Math.abs(mx)) { drag = null; return; } drag.on = true; }
      var lim = G.s1 + G.s2, o = drag.o + mx;
      if (o > lim) o = lim + (o - lim) * .3; if (o < -lim) o = -lim + (o + lim) * .3;
      G.ox = o; render(last);
    });
    function release(e) {
      if (!drag) return;
      if (drag.on) {
        var mx = e.clientX - drag.x, k = nearest(G.ox), k0 = nearest(drag.o);
        if (k === k0 && Math.abs(mx) > 36) k = Math.max(-2, Math.min(2, k0 + (mx < 0 ? 1 : -1)));
        settle(k);
      }
      drag = null;
    }
    st.addEventListener('pointerup', release);
    st.addEventListener('pointercancel', function () { if (drag && drag.on) settle(nearest(G.ox)); drag = null; });

    var raf = 0, last = -1;
    function update() {
      raf = 0;
      var p = clamp(-sec.getBoundingClientRect().top / G.run);
      if (R) p = p > .35 ? 1 : 0;
      if (p === last) return; last = p; render(p);
    }
    function relayout() { measure(); last = -1; update(); }
    relayout();
    window.addEventListener('scroll', function () { if (!raf) raf = requestAnimationFrame(update); }, { passive: true });
    window.addEventListener('resize', function () { requestAnimationFrame(relayout); });
    if (document.fonts) document.fonts.ready.then(relayout);
    img.addEventListener('load', relayout);
  })();

  (function switcher() {
    if (query.has('clean')) return;
    var names = ['Genggam', 'Studio', 'Kaca', 'Plester', 'Backdrop', 'Beton'], bar = document.createElement('nav');
    bar.className = 'xp'; bar.setAttribute('aria-label', 'Pilih hero');
    bar.innerHTML = names.map(function (n, i) {
      var no = String(i + 1);
      return '<a href="?hero=' + no + '"' + (HERO_CODES[i] === heroNo ? ' aria-current="page"' : '') + '>' + 'ABCDEF'[i] + '<span> ' + n + '</span></a>';
    }).join('');
    document.body.appendChild(bar);
    function vis() { bar.classList.toggle('xp--off', window.scrollY > window.innerHeight * .55); }
    window.addEventListener('scroll', vis, { passive: true }); vis();
  })();

  /* Transaction toast: one Hijra moment after another. Nominal ilustrasi. */
  (function toast() {
    var el = $('[data-toast]'), ic = $('[data-toast-ic]'), t = $('[data-toast-t]'), s = $('[data-toast-s]'), a = $('[data-toast-a]');
    var bolt = '<svg viewBox="0 0 24 24"><path d="M13 2L4 14h7l-1 8 9-12h-7z" fill="currentColor" stroke="none"/></svg>';
    var wifi = '<svg viewBox="0 0 24 24"><path d="M2 9a15 15 0 0 1 20 0M5.5 12.5a10 10 0 0 1 13 0M9 16a5 5 0 0 1 6 0"/></svg>';
    var ITEMS = [
      { ic: 'QRIS', bg: '#069ec6', t: 'Pembayaran QRIS berhasil', s: 'Kopi pagi · Box Utama', a: 'Rp38.000' },
      { ic: '<img src="' + HB.iconSrc('pilgrimage') + '" alt="">', bg: '#eef7e6', t: 'Box Umrah bertambah', s: 'Nabung terus!', a: '+Rp500.000', box: 'haji', d: 500000 },
      { ic: bolt, bg: '#f5b301', fg: 'var(--ink)', t: 'Token listrik terkirim', s: 'PLN prabayar', a: 'Rp200.000' },
      { ic: wifi, bg: 'var(--blue)', t: 'Paket data aktif', s: '25 GB · 30 hari', a: 'Rp95.000' },
      { ic: '<img src="' + HB.iconSrc('qurban') + '" alt="">', bg: '#e3f4fa', t: 'Box Qurban bertambah', s: 'Tinggal sedikit lagi', a: '+Rp250.000', box: 'qurban', d: 250000 }
    ];
    var i = 0;
    function show(k) {
      var it = ITEMS[k];
      ic.innerHTML = it.ic; ic.style.background = it.bg; ic.style.color = it.fg || '#fff';
      t.textContent = it.t; s.textContent = it.s; a.textContent = it.a;
      if (it.box && typeof app !== 'undefined') {
        var c = app.find(it.box);
        if (c) { var to = Math.min(c._b.amount + it.d, c._b.target || Infinity); HB.tween(700, (function (f) { return function (p) { c._b.amount = f + (to - f) * p; HB.paint(c); }; })(c._b.amount)); app.add(it.d); }
      }
    }
    show(0);
    if (R) return;
    loop(3400, function () {
      el.classList.add('out');
      setTimeout(function () { i = (i + 1) % ITEMS.length; show(i); el.classList.remove('out'); }, 380);
    }, hero);
  })();

  /* ---------- reveal ---------- */
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
  }, { rootMargin: '0px 0px -8% 0px' });
  $$('.rv').forEach(function (el) { io.observe(el); });

  /* ---------- Hijra Box deck: the reflective tiles fan out, fill up, and tilt toward the pointer ---------- */
  (function deck() {
    var el = $('[data-deck]'); if (!el) return;
    var ids = ['sedekah', 'qurban', 'haji', 'rumah', 'darurat'], tiles = [];
    ids.forEach(function (id, n) {
      var t = tile(id), k = n - 2;
      t.setAttribute('style', t.getAttribute('style') + ';--k:' + k + ';--i:' + Math.abs(k) + ';z-index:' + (10 - Math.abs(k)));
      if (Math.abs(k) === 2) t.classList.add('is-edge');
      if (!R) { t._b.amount = t._b.full * .35; paintTile(t); }
      el.appendChild(t); tiles.push(t);
    });
    if (R) return;
    var done = false, ready = false;
    onScreen(el, function (v) {
      if (!v || done) return; done = true; setTimeout(function () { ready = true; }, 2600);
      tiles.forEach(function (t, n) {
        setTimeout(function () { var f = t._b.amount; HB.tween(1400, function (p) { t._b.amount = f + (t._b.full - f) * p; paintTile(t); }); }, 500 + n * 90);
      });
    }, '0px 0px -15% 0px');
    /* live deposits: every few seconds one box receives a top-up, its balance and bar grow and a light runs over it */
    var ADD = { sedekah: 50000, qurban: 250000, haji: 500000, rumah: 1000000, darurat: 300000 }, turn = 0;
    tiles.forEach(function (t, n) { t._add = ADD[ids[n]]; t.insertAdjacentHTML('beforeend', '<span class="tile__pop" aria-hidden="true"></span>'); });
    loop(2600, function () {
      if (!ready) return;
      var live = tiles.filter(function (t) { return t.offsetParent && t._b.amount + t._add <= t._b.target; });
      if (!live.length) return;
      var t = live[turn++ % live.length], f = t._b.amount, pop = $('.tile__pop', t);
      pop.textContent = '+' + HB.fmt(t._add);
      t.classList.remove('is-hit'); void t.offsetWidth; t.classList.add('is-hit');
      HB.tween(900, function (p) { t._b.amount = f + Math.round(t._add * p / 1000) * 1000; paintTile(t); });
    }, el);
    if (!matchMedia('(pointer: fine)').matches) return;
    var band = el.parentNode, raf = 0;
    band.addEventListener('pointermove', function (e) {
      if (raf) return;
      raf = requestAnimationFrame(function () {
        raf = 0;
        tiles.forEach(function (t) {
          var r = t.getBoundingClientRect(), dx = (e.clientX - (r.left + r.width / 2)) / innerWidth, dy = (e.clientY - (r.top + r.height / 2)) / innerHeight;
          t.style.setProperty('--ry', (dx * 18).toFixed(2) + 'deg'); t.style.setProperty('--rx', (-dy * 14).toFixed(2) + 'deg');
          t.style.setProperty('--gx', (50 + dx * 90).toFixed(1) + '%'); t.style.setProperty('--gy', (40 + dy * 90).toFixed(1) + '%');
        });
      });
    });
    band.addEventListener('pointerleave', function () { tiles.forEach(function (t) { ['--ry', '--rx', '--gx', '--gy'].forEach(function (v) { t.style.removeProperty(v); }); }); });
  })();

  /* ---------- ring: every box in one view, Revolut Pro style ---------- */
  (function ring() {
    var host = $('[data-ring]'); if (!host) return;
    var svg = $('[data-ring-svg]', host), wrap = svg.parentNode, keys = $('[data-ring-keys]', host);
    var L = $('[data-ring-l]', host), V = $('[data-ring-v]', host), S = $('[data-ring-s]', host), ph = $('[data-ring-ph]', host);
    ph.addEventListener('load', function () { ph.hidden = false; }); ph.addEventListener('error', function () { ph.remove(); });
    if (ph.complete && ph.naturalWidth) ph.hidden = false;
    var ids = ['haji', 'rumah', 'darurat', 'qurban', 'sedekah'], data = ids.map(function (id) { return HB.byId(id); });
    var total = data.reduce(function (t, b) { return t + b.amount; }, 0);
    var r = 88, a0 = 26 * Math.PI / 180, span = (360 - 52) * Math.PI / 180, gap = 5 * Math.PI / 180;
    function pt(a) { return (100 + r * Math.cos(a)).toFixed(2) + ' ' + (100 + r * Math.sin(a)).toFixed(2); }
    function arc(s, e) { if (e - s < .001) return ''; return 'M' + pt(s) + 'A' + r + ' ' + r + ' 0 ' + (e - s > Math.PI ? 1 : 0) + ' 1 ' + pt(e); }
    var segs = [], at = a0;
    data.forEach(function (b) {
      var w = span * b.amount / total, path = document.createElementNS('http://www.w3.org/2000/svg', 'path');
      path.setAttribute('stroke', b.hex); svg.appendChild(path);
      var seg = { b: b, s: at + gap / 2, e: at + w - gap / 2, el: path }; segs.push(seg); at += w;
      var li = document.createElement('li');
      li.innerHTML = '<button type="button" aria-pressed="false" style="--c:' + b.hex + '"><i></i>' + b.name + '</button>';
      seg.btn = li.firstChild; keys.appendChild(li);
    });
    function draw(t) { var lim = a0 + span * t; segs.forEach(function (g) { g.el.setAttribute('d', arc(g.s, Math.min(g.e, lim))); }); }
    var cur = -1, touched = false;
    function pick(i) {
      cur = i; wrap.classList.toggle('has-on', i >= 0);
      segs.forEach(function (g, k) { g.el.classList.toggle('is-on', k === i); g.btn.setAttribute('aria-pressed', k === i ? 'true' : 'false'); });
      if (i < 0) { L.textContent = 'Total Hijra Box'; V.textContent = HB.fmt(total); S.textContent = 'Desember 2026'; return; }
      var b = segs[i].b; L.textContent = 'Box ' + b.name; V.textContent = HB.fmt(b.amount);
      S.textContent = Math.round(b.amount / total * 100) + '% dari total · target ' + HB.fmt(b.target);
    }
    segs.forEach(function (g, k) {
      function on() { touched = true; pick(cur === k ? -1 : k); }
      g.el.addEventListener('click', on); g.btn.addEventListener('click', on);
      g.el.addEventListener('mouseenter', function () { touched = true; pick(k); });
    });
    wrap.addEventListener('mouseleave', function () { if (touched) pick(-1); });
    if (R) { draw(1); pick(-1); return; }
    draw(0); V.textContent = HB.fmt(0);
    var started = false;
    onScreen(host, function (v) {
      if (!v || started) return; started = true;
      HB.tween(1800, function (p) { draw(p); V.textContent = HB.fmt(total * p); }, HB.ease.inOut);
      setTimeout(function () {
        loop(2800, function () { if (!touched) pick(cur + 1 >= segs.length ? -1 : cur + 1); }, host);
      }, 2000);
    }, '0px 0px -20% 0px');
  })();

  /* ---------- live chips: each card replays its in-app moment (processing → done → detail) while on screen ---------- */
  (function liveChips() {
    var CFG = {
      qris:    { busy: 'Memproses QRIS…', sub: 'Dari Box Utama', more: 'Ref HJR7Q2N9XK4M · NETZME OFFICIAL' },
      listrik: { busy: 'Membeli token…', sub: 'Dari Box Utama', more: 'Token 4821 7730 1956 0042 8813' },
      pulsa:   { busy: 'Mengaktifkan paket…', sub: 'Dari Box Utama', more: 'Telkomsel · 0812 •••• 4410' },
      kiblat:  { busy: 'Mencari arah kiblat…', sub: 'Membaca kompas', more: 'Maghrib 17.58 WIB · 1 j 12 m lagi' },
      quran:   { busy: 'Membuka surah…', sub: 'Al-Qur’an Hijra', more: '<span class="chip__eq"><i></i><i></i><i></i><i></i></span>Murottal · ayat 10 dari 110' }
    };
    var small = matchMedia('(max-width: 720px)');
    $$('.sc').forEach(function (sc) {
      var img = $('.sc__ph img[src*="scene-"]', sc), chip = $('.chip:not(.chip--voice)', sc);
      if (!img || !chip) return;
      var key = (img.getAttribute('src').match(/scene-(\w+)/) || [])[1], c = CFG[key]; if (!c) return;
      var b = $('b', chip), sm = $('small', chip), st = $('strong', chip), ic = chip.firstElementChild;
      var doneB = b.textContent, doneS = sm.innerHTML, doneSt = st ? st.textContent : '', val = st ? +doneSt.replace(/\D/g, '') : 0;
      ic.insertAdjacentHTML('beforeend', '<em class="chip__ok" aria-hidden="true"></em>');
      chip.insertAdjacentHTML('beforeend', '<span class="chip__more">' + c.more + '</span>');
      var hover = false, t1 = 0, t2 = 0, t3 = 0;
      var phone = key === 'qris' ? $('[data-qris-screen]') : null, voice = $('.chip--voice', sc);
      sc.addEventListener('pointerenter', function () { hover = true; });
      sc.addEventListener('pointerleave', function () { hover = false; });
      $('.sc__ph', sc).addEventListener('click', function () { chip.classList.toggle('is-open'); });
      function run() {
        /* the sequence keeps playing under the pointer; hover only holds the detail line open */
        clearTimeout(t1); clearTimeout(t2); clearTimeout(t3);
        chip.classList.remove('is-done', 'is-open'); chip.classList.add('is-busy');
        b.textContent = c.busy; sm.textContent = c.sub; if (st) st.textContent = 'Rp0';
        var wait = 1400;
        if (phone) {
          wait = 3400; phone.dataset.st = 'scan'; b.textContent = 'Memindai QRIS…'; sm.textContent = 'NETZME OFFICIAL';
          t3 = setTimeout(function () { phone.dataset.st = 'proc'; b.textContent = c.busy; sm.textContent = c.sub; }, 2200);
        }
        t1 = setTimeout(function () {
          if (phone) { phone.dataset.st = 'done'; voice.classList.remove('is-say'); void voice.offsetWidth; voice.classList.add('is-say'); }
          chip.classList.remove('is-busy'); void chip.offsetWidth; chip.classList.add('is-done');
          if (!small.matches) chip.classList.add('is-open');
          b.textContent = doneB; sm.innerHTML = doneS;
          if (st) HB.tween(700, function (p) { st.textContent = HB.fmt(Math.round(val * p / 500) * 500); }, HB.ease.out || HB.ease.inOut);
          t2 = setTimeout(function () { if (!hover) chip.classList.remove('is-open'); }, 3200);
        }, wait);
      }
      if (R) { chip.classList.add('is-done'); return; }
      var first = true;
      onScreen(sc, function (v) { if (v && first) { first = false; setTimeout(run, 500); } }, '0px 0px -15% 0px');
      loop(9000, function () { if (!first) run(); }, sc);
    });
  })();

  /* ---------- lifestyle loops: the Kling clips play muted over the photo once they exist ---------- */
  (function loops() {
    var LOOPS = { listrik: 'assets/video/loop-listrik-v4.mp4', pulsa: 'assets/video/loop-pulsa-v4.mp4', kiblat: 'assets/video/loop-kiblat-v4.mp4', quran: 'assets/video/loop-quran-v4.mp4' };
    Object.keys(LOOPS).forEach(function (k) {
      var img = $('.sc__ph img[src*="scene-' + k + '"]'); if (!img || R) return;
      var v = document.createElement('video');
      v.muted = true; v.loop = true; v.playsInline = true; v.preload = 'none'; v.setAttribute('aria-hidden', 'true');
      img.after(v);
      // keep the slow drift of the photo and the clip on one timeline, so the fade-in does not jump
      v.addEventListener('playing', function () {
        var a = img.getAnimations ? img.getAnimations()[0] : null, b = v.getAnimations ? v.getAnimations()[0] : null;
        if (a && b && a.currentTime != null) b.currentTime = a.currentTime;
      }, { once: true });
      onScreen(img.parentNode, function (on) {
        if (on) { if (!v.src) v.src = LOOPS[k]; v.play().then(function () { v.classList.add('is-ready'); }).catch(function () {}); } else v.pause();
      });
    });
  })();

  /* ---------- Hijra Box goals: full-bleed photo + chips, like Revolut savings ---------- */
  (function goals() {
    var sec = $('[data-goal]'), chips = $$('[data-goal-chips] button'), photos = $$('[data-goal-ph] img');
    var title = $('[data-goal-t]'), holder = $('[data-goal-card]'), cur = null, touched = false;
    var GOALS = {
      haji:   { t: 'Niatkan umrah.<br>Biar box yang menjaga.', p: .34 },
      qurban: { t: 'Qurban tahun ini?<br>Sudah ada box-nya.', p: .72 },
      rumah:  { t: 'Rumah pertama.<br>Mulai dari satu box.', p: .3 }
    };
    function go(id, focus) {
      if (id === cur) return;
      cur = id;
      chips.forEach(function (c) {
        var on = c.dataset.g === id;
        c.setAttribute('aria-selected', on ? 'true' : 'false'); c.tabIndex = on ? 0 : -1;
        if (on && focus) c.focus();
      });
      photos.forEach(function (p) { p.classList.toggle('is-on', p.dataset.g === id); });
      title.classList.add('fade'); holder.classList.add('fade');
      setTimeout(function () {
        title.innerHTML = GOALS[id].t;
        var t = tile(id), b = t._b, to = b.target * GOALS[id].p;
        holder.innerHTML = ''; holder.appendChild(t);
        b.amount = R ? to : b.target * .05; paintTile(t);
        title.classList.remove('fade'); holder.classList.remove('fade');
        if (!R) HB.tween(1600, function (p) { b.amount = b.target * .05 + (to - b.target * .05) * p; paintTile(t); }, HB.ease.inOut);
      }, R ? 0 : 300);
    }
    chips.forEach(function (c, k) {
      c.addEventListener('click', function () { touched = true; go(c.dataset.g); });
      c.addEventListener('keydown', function (e) {
        var d = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0; if (!d) return;
        e.preventDefault(); touched = true; go(chips[(k + d + chips.length) % chips.length].dataset.g, true);
      });
    });
    go('haji');
    if (!R) loop(6500, function () {
      if (touched) return;
      var ids = Object.keys(GOALS); go(ids[(ids.indexOf(cur) + 1) % ids.length]);
    }, sec);
  })();

  /* ---------- chrome shield: leans gently toward the pointer (the shine comes from the video loop once it exists) ---------- */
  (function shield() {
    var el = $('[data-shield]'); if (!el) return;
    var v = $('video', el);
    if (v && !R) onScreen(el, function (on) { if (on) { if (!v.src) v.src = v.dataset.src; v.play().catch(function () {}); } else v.pause(); }, '0px 0px -10% 0px');
    if (R || !matchMedia('(pointer: fine)').matches) return;
    var box = el.closest('.safe'), raf = 0;
    box.addEventListener('pointermove', function (e) {
      if (raf) return;
      raf = requestAnimationFrame(function () {
        raf = 0;
        var r = el.getBoundingClientRect(), dx = (e.clientX - r.left - r.width / 2) / r.width, dy = (e.clientY - r.top - r.height / 2) / r.height;
        el.style.setProperty('--ry', Math.max(-1, Math.min(1, dx)) * 12 + 'deg'); el.style.setProperty('--rx', Math.max(-1, Math.min(1, dy)) * -9 + 'deg');
        el.style.setProperty('--sx', (50 - dx * 60).toFixed(1) + '%');
      });
    });
    box.addEventListener('pointerleave', function () { ['--ry', '--rx', '--sx'].forEach(function (v) { el.style.removeProperty(v); }); });
  })();

  /* ---------- soundbox voice bubble ---------- */
  /* ---------- product still life: the phone shows the real receipt, the soundbox calls out the same amount ---------- */
  (function soundbox() {
    var b = $('[data-sb]'), amt = $('[data-sb-amt]'), list = ['25.000', '18.500', '42.000', '9.000', '120.000'], i = 0;
    var art = $('[data-pr-art]'), scr = $('[data-pr-screen]'), ramt = null;
    if (art && scr) {
      ramt = receiptClean(scr, list[0]);
      pin(art, scr, [[0.53749, 0.13572], [0.65322, 0.11829], [0.59128, 0.65763], [0.47551, 0.64353]], 1.015);
    }
    if (R) return;
    loop(3200, function () {
      i = (i + 1) % list.length;
      if (ramt) { ramt.innerHTML = '<span>Rp</span>' + list[i]; }
      setTimeout(function () { amt.textContent = 'Rp' + list[i]; b.classList.remove('pop'); void b.offsetWidth; b.classList.add('pop'); }, 450);
    }, b);
  })();

  /* ---------- manifesto film ---------- */
  (function film() {
    var fig = $('[data-film]'), v = $('video', fig), snd = $('[data-film-sound]', fig), btn = $('[data-film-play]', fig);
    var loaded = false, paused = R, fromStart = false;
    function load() { if (loaded) return; loaded = true; v.src = window.innerWidth < 900 ? v.dataset.sm : v.dataset.lg; }
    function label() { btn.textContent = v.paused ? 'Putar' : 'Jeda'; }
    v.addEventListener('play', label); v.addEventListener('pause', label); label();
    new IntersectionObserver(function (e) {
      if (e[0].isIntersecting) { load(); if (!paused) v.play().catch(function () {}); } else v.pause();
    }, { threshold: .35 }).observe(fig);
    btn.addEventListener('click', function () { load(); if (v.paused) { paused = false; v.play().catch(function () {}); } else { paused = true; v.pause(); } });
    snd.addEventListener('click', function () {
      load(); v.muted = !v.muted;
      if (!v.muted) { if (!fromStart) { fromStart = true; v.currentTime = 0; } paused = false; v.play().catch(function () {}); }
      snd.setAttribute('aria-pressed', v.muted ? 'false' : 'true');
      snd.textContent = v.muted ? 'Nyalakan suara' : 'Matikan suara';
    });
  })();

  /* ---------- unduh: the real app home on the glossy phone ---------- */
  (function unduh() {
    var ua = navigator.userAgent;
    if (/iPhone|iPad|iPod/.test(ua)) document.body.dataset.os = 'ios';
    else if (/Android/.test(ua)) document.body.dataset.os = 'android';
    pin($('[data-dl-art]'), $('[data-dl-screen]'), [[0.62442, 0.18427], [0.78148, 0.15753], [0.78311, 0.85152], [0.62495, 0.82955]], 1.012);
  })();
})();
