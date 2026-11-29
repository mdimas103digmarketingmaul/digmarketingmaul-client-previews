/* Option 05 — Option 04 plus: Coba Yuk (garments orbit the layered model), the shop as the collection,
   the four roles (each with its value), and a wakaf garden where a butterfly makes flowers bloom. */
HK.ready(function () {
  var A = HK.asset;
  var reduced = HK.reduced;
  var clamp = function (v, a, b) { return Math.min(b, Math.max(a, v)); };
  var smooth = function (t) { t = clamp(t, 0, 1); return t * t * (3 - 2 * t); };
  var ease = function (t) { return t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; };
  var narrow = function () { return innerWidth < 760; };
  var bf = function () { return window.HKButterfly && HKButterfly.instance; };
  function onView(el, fn, th) {
    if (!('IntersectionObserver' in window)) { fn(); return; }
    var io = new IntersectionObserver(function (en) { if (en[0].isIntersecting) { fn(); io.disconnect(); } }, { threshold: th || .3 });
    io.observe(el);
  }

  // a row of damped pendulums (hangers), nudged by the pointer
  function pendulums(els, k, damp) {
    var s = els.map(function () { return { a: 0, v: 0 }; }), running = false, last = 0;
    function step(now) {
      var dt = Math.min(.033, (now - last) / 1000); last = now;
      var moving = false;
      s.forEach(function (p, i) {
        p.v += (-k * p.a - damp * p.v) * dt;
        p.a += p.v * dt;
        if (Math.abs(p.a) > .02 || Math.abs(p.v) > .02) moving = true;
        els[i].style.setProperty('--sw', p.a.toFixed(3) + 'deg');
      });
      if (moving) requestAnimationFrame(step); else running = false;
    }
    function kick(i, imp) {
      if (reduced || !s[i]) return;
      s[i].v += imp;
      if (!running) { running = true; last = performance.now(); requestAnimationFrame(step); }
    }
    function follow(container, sel, gain) {
      var lastX = null;
      container.addEventListener('pointermove', function (e) {
        var el = e.target.closest(sel), vx = lastX == null ? 0 : e.clientX - lastX;
        lastX = e.clientX;
        if (el && Math.abs(vx) > 1) kick(els.indexOf(el), clamp(vx * gain, -40, 40));
      });
      container.addEventListener('pointerleave', function () { lastX = null; });
    }
    function wave(imp, gap) { els.forEach(function (el, i) { setTimeout(function () { kick(i, imp); }, i * gap); }); }
    return { kick: kick, follow: follow, wave: wave };
  }

  // ——— 1 · hero: metamorphosis ———
  var meta = HKMeta.mount(document.querySelector('[data-room]'));

  // ——— 2 · Coba Yuk: the garments orbit beside the model. Swipe (or drag, arrows, trackpad) and the garment
  //     that reaches the middle is put on her. Tap a garment at the side to bring it straight in. ———
  var room = document.querySelector('[data-tryroom]');
  var orbit = room.querySelector('[data-orbit]');
  var cobaEl = room.querySelector('[data-coba]');
  var hookSvg = '<svg class="ob__hook" viewBox="0 0 34 56" aria-hidden="true"><path d="M17 56V22c0-4 7-6 7-12a7 7 0 0 0-14 0c0 1.6.6 2.8 1.6 3.6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>';
  function cutPath(it, c) { return A('img/products/clean/' + it.id + '-' + c.id + '.webp'); }

  HKCoba.mount(cobaEl, { base: '../try-me/', cut: cutPath, start: { top: 'top-03', topColor: 'cream', hijab: 'hijab-01', bottom: 'bottom-01' } }).then(function (coba) {
    var TOPS = coba.byCat.top, N = TOPS.length;
    orbit.innerHTML = TOPS.map(function (it, i) {
      var n = (it.colors || []).length;
      return '<button type="button" class="ob" role="option" aria-selected="false" data-i="' + i + '" aria-label="Coba ' + (it.short || it.name) + '">' +
        '<span class="ob__float">' + hookSvg + '<img class="ob__img" src="' + cutPath(it, coba.colorOf(it)) + '" alt="" draggable="false"></span>' +
        '<span class="ob__name"><b>' + (it.short || it.name) + '</b>' + (n > 1 ? '<small>' + n + ' warna</small>' : '') + '</span></button>';
    }).join('');
    var OB = [].slice.call(orbit.querySelectorAll('.ob'));
    var pos = TOPS.indexOf(coba.items[coba.state.top]), target = pos, applied = pos, L = {};
    function wrapK(k) { k = ((k % N) + N) % N; return k > N / 2 ? k - N : k; }
    function measure() {
      var rr = room.getBoundingClientRect(), sr = coba.stage.getBoundingClientRect();
      L = { cx: sr.left - rr.left + sr.width / 2, sw: sr.width, top: sr.top - rr.top, sh: sr.height, gw: OB[0].offsetWidth, n: narrow() };
    }
    // where a garment |k| slots away from the model sits (offset from the model's centre line)
    function slot(a) {
      var g = L.gw, first = L.sw / 2 + g * (L.n ? .22 : .5);
      return {
        dx: first + (a - 1) * g * (L.n ? .8 : .84) * (1 - (a - 1) * .07),
        y: L.top + L.sh * (L.n ? .2 : .15) + (a - 1) * L.sh * .03,
        s: Math.max(.45, 1 - (a - 1) * .15),
        o: clamp(1.2 - (a - 1) * .3, 0, 1)
      };
    }
    function paint() {
      var cur = Math.round(pos);
      OB.forEach(function (b, i) {
        var k = wrapK(i - pos), a = Math.abs(k), sign = k < 0 ? -1 : 1, dx, y, s, o;
        if (a < 1) { // gliding onto (or off) the model
          var p = slot(1), t = smooth(a);
          dx = p.dx * t; y = L.top + L.sh * .22 + (p.y - L.top - L.sh * .22) * t; s = .62 + (p.s - .62) * t; o = smooth((a - .18) / .6);
        } else { var q = slot(a); dx = q.dx; y = q.y; s = q.s; o = q.o; }
        b.style.transform = 'translate3d(' + (L.cx + sign * dx - L.gw / 2).toFixed(1) + 'px,' + y.toFixed(1) + 'px,0) scale(' + s.toFixed(3) + ')';
        b.style.opacity = o.toFixed(3);
        b.style.zIndex = a < 1 ? 30 : Math.round(20 - a * 2);
        b.classList.toggle('is-near', a > .55 && a < 1.45);
        b.setAttribute('aria-selected', ((i - cur) % N + N) % N === 0);
        b.tabIndex = a < 1.5 ? 0 : -1;
      });
    }
    var running = false, last = 0;
    function tick(now) {
      var dt = Math.min(.05, (now - last) / 1000); last = now;
      if (!drag) pos += (target - pos) * (reduced ? 1 : 1 - Math.exp(-dt * 8.5));
      if (Math.abs(target - pos) < .002 && !drag) pos = target;
      var idx = ((Math.round(target) % N) + N) % N;
      if (idx !== applied && !drag && Math.abs(target - pos) < .45) put(idx);
      paint();
      if (drag || pos !== target) requestAnimationFrame(tick); else running = false;
    }
    function kick() { if (!running) { running = true; last = performance.now(); requestAnimationFrame(tick); } }
    function go(step) { target = Math.round(target) + step; kick(); }
    function goTo(i) { target = Math.round(target) + wrapK(i - Math.round(target)); kick(); }
    function put(i) {
      applied = i;
      coba.select('top', TOPS[i].id);
      coba.stage.classList.remove('is-swap'); void coba.stage.offsetWidth; coba.stage.classList.add('is-swap');
    }

    // drag / swipe anywhere in the room (the zoomed photo keeps its own panning)
    var drag = null, dragged = false;
    room.addEventListener('pointerdown', function (e) {
      if (e.target.closest('.cy__bar, .orbit__nav') || coba.stage.classList.contains('is-zoomed') || (e.pointerType === 'mouse' && e.button !== 0)) return;
      drag = { x: e.clientX, y: e.clientY, p: pos, t: performance.now(), on: false, v: 0, lx: e.clientX, lt: performance.now() };
    });
    addEventListener('pointermove', function (e) {
      if (!drag) return;
      var dx = e.clientX - drag.x;
      if (!drag.on) {
        if (Math.abs(dx) < 8 || Math.abs(dx) < Math.abs(e.clientY - drag.y)) { if (Math.abs(e.clientY - drag.y) > 12) drag = null; return; }
        drag.on = true; room.classList.add('is-dragging'); kick();
      }
      var unit = slot(2).dx - slot(1).dx || 120, now = performance.now();
      drag.v = (e.clientX - drag.lx) / Math.max(1, now - drag.lt); drag.lx = e.clientX; drag.lt = now;
      pos = drag.p - dx / unit;
      e.preventDefault();
    }, { passive: false });
    addEventListener('pointerup', function () {
      if (!drag) return;
      if (drag.on) {
        var unit = slot(2).dx - slot(1).dx || 120;
        var moved = pos - drag.p, fling = clamp(-drag.v * 70 / unit, -.6, .6);
        // a short flick still moves one garment; the release never jumps more than one past the finger
        target = Math.abs(moved) < .5 && Math.abs(drag.v) > .25 ? Math.round(drag.p) + (drag.v < 0 ? 1 : -1) : Math.round(pos + fling);
        dragged = true; setTimeout(function () { dragged = false; }, 0);
      }
      drag = null; room.classList.remove('is-dragging'); kick();
    });
    room.addEventListener('click', function (e) {
      var b = e.target.closest('.ob');
      if (!b || dragged) return;
      goTo(+b.dataset.i);
    });
    room.querySelector('[data-orbit-prev]').addEventListener('click', function () { go(-1); });
    room.querySelector('[data-orbit-next]').addEventListener('click', function () { go(1); });
    orbit.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowRight') { go(1); e.preventDefault(); }
      if (e.key === 'ArrowLeft') { go(-1); e.preventDefault(); }
    });
    // trackpad: a sideways swipe moves one garment at a time
    var wheelAt = 0;
    room.addEventListener('wheel', function (e) {
      if (Math.abs(e.deltaX) < Math.abs(e.deltaY) || Math.abs(e.deltaX) < 14) return;
      e.preventDefault();
      var now = performance.now();
      if (now - wheelAt > 420) { wheelAt = now; go(e.deltaX > 0 ? 1 : -1); }
    }, { passive: false });

    // a colour picked in the bar changes the garment in the orbit too
    cobaEl.addEventListener('hk:coba:change', function (e) {
      if (e.detail.cat !== 'top') return;
      var i = TOPS.indexOf(e.detail.item);
      if (i > -1) OB[i].querySelector('.ob__img').src = cutPath(e.detail.item, e.detail.color);
    });

    // the butterfly's second rest in this section: the top-left corner of the bar under the model
    var bar = cobaEl.querySelector('.cy__bar');
    if (bar) {
      bar.setAttribute('data-perch', 'coba-bar'); bar.dataset.perchX = '.04'; bar.dataset.perchY = '0'; bar.dataset.perchDy = '-14';
      bar.dataset.perchSize = '32'; bar.dataset.perchFocus = '.82'; bar.dataset.perchMx = '.9';
      var b0 = bf(); if (b0) b0.refresh();
    }
    // first look: the garments fan out from behind the model
    room.classList.add('is-waiting');
    measure(); paint();
    onView(room, function () { room.classList.remove('is-waiting'); room.classList.add('is-in'); }, .3);
    addEventListener('resize', function () { measure(); paint(); });
    addEventListener('load', function () { measure(); paint(); });
    if ('ResizeObserver' in window) new ResizeObserver(function () { measure(); paint(); }).observe(coba.stage);
  });

  // ——— 4 · Cerita: four panels side by side; the open one is wide and tells its value. Touch / hover / click
  //     opens a panel; while nobody touches them they take turns slowly. No pinned scrolling. ———
  var ROLES = [
    { img: 'img/about/anak.jpg', pos: '45% 35%', role: 'Sebagai anak', value: 'Tumbuh', line: 'Selalu ada proses untuk menjadi lebih baik.', alt: 'Perempuan berhijab memeluk ibunya di sofa' },
    { img: 'img/about/ibu.jpg', pos: '50% 30%', role: 'Sebagai ibu', value: 'Menemani', line: 'Hadir di setiap cerita, besar maupun sederhana.', alt: 'Ibu berhijab tertawa sambil memeluk dua anaknya' },
    { img: 'img/about/istri.jpg', pos: '42% 40%', role: 'Sebagai istri', value: 'Berbagi', line: 'Karena kebaikan akan lebih berarti ketika dibagikan.', alt: 'Pasangan suami istri berbincang di ruang keluarga' },
    { img: 'img/about/pekerja.jpg', pos: '62% 30%', role: 'Sebagai pekerja', value: 'Bermakna', line: 'Menjadikan setiap langkah punya arti.', alt: 'Perempuan berhijab berdiri di kereta dalam perjalanan kerja' }
  ];
  var rolesEl = document.querySelector('[data-roles]');
  rolesEl.innerHTML = ROLES.map(function (r, i) {
    return '<button type="button" class="rp' + (i ? '' : ' is-on') + '" role="tab" aria-selected="' + !i + '" data-rp="' + i + '">' +
      '<img src="' + A(r.img) + '" alt="' + r.alt + '" loading="lazy" style="object-position:' + r.pos + '">' +
      '<span class="rp__text"><small>' + r.role + '</small><b>' + r.value + '.</b><span class="rp__line">' + r.line + '</span></span></button>';
  }).join('');
  var RP = [].slice.call(rolesEl.querySelectorAll('.rp')), rpNow = 0, rpTimer = null, rpHold = false;
  function markRole(i) { rpNow = i; RP.forEach(function (b, k) { b.classList.toggle('is-on', k === i); b.setAttribute('aria-selected', k === i); }); }
  function openRole(i) {
    markRole(i);
    if (narrow()) { var b = RP[i]; rolesEl.scrollTo({ left: b.offsetLeft - (rolesEl.clientWidth - b.offsetWidth) / 2, behavior: reduced ? 'auto' : 'smooth' }); }
  }
  rolesEl.addEventListener('click', function (e) { var b = e.target.closest('.rp'); if (b) openRole(+b.dataset.rp); });
  rolesEl.addEventListener('mouseover', function (e) { var b = e.target.closest('.rp'); if (b && !narrow() && +b.dataset.rp !== rpNow) openRole(+b.dataset.rp); });
  rolesEl.addEventListener('mouseenter', function () { rpHold = true; });
  rolesEl.addEventListener('mouseleave', function () { rpHold = false; });
  rolesEl.addEventListener('focusin', function (e) { var b = e.target.closest('.rp'); if (b) openRole(+b.dataset.rp); });
  // phones: the panel that scrolls into the middle is the open one
  rolesEl.addEventListener('scroll', function () {
    if (!narrow()) return;
    var mid = rolesEl.scrollLeft + rolesEl.clientWidth / 2, best = 0, bd = 1e9;
    RP.forEach(function (b, k) { var d = Math.abs(b.offsetLeft + b.offsetWidth / 2 - mid); if (d < bd) { bd = d; best = k; } });
    if (best !== rpNow) markRole(best);
  }, { passive: true });
  if ('IntersectionObserver' in window && !reduced) new IntersectionObserver(function (en) {
    clearInterval(rpTimer);
    if (en[0].isIntersecting) rpTimer = setInterval(function () { if (!rpHold && !narrow()) openRole((rpNow + 1) % ROLES.length); }, 5200);
  }, { threshold: .45 }).observe(rolesEl);

  // ——— 5 · wakaf: the butterfly on the 2,5% tag lifts off, carries pollen to every flower (each one blooms)
  //     and comes home to the tag. Hovering the tag lets golden pollen drift down toward the garden. ———
  var htag = document.querySelector('[data-htag]');
  var htagMark = htag.querySelector('.htag__mark');
  onView(htag, function () { htag.classList.add('is-in'); }, .4);
  (function garden() {
    var box = document.querySelector('[data-garden]');
    var W = narrow() ? 640 : 1440, H = 330;
    var spots = narrow()
      ? [[90, 150, 'clay'], [230, 112, 'rose'], [380, 160, 'terra'], [540, 124, 'cream']]
      : [[150, 168, 'clay'], [330, 118, 'rose'], [505, 186, 'terra'], [690, 132, 'cream'], [880, 172, 'clay'], [1065, 112, 'rose'], [1260, 160, 'terra']];
    var PET = { clay: ['#E3B49A', '#D9A285'], rose: ['#E8C9C0', '#DDB2A6'], terra: ['#C9714A', '#B55B32'], cream: ['#F5E8CE', '#EAD7B4'] };
    var svg = '<svg class="garden__svg" viewBox="0 0 ' + W + ' ' + H + '" preserveAspectRatio="xMidYMax meet">' +
      '<defs><radialGradient id="flglow"><stop offset="0" stop-color="#F6D38C" stop-opacity=".55"/><stop offset=".45" stop-color="#F0C97A" stop-opacity=".18"/><stop offset="1" stop-color="#F0C97A" stop-opacity="0"/></radialGradient></defs>' +
      '<path class="garden__ground" d="M0 ' + (H - 26) + ' C ' + W * .25 + ' ' + (H - 44) + ', ' + W * .55 + ' ' + (H - 10) + ', ' + W + ' ' + (H - 32) + ' L ' + W + ' ' + H + ' L 0 ' + H + ' Z"/>';
    spots.forEach(function (s, i) {
      var x = s[0], y = s[1], bend = (i % 2 ? 1 : -1) * 14, c = PET[s[2]], n = s[2] === 'cream' ? 8 : 6;
      svg += '<g class="fl" data-fl="' + i + '">' +
        '<path class="fl__stem" d="M' + x + ' ' + (H - 20) + ' C ' + (x + bend) + ' ' + (H - 90) + ', ' + (x - bend) + ' ' + (y + 70) + ', ' + x + ' ' + (y + 10) + '"/>' +
        '<path class="fl__leaf" d="M' + (x + bend * .15).toFixed(1) + ' ' + Math.round(y + 52 + (H - 20 - y - 52) * (.42 + i % 3 * .1)) + ' c ' + (bend * 2.2) + ' -6, ' + (bend * 3) + ' -26, ' + (bend * 2.6) + ' -34 c ' + (-bend * 1.6) + ' 2, ' + (-bend * 2.6) + ' 16, ' + (-bend * 2.6) + ' 34 z"/>' +
        '<g class="fl__head" transform="translate(' + x + ' ' + y + ')">' +
          '<circle class="fl__glow" r="58"/>';
      for (var k = 0; k < n; k++) svg += '<g class="pt" style="--r:' + (k * 360 / n) + 'deg;--k:' + k + '"><ellipse cx="0" cy="-21" rx="' + (n === 8 ? 9.5 : 12.5) + '" ry="21" fill="' + c[k % 2] + '"/></g>';
      svg += '<path class="fl__bud" d="M0 6 C -11 2, -10 -14, 0 -22 C 10 -14, 11 2, 0 6 Z"/>' +
          '<circle class="fl__core" r="8.5"/></g></g>';
    });
    svg += '</svg><div class="garden__bf">' + HK.svg('butterfly') + '</div>';
    box.innerHTML = svg;
    var bfEl = box.querySelector('.garden__bf'), fls = [].slice.call(box.querySelectorAll('.fl')), pos = null, busy = false, queue = [];
    function headXY(i) {
      var r = fls[i].querySelector('.fl__core').getBoundingClientRect(), b = box.getBoundingClientRect();
      return { x: r.left + r.width / 2 - b.left, y: r.top + r.height / 2 - b.top };
    }
    function place(p) { bfEl.style.transform = 'translate3d(' + p.x.toFixed(1) + 'px,' + p.y.toFixed(1) + 'px,0)'; pos = p; }
    function pollen(p, burst) {
      var n = burst ? 14 : 1;
      for (var k = 0; k < n; k++) {
        var d = document.createElement('i');
        d.className = 'pollen'; d.style.left = p.x + 'px'; d.style.top = p.y + 'px';
        box.appendChild(d);
        var a = Math.random() * Math.PI * 2, r = burst ? 18 + Math.random() * 34 : 6 + Math.random() * 10;
        var an = d.animate([
          { transform: 'translate(-50%,-50%) scale(1)', opacity: .95 },
          { transform: 'translate(calc(-50% + ' + (Math.cos(a) * r).toFixed(1) + 'px), calc(-50% + ' + (Math.sin(a) * r + (burst ? 10 : 26)).toFixed(1) + 'px)) scale(.4)', opacity: 0 }
        ], { duration: burst ? 1100 : 1400, easing: 'cubic-bezier(.2,.7,.3,1)' });
        an.onfinish = (function (el) { return function () { el.remove(); }; })(d);
      }
    }
    function bloom(i) { fls[i].classList.add('is-open'); }
    // the tag's butterfly, in garden coordinates
    function homeXY() {
      var r = htagMark.getBoundingClientRect(), b = box.getBoundingClientRect();
      return { x: r.left + r.width / 2 - b.left, y: r.top + r.height / 2 - b.top };
    }
    function flight(to, arrive) {
      if (reduced || !pos) { place(to); arrive(); return; }
      var from = pos, t0 = performance.now(), D = clamp(Math.hypot(to.x - from.x, to.y - from.y) * 2.2, 900, 1900), lastDrop = 0;
      var lift = Math.min(120, 40 + Math.abs(to.x - from.x) * .25);
      bfEl.classList.add('is-flying');
      (function step(now) {
        var t = clamp((now - t0) / D, 0, 1), e = ease(t);
        var p = { x: from.x + (to.x - from.x) * e, y: from.y + (to.y - from.y) * e - Math.sin(Math.PI * e) * lift + Math.sin(t * 18) * 4 };
        place(p);
        bfEl.style.setProperty('--tilt', ((to.x - from.x) > 0 ? 8 : -8) * Math.sin(Math.PI * e) + 'deg');
        if (now - lastDrop > 45) { pollen({ x: p.x, y: p.y + 10 }, false); lastDrop = now; }
        if (t < 1) requestAnimationFrame(step); else { bfEl.classList.remove('is-flying'); arrive(); }
      })(t0);
    }
    function leave() {
      if (bfEl.classList.contains('is-out')) return;
      place(homeXY());
      htag.classList.add('is-away'); bfEl.classList.add('is-out');
    }
    function fly(i, done) {
      leave();
      var to = headXY(i); to = { x: to.x, y: to.y - 16 };
      flight(to, function () { bloom(i); pollen({ x: to.x, y: to.y + 16 }, true); setTimeout(done, 650); });
    }
    function goHome() {
      flight(homeXY(), function () { bfEl.classList.remove('is-out'); htag.classList.remove('is-away'); busy = false; });
    }
    function next() {
      if (!queue.length) { goHome(); return; }
      busy = true;
      fly(queue.shift(), next);
    }
    function visit(i) { queue.push(i); if (!busy) { busy = true; next(); } }
    var order = narrow() ? [0, 1, 2, 3] : [0, 1, 2, 3, 4, 5, 6];
    onView(box, function () { setTimeout(function () { order.forEach(visit); }, 900); }, .5);
    // hover a flower: no movement, just light; golden pollen drifts up from it
    var glowing = null, sparkT = null;
    function rise(p, down) {
      var d = document.createElement('i');
      d.className = 'pollen pollen--rise';
      d.style.left = (p.x + (Math.random() - .5) * 34) + 'px'; d.style.top = (p.y + (Math.random() - .5) * 18) + 'px';
      box.appendChild(d);
      var dy = down ? 90 + Math.random() * 120 : -(60 + Math.random() * 50);
      var an = d.animate([
        { transform: 'translate(-50%,-50%) scale(.6)', opacity: 0 },
        { transform: 'translate(-50%,-50%) translateY(' + (down ? 10 : -14) + 'px) scale(1)', opacity: .95, offset: .25 },
        { transform: 'translate(-50%,-50%) translate(' + ((Math.random() - .5) * (down ? 70 : 26)).toFixed(1) + 'px,' + dy.toFixed(0) + 'px) scale(.5)', opacity: 0 }
      ], { duration: (down ? 2600 : 1900) + Math.random() * 900, easing: 'cubic-bezier(.25,.6,.35,1)' });
      an.onfinish = function () { d.remove(); };
    }
    function sparkle() { if (glowing) rise(headXY(+glowing.dataset.fl), false); }
    box.addEventListener('mouseover', function (e) {
      var f = e.target.closest('.fl');
      if (f === glowing) return;
      if (glowing) glowing.classList.remove('is-glow');
      glowing = f; clearInterval(sparkT);
      if (f && !reduced) { f.classList.add('is-glow'); sparkle(); sparkT = setInterval(sparkle, 140); }
    });
    box.addEventListener('mouseleave', function () { if (glowing) glowing.classList.remove('is-glow'); glowing = null; clearInterval(sparkT); });
    box.addEventListener('click', function (e) { var f = e.target.closest('.fl'); if (f) visit(+f.dataset.fl); });
    // hover the tag: its butterfly glows and lets pollen fall toward the garden
    var tagT = null;
    htag.addEventListener('mouseenter', function () {
      if (reduced) return;
      tagT = setInterval(function () { if (!htag.classList.contains('is-away')) rise(homeXY(), true); }, 120);
    });
    htag.addEventListener('mouseleave', function () { clearInterval(tagT); });
    addEventListener('resize', function () { if (!busy && bfEl.classList.contains('is-out') === false) return; if (!busy) place(homeXY()); });
    // only one butterfly on screen: the page butterfly steps aside while the garden one is out
    // (meta.js re-shows the page butterfly on every scroll, so this goes through a class, not hide())

  })();

  // ——— social: the semicircles rise and open as the section scrolls in ———
  var social = document.querySelector('[data-social-sec]');
  function paintSocial() {
    var r = social.getBoundingClientRect(), p = clamp((innerHeight - r.top) / (innerHeight * .9), 0, 1);
    social.style.setProperty('--rise', smooth(p).toFixed(3));
  }

  // ——— 6 · Koleksi: a wooden wardrobe. Each cubby holds one product with every colour hung side by side on
  //     its rod. The cursor parts the colours and lifts the one under it; click a garment to see it up close. ———
  var WARDROBE = [
    { slug: 'love-button-cardigan', id: 'top-03', colors: [['cream', 'Cream', '#EFE5D3'], ['misty-blue', 'Misty Blue', '#BFC4C8'], ['latte', 'Latte', '#CDBBA4']] },
    { slug: 'velvet-bludru', id: 'top-01', colors: [['teal', 'Teal', '#1F5F73'], ['navy', 'Navy', '#1E2A55'], ['dusty-pink', 'Dusty Pink', '#B77F8A'], ['charcoal', 'Charcoal', '#3C3C40']] },
    { slug: 'eyelet-cotton-shirt', id: 'top-02', colors: [['dusty-pink', 'Dusty Pink', '#E2A9A3'], ['cream', 'Cream', '#F1E9D8']] },
    { slug: 'sailor-korea-bordir', id: 'top-05', colors: [['putih-navy', 'Putih Navy', '#F4F2EE'], ['pink', 'Pink', '#E7AFAE'], ['biru-muda', 'Biru Muda', '#C9D6DE'], ['beige', 'Beige', '#E3D2BC'], ['sage', 'Sage', '#B9C4A8']] },
    { slug: 'babydoll-evening', id: 'top-04', colors: [['hitam', 'Hitam', '#232021']] },
    { slug: 'daisy-kancing-pita', id: 'top-08', colors: [['putih', 'Putih', '#F3F1EA'], ['biru-muda', 'Biru Muda', '#C9D8E6'], ['pink', 'Pink', '#EBC4C4'], ['sage', 'Sage', '#BCC7AE']] },
    { slug: 'gold-button-cardigan', id: 'top-06', colors: [['hitam', 'Hitam', '#1D1B1B'], ['pink', 'Pink', '#EBB4A8']] },
    { slug: 'denim-soft-jeans-bordir', id: 'top-07', colors: [['light-wash', 'Light Wash', '#8FB0D6']] },
    { slug: 'tunik-bunga-maebae', id: 'top-09', colors: [['sky', 'Sky', '#CFDCE3'], ['champagne', 'Champagne', '#E9D6C4']] }
  ];
  function wcut(w, c) { return A('img/products/clean/' + w.id + '-' + c + '.webp'); }
  var cubbies = document.querySelector('[data-cubbies]');
  cubbies.innerHTML = WARDROBE.map(function (w, i) {
    var p = HK.product(w.slug), n = w.colors.length;
    return '<li class="cub" style="--i:' + i + '"><div class="cub__box" data-box="' + i + '">' +
      '<span class="cub__rod" aria-hidden="true"></span>' +
      w.colors.map(function (c, k) {
        return '<button type="button" class="cg" data-cub="' + i + '" data-c="' + k + '" style="z-index:' + (n - k) + '" aria-label="Lihat ' + p.name + ' warna ' + c[1] + '">' +
          '<span class="cg__swing">' + hookSvg.replace('ob__hook', 'cg__hook') + '<img class="cg__img" src="' + wcut(w, c[0]) + '" alt="" loading="lazy" draggable="false"></span></button>';
      }).join('') +
      '<span class="cub__label" aria-hidden="true"><b>' + (p.short || p.name) + '</b><small data-cname>' + (n > 1 ? n + ' warna' : w.colors[0][1]) + '</small></span>' +
    '</div></li>';
  }).join('');
  var wardrobe = document.querySelector('[data-wardrobe]');
  onView(wardrobe, function () { wardrobe.classList.add('is-in'); setTimeout(function () { cgSwing.wave(24, 40); }, 600); }, .2);
  var boxes = [].slice.call(cubbies.querySelectorAll('.cub__box'));
  var CG = [].slice.call(cubbies.querySelectorAll('.cg'));
  var cgSwing = pendulums(CG.map(function (b) { return b.querySelector('.cg__swing'); }), 38, 3.4);
  // spread: resting colours overlap like a real rack; the hovered one lifts, its neighbours step aside
  function layoutBox(bi, hot) {
    var box = boxes[bi], gs = [].slice.call(box.querySelectorAll('.cg')), n = gs.length, W = box.clientWidth;
    var step = n > 1 ? Math.min(W * .15, (W * .9 - W * .52) / (n - 1)) : 0;
    gs.forEach(function (g, k) {
      var x = (k - (n - 1) / 2) * step, lift = 0;
      if (hot != null && n > 1) {
        if (k === hot) lift = -8; else x += (k < hot ? -1 : 1) * W * .055;
      }
      g.style.setProperty('--x', x.toFixed(1) + 'px');
      g.style.setProperty('--lift', lift + 'px');
      g.style.zIndex = hot === k ? 20 : n - k;
      g.classList.toggle('is-hot', hot === k);
    });
    var w = WARDROBE[bi], lab = box.querySelector('[data-cname]');
    lab.textContent = hot != null ? w.colors[hot][1] : (w.colors.length > 1 ? w.colors.length + ' warna' : w.colors[0][1]);
  }
  function layoutAll() { boxes.forEach(function (b, i) { layoutBox(i, null); }); }
  layoutAll();
  addEventListener('resize', layoutAll);
  var lastBox = -1, lastHot = -1, lastPX = null;
  cubbies.addEventListener('pointermove', function (e) {
    if (e.pointerType !== 'mouse') return;
    var box = e.target.closest('.cub__box');
    if (!box) return;
    var bi = +box.dataset.box, gs = [].slice.call(box.querySelectorAll('.cg'));
    var best = 0, bd = 1e9;
    gs.forEach(function (g, k) { var r = g.getBoundingClientRect(), d = Math.abs(r.left + r.width / 2 - e.clientX); if (d < bd) { bd = d; best = k; } });
    if (bi !== lastBox && lastBox > -1) layoutBox(lastBox, null);
    if (bi !== lastBox || best !== lastHot) { layoutBox(bi, best); }
    // the garments sway with the cursor as it passes
    var vx = lastPX == null ? 0 : e.clientX - lastPX; lastPX = e.clientX;
    if (Math.abs(vx) > 1) gs.forEach(function (g) { cgSwing.kick(CG.indexOf(g), clamp(vx * 1.6, -30, 30)); });
    lastBox = bi; lastHot = best;
  });
  cubbies.addEventListener('pointerleave', function () { if (lastBox > -1) layoutBox(lastBox, null); lastBox = lastHot = -1; lastPX = null; });

  // the close look
  var pv = document.createElement('div');
  pv.className = 'pv'; pv.hidden = true;
  pv.setAttribute('role', 'dialog'); pv.setAttribute('aria-modal', 'true'); pv.setAttribute('aria-label', 'Detail produk');
  pv.innerHTML = '<div class="pv__scrim" data-pv-close></div>' +
    '<div class="pv__card"><div class="pv__stage"><img class="pv__img" alt=""></div>' +
      '<div class="pv__info"><p class="pv__cat"></p><h3 class="pv__name"></h3><p class="pv__mat"></p>' +
        '<p class="pv__cname"></p><div class="pv__dots" role="radiogroup" aria-label="Warna"></div>' +
        '<div class="pv__actions"><a class="btn btn--shop pv__buy" target="_blank" rel="noopener"><span data-icon="bag"></span>Lihat di Shopee</a>' +
        '<a class="pv__try" href="#coba">Coba Yuk di model</a></div></div>' +
      '<button type="button" class="pv__btn pv__close" data-pv-close aria-label="Tutup">✕</button>' +
      '<button type="button" class="pv__btn pv__prev" aria-label="Produk sebelumnya">←</button>' +
      '<button type="button" class="pv__btn pv__next" aria-label="Produk berikutnya">→</button></div>';
  document.body.appendChild(pv);
  pv.querySelectorAll('[data-icon]').forEach(function (n) { n.innerHTML = HK.icons[n.getAttribute('data-icon')] || ''; });
  var pvIdx = 0, pvCol = 0, pvFrom = null, pvImg = pv.querySelector('.pv__img');
  function pvFill(i, ci) {
    pvIdx = (i + WARDROBE.length) % WARDROBE.length; pvCol = ci || 0;
    var w = WARDROBE[pvIdx], p = HK.product(w.slug), c = w.colors[pvCol];
    pvImg.src = wcut(w, c[0]); pvImg.alt = p.name + ' warna ' + c[1];
    pv.querySelector('.pv__cat').textContent = p.category;
    pv.querySelector('.pv__name').textContent = p.name;
    pv.querySelector('.pv__mat').textContent = p.material + ' · ' + p.note;
    pv.querySelector('.pv__cname').innerHTML = (w.colors.length > 1 ? w.colors.length + ' warna · ' : '') + '<b>' + c[1] + '</b>';
    pv.querySelector('.pv__dots').innerHTML = w.colors.length > 1 ? w.colors.map(function (x, k) {
      return '<button type="button" class="cy__dot" role="radio" aria-checked="' + (k === pvCol) + '" data-pvc="' + k + '" title="' + x[1] + '" aria-label="' + x[1] + '" style="--sw:' + x[2] + '"></button>';
    }).join('') : '';
    pv.querySelector('.pv__buy').href = p.shopee;
  }
  function pvOpen(i, ci, from) {
    pvFrom = from; pvFill(i, ci);
    pv.hidden = false;
    var r0 = from.querySelector('img').getBoundingClientRect();
    requestAnimationFrame(function () {
      var r1 = pvImg.getBoundingClientRect();
      if (!reduced && r1.width) {
        pvImg.animate([
          { transform: 'translate(' + (r0.left - r1.left).toFixed(1) + 'px,' + (r0.top - r1.top).toFixed(1) + 'px) scale(' + (r0.width / r1.width).toFixed(3) + ')' },
          { transform: 'none' }
        ], { duration: 650, easing: 'cubic-bezier(.22,1,.36,1)' });
      }
      pv.classList.add('is-open');
    });
    from.classList.add('is-out');
    document.documentElement.classList.add('lb-open');
    if (HK.lenis) HK.lenis.stop();
    pv.querySelector('.pv__close').focus({ preventScroll: true });
  }
  function pvClose() {
    pv.classList.remove('is-open');
    document.documentElement.classList.remove('lb-open');
    if (HK.lenis) HK.lenis.start();
    setTimeout(function () { pv.hidden = true; }, 380);
    if (pvFrom) { pvFrom.classList.remove('is-out'); pvFrom.focus({ preventScroll: true }); }
  }
  function pvStep(d) {
    if (pvFrom) pvFrom.classList.remove('is-out');
    pvFill(pvIdx + d, 0);
    pvFrom = boxes[pvIdx].querySelector('.cg'); pvFrom.classList.add('is-out');
    pvImg.animate([{ opacity: 0, transform: 'translateX(' + (d * 40) + 'px)' }, { opacity: 1, transform: 'none' }], { duration: 420, easing: 'cubic-bezier(.22,1,.36,1)' });
  }
  cubbies.addEventListener('click', function (e) { var b = e.target.closest('.cg'); if (b) pvOpen(+b.dataset.cub, +b.dataset.c, b); });
  pv.addEventListener('click', function (e) {
    if (e.target.closest('[data-pv-close]')) { pvClose(); return; }
    var d = e.target.closest('[data-pvc]'); if (d) { pvFill(pvIdx, +d.dataset.pvc); return; }
    if (e.target.closest('.pv__try')) pvClose();
  });
  pv.querySelector('.pv__prev').addEventListener('click', function () { pvStep(-1); });
  pv.querySelector('.pv__next').addEventListener('click', function () { pvStep(1); });
  addEventListener('keydown', function (e) {
    if (pv.hidden) return;
    if (e.key === 'Escape') pvClose();
    if (e.key === 'ArrowLeft') pvStep(-1);
    if (e.key === 'ArrowRight') pvStep(1);
  });
  var pvX = null;
  pv.addEventListener('pointerdown', function (e) { pvX = e.clientX; });
  pv.addEventListener('pointerup', function (e) { if (pvX == null) return; var d = e.clientX - pvX; pvX = null; if (Math.abs(d) > 60) pvStep(d < 0 ? 1 : -1); });

  // ——— the wakaf tag answers the cursor: it swings on its cord when the cursor passes,
  //     tilts toward it and catches the light where the cursor is ———
  (function () {
    var sec = document.querySelector('#dampak'), body = htag.querySelector('.htag__body'), sheen = htag.querySelector('#htagsheen');
    if (reduced || !sec) return;
    var a = 0, v = 0, rx = 0, ry = 0, trx = 0, try_ = 0, run = false, last = 0, lx = null;
    function loop(now) {
      var dt = Math.min(.033, (now - last) / 1000); last = now;
      v += (-30 * a - 2.6 * v) * dt; a += v * dt;
      rx += (trx - rx) * Math.min(1, dt * 8); ry += (try_ - ry) * Math.min(1, dt * 8);
      htag.style.setProperty('--sw', a.toFixed(3) + 'deg');
      body.style.setProperty('--rx', rx.toFixed(2) + 'deg');
      body.style.setProperty('--ry', ry.toFixed(2) + 'deg');
      if (Math.abs(a) > .01 || Math.abs(v) > .01 || Math.abs(trx - rx) > .05 || Math.abs(try_ - ry) > .05) requestAnimationFrame(loop); else run = false;
    }
    function go() { if (!run) { run = true; last = performance.now(); requestAnimationFrame(loop); } }
    sec.addEventListener('pointermove', function (e) {
      if (e.pointerType !== 'mouse') return;
      var r = body.getBoundingClientRect(), cx = r.left + r.width / 2, cy = r.top + r.height / 2;
      var d = Math.hypot(e.clientX - cx, e.clientY - cy), near = clamp(1 - d / 520, 0, 1);
      var vx = lx == null ? 0 : e.clientX - lx; lx = e.clientX;
      v += clamp(vx * .05 * near, -2.5, 2.5);
      var over = e.clientX > r.left && e.clientX < r.right && e.clientY > r.top && e.clientY < r.bottom;
      var mx = (e.clientX - r.left) / r.width, my = (e.clientY - r.top) / r.height;
      trx = over ? (my - .5) * -12 : 0; try_ = over ? (mx - .5) * 16 : 0;
      htag.classList.toggle('is-lit', over);
      if (over && sheen) { sheen.setAttribute('cx', clamp(mx, 0, 1).toFixed(3)); sheen.setAttribute('cy', clamp(my, 0, 1).toFixed(3)); }
      go();
    });
    sec.addEventListener('pointerleave', function () { trx = try_ = 0; lx = null; htag.classList.remove('is-lit'); go(); });
  })();

  // ——— footer flowers: three options (?bunga=garis | rangkai | kelopak), default "garis" ———
  (function () {
    var box = document.querySelector('[data-bloom]');
    if (!box) return;
    var v = new URLSearchParams(location.search).get('bunga') || 'garis';
    box.dataset.v = v;
    if (v === 'garis') {
      // monoline botanicals drawn in the same terracotta line as the butterfly logo
      var side = '<svg class="fb-line" viewBox="0 0 260 230" fill="none">' +
        '<path pathLength="1" d="M250 230 C 228 170, 196 120, 140 82"/>' +
        '<path pathLength="1" d="M240 230 C 222 196, 170 176, 86 170"/>' +
        '<path pathLength="1" d="M254 230 C 258 186, 262 130, 240 74"/>' +
        '<path pathLength="1" class="fb-leaf" d="M196 132 c 2 -22 18 -34 36 -36 c -2 20 -16 34 -36 36 z"/>' +
        '<path pathLength="1" class="fb-leaf" d="M172 178 c -8 -18 -2 -36 12 -46 c 8 16 4 34 -12 46 z"/>' +
        '<path pathLength="1" class="fb-leaf" d="M122 172 c 6 -16 22 -22 36 -18 c -6 14 -20 20 -36 18 z"/>' +
        '<path pathLength="1" class="fb-flower" d="M140 82 c -14 -2 -22 -16 -18 -32 c 8 6 13 8 18 8 c 5 0 10 -2 18 -8 c 4 16 -4 30 -18 32 z"/>' +
        '<g class="fb-flower fb-daisy" transform="translate(86 170)"><circle r="4.5" pathLength="1"/>' +
          [0, 60, 120, 180, 240, 300].map(function (r) { return '<ellipse pathLength="1" cx="0" cy="-11" rx="4.6" ry="7.5" transform="rotate(' + r + ')"/>'; }).join('') + '</g>' +
        '<path pathLength="1" class="fb-flower" d="M240 74 c -9 -4 -12 -14 -6 -24 c 4 4 6 5 6 5 c 0 0 2 -1 6 -5 c 6 10 3 20 -6 24 z"/>' +
        '<g class="fb-dots"><circle cx="128" cy="36" r="2"/><circle cx="156" cy="30" r="1.6"/><circle cx="70" cy="150" r="1.6"/><circle cx="228" cy="40" r="1.6"/></g>' +
        '</svg>';
      box.innerHTML = '<div class="fb-side fb-side--l">' + side + '</div><div class="fb-side fb-side--r">' + side + '</div>';
    } else if (v === 'rangkai') {
      // a wreath under the butterfly: two leafy branches meeting at a small cluster of blossoms
      var cx = 200, cy = 150, R = 150, out = '';
      function leaf(ang, s, flip) {
        var x = cx + Math.cos(ang) * R, y = cy + Math.sin(ang) * R, deg = ang * 180 / Math.PI + (flip ? -55 : 55) + 90;
        return '<ellipse class="fr-leaf" cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" rx="' + (3.6 * s).toFixed(1) + '" ry="' + (11 * s).toFixed(1) + '" transform="rotate(' + deg.toFixed(1) + ' ' + x.toFixed(1) + ' ' + y.toFixed(1) + ')" style="--d:' + ((Math.abs(ang - Math.PI / 2) - .6) * .5).toFixed(2) + 's"/>';
      }
      for (var t = 0; t <= 1.0001; t += .125) {
        var aL = Math.PI / 2 + .62 + t * 1.6, aR = Math.PI / 2 - .62 - t * 1.6, s = 1.15 - t * .5;
        out += leaf(aL, s, false) + leaf(aL + .05, s * .85, true) + leaf(aR, s, true) + leaf(aR - .05, s * .85, false);
      }
      function blossom(x, y, r, col) {
        var p = ''; for (var k = 0; k < 5; k++) p += '<ellipse cx="0" cy="' + (-r) + '" rx="' + (r * .62).toFixed(1) + '" ry="' + r + '" transform="rotate(' + k * 72 + ')" fill="' + col + '"/>';
        return '<g class="fr-bl" transform="translate(' + x + ' ' + y + ')">' + p + '<circle r="' + (r * .42).toFixed(1) + '" fill="#E4B565"/></g>';
      }
      function P(a) { return (cx + Math.cos(a) * R).toFixed(1) + ' ' + (cy + Math.sin(a) * R).toFixed(1); }
      var arcL = 'M' + P(Math.PI / 2 + .62) + ' A ' + R + ' ' + R + ' 0 0 1 ' + P(Math.PI / 2 + 2.22);
      var arcR = 'M' + P(Math.PI / 2 - .62) + ' A ' + R + ' ' + R + ' 0 0 0 ' + P(Math.PI / 2 - 2.22);
      box.innerHTML = '<svg class="fb-wreath" viewBox="0 0 400 330"><path class="fr-arc" pathLength="1" d="' + arcL + '"/><path class="fr-arc" pathLength="1" d="' + arcR + '"/>' + out +
        (function () { var l = P(Math.PI / 2 + .62).split(' '), r = P(Math.PI / 2 - .62).split(' ');
          return blossom(+l[0] - 4, +l[1] + 2, 12, '#C9714A') + blossom(+l[0] + 16, +l[1] - 14, 8, '#E8C9C0') + blossom(+r[0] + 4, +r[1] + 2, 12, '#E3B49A') + blossom(+r[0] - 16, +r[1] - 14, 8, '#C9714A'); })() + '</svg>';
    } else {
      // petals drifting slowly around the butterfly
      var cols = ['#E8C9C0', '#E3B49A', '#C9714A', '#F0DCCB', '#DDB2A6'], h = '';
      for (var i = 0; i < 18; i++) {
        var x = (i * 37 % 100), y = (i * 53 % 90);
        h += '<i class="fp" style="left:' + (x * 2.4 - 70) + '%;top:' + (y * 1.2 - 20) + '%;--c:' + cols[i % 5] + ';--s:' + (.6 + (i * 7 % 5) / 6).toFixed(2) + ';--t:' + (7 + i % 5) + 's;--dl:' + (-i * 1.3).toFixed(1) + 's;--r:' + (i * 47 % 360) + 'deg"></i>';
      }
      box.innerHTML = h;
    }
    onView(box, function () { box.classList.add('is-open'); }, .2);
  })();

  // ——— scroll + resize ———
  HK.onScroll(function () { paintSocial(); });

  HKButterfly.init({ size: 46, ink: '#9A4826', inkDark: '#F5E8CE', thread: false, wander: .3, focus: .42, intro: false });
  meta.ready();
});
