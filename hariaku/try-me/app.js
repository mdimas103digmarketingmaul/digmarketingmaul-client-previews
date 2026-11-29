/* HARIAKU — Try Me POC: deterministic 2D photo layering.
   State is { hijab, top, bottom }. Each category owns its own <img> layers inside one fixed canvas;
   changing a category swaps only that category's layers (plus explicit overrides), after decode.
   No generation, no network calls besides the static assets listed in data/catalog.json. */
(function () {
  'use strict';

  var CATALOG_URL = 'data/catalog.json';
  var CATS = ['hijab', 'top', 'bottom'];
  var QUERY = { hijab: 'k', top: 'a', bottom: 'b' }; // ?k=hijab-03&a=top-01&b=bottom-02
  var CQUERY = { hijab: 'kw', top: 'aw', bottom: 'bw' }; // colour of the chosen item: ?kw=navy

  var $ = function (sel, root) { return (root || document).querySelector(sel); };
  var el = {
    stage: $('[data-stage]'), view: $('[data-view]'), layers: $('[data-layers]'), empty: $('[data-empty]'), missing: $('[data-missing]'),
    flag: $('[data-flag]'), tabs: $('[data-tabs]'), tray: $('[data-tray]'), colors: $('[data-colors]'), look: $('[data-look]'),
    reset: $('[data-reset]'), live: $('[data-live]'), statusCount: $('[data-status-count]'), statusList: $('[data-status-list]')
  };

  var catalog, items = {}, byCat = {}, defaults = {};
  var state = {}, activeCat = 'hijab';
  var colorOf = {};          // item id -> chosen colour id (remembered per style)
  var mounted = {};          // group -> [HTMLImageElement] currently in the stage
  var tokens = {};           // group -> latest request id (drops stale swaps)
  var cache = {};            // src -> Promise<HTMLImageElement|null>
  var failed = {};           // src -> true

  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function readyLayers(list) { return (list || []).filter(function (l) { return !!l.src; }); }
  function isReady(item) { return item.status === 'ready' && readyLayers(item.layers).length > 0; }
  function catLabel(id) { return catalog.categories.filter(function (c) { return c.id === id; })[0].label; }
  // ——— colour variants: an item may list colours; each colour is one full-canvas layer ———
  function colorList(it) { return it.colors || []; }
  function currentColor(it) {
    var list = colorList(it); if (!list.length) return null;
    var id = colorOf[it.id] || it.defaultColor;
    return list.filter(function (c) { return c.id === id; })[0] || list[0];
  }
  function colorName(it) { var c = currentColor(it); return c ? c.name : it.color; }
  function layersOf(it) {
    var c = currentColor(it);
    if (!c || !c.src) return it.layers;
    return [{ src: c.src, z: (it.layers[0] || {}).z || 50, part: (it.layers[0] || {}).part }];
  }
  function thumbOf(it) { var c = currentColor(it); return (c && c.thumbnail) || it.thumbnail; }
  function itemLabel(it) { return (it.short || it.name) + ' · ' + colorName(it); }

  // ——— asset loading: decode before swap, cache, visible errors ———
  // cache-busting: assets keep their file names, so tie every URL to the catalog version
  function v(url) { return url + (url.indexOf('?') < 0 ? '?' : '&') + 'v=' + encodeURIComponent(catalog.version); }
  function load(src) {
    if (!cache[src]) {
      cache[src] = new Promise(function (resolve) {
        var img = new Image();
        img.alt = ''; img.decoding = 'async'; img.draggable = false;
        img.onload = function () {
          (img.decode ? img.decode() : Promise.resolve()).catch(function () {}).then(function () { resolve(img); });
        };
        img.onerror = function () { failed[src] = true; resolve(null); };
        img.src = v(src);
      });
    }
    return cache[src];
  }

  // Replace one group's layers atomically. Old layers stay until every new layer is decoded.
  function mount(group, layerDefs) {
    var token = tokens[group] = (tokens[group] || 0) + 1;
    var defs = readyLayers(layerDefs);
    return Promise.all(defs.map(function (l) { return load(l.src); })).then(function (imgs) {
      if (token !== tokens[group]) return; // a newer selection won
      (mounted[group] || []).forEach(function (img) { img.remove(); });
      mounted[group] = [];
      imgs.forEach(function (img, i) {
        if (!img) return;
        img.style.zIndex = defs[i].z;
        img.setAttribute('data-group', group);
        el.layers.appendChild(img);
        mounted[group].push(img);
      });
      renderFlags();
    });
  }

  function activeOverrides() {
    return (catalog.overrides || []).filter(function (o) {
      return Object.keys(o.when || {}).every(function (k) { return state[k] === o.when[k]; });
    });
  }

  // ——— state ———
  function select(cat, id, opts) {
    opts = opts || {};
    if (!items[id] || items[id].category !== cat) return;
    var changed = state[cat] !== id;
    // keep a colour the shopper picked when they switch style ("same colour, other style")
    var prev = items[state[cat]];
    if (changed && prev && colorOf[prev.id] && !colorOf[id] &&
        colorList(items[id]).some(function (c) { return c.id === colorOf[prev.id]; })) colorOf[id] = colorOf[prev.id];
    state[cat] = id;
    mount(cat, layersOf(items[id]));
    warmColors(items[id]);
    mount('override', [].concat.apply([], activeOverrides().map(function (o) { return o.layers || []; })));
    renderTabs(); renderTray(); renderColors(); renderLook(); renderFlags(); syncUrl();
    if (changed && !opts.silent) el.live.textContent = catLabel(cat) + ' diganti: ' + items[id].name + ', ' + colorName(items[id]) + '.';
  }

  function selectColor(cat, colorId) {
    previewing = null;
    var it = items[state[cat]];
    if (!colorList(it).some(function (c) { return c.id === colorId; })) return;
    var changed = currentColor(it).id !== colorId;
    colorOf[it.id] = colorId;
    mount(cat, layersOf(it));
    renderTabs(); renderTray(); renderColors(); renderLook(); renderFlags(); syncUrl();
    if (changed) el.live.textContent = 'Warna ' + catLabel(cat).toLowerCase() + ': ' + colorName(it) + '.';
  }

  // preload every colour of the chosen style once the browser is idle, so swatch taps are instant
  function warmColors(it) {
    var idle = window.requestIdleCallback || function (fn) { return setTimeout(fn, 300); };
    idle(function () { colorList(it).forEach(function (c) { if (c.src) load(c.src); }); });
  }

  function syncUrl() {
    var q = new URLSearchParams(location.search);
    CATS.forEach(function (c) {
      if (state[c] === defaults[c]) q.delete(QUERY[c]); else q.set(QUERY[c], state[c]);
      var it = items[state[c]], col = currentColor(it);
      if (!col || col.id === it.defaultColor) q.delete(CQUERY[c]); else q.set(CQUERY[c], col.id);
    });
    var s = q.toString();
    history.replaceState(null, '', location.pathname + (s ? '?' + s : '') + location.hash);
  }

  // ——— rendering ———
  function renderTabs() {
    el.tabs.innerHTML = catalog.categories.map(function (c) {
      var on = c.id === activeCat;
      return '<button type="button" class="fit__tab" role="tab" id="tab-' + c.id + '" aria-controls="tray" aria-selected="' + on + '" tabindex="' + (on ? 0 : -1) + '" data-cat="' + c.id + '">' +
        '<b>' + esc(c.label) + '</b><span>' + esc(itemLabel(items[state[c.id]])) + '</span></button>';
    }).join('');
  }

  function thumb(it) {
    var t = thumbOf(it);
    if (t) return '<img src="' + esc(v(t)) + '" alt="" loading="lazy" decoding="async">';
    return '<span class="fit__swatch" style="--sw:' + esc(it.swatch) + '"><span>Warna</span></span>';
  }

  function renderTray() {
    el.tray.id = 'tray';
    el.tray.setAttribute('aria-labelledby', 'tab-' + activeCat);
    var list = byCat[activeCat];
    el.tray.innerHTML = '<div class="fit__tray-group" role="radiogroup" aria-label="Pilih ' + esc(catLabel(activeCat).toLowerCase()) + '" style="display:contents">' +
      list.map(function (it) {
        var on = state[activeCat] === it.id;
        return '<button type="button" class="fit__item" role="radio" aria-checked="' + on + '" tabindex="' + (on ? 0 : -1) + '" data-id="' + it.id + '">' +
          '<span class="fit__thumb">' + thumb(it) + '</span>' +
          '<span class="fit__meta"><b>' + esc(it.short || it.name) + '</b><span>' + esc(colorName(it)) +
            (colorList(it).length > 1 ? ' <i class="fit__count">· ' + colorList(it).length + ' warna</i>' : '') + '</span></span>' +
          '<span class="fit__tags">' +
            (it.experimental ? '<span class="fit__tag fit__tag--exp">Eksperimen</span>' : '<span class="fit__tag fit__tag--real">Produk HARIAKU</span>') +
            (isReady(it) ? '' : '<span class="fit__tag fit__tag--pending">Aset menunggu</span>') +
          '</span></button>';
      }).join('') + '</div>';
  }

  // colour rail for the chosen item of the active tab (Kerudung and Atasan both have colours)
  function lightSwatch(hex) {
    var n = parseInt(String(hex).replace('#', ''), 16);
    var r = (n >> 16) & 255, g = (n >> 8) & 255, b = n & 255;
    return (0.299 * r + 0.587 * g + 0.114 * b) > 150;
  }
  // colour swatches for the chosen item, shown under the tab bar of the active category
  function renderColors() {
    var it = items[state[activeCat]], list = colorList(it);
    var show = list.length > 1;
    el.colors.hidden = !show;
    if (!show) { el.colors.innerHTML = ''; return; }
    var cur = currentColor(it);
    el.colors.innerHTML =
      '<p class="fit__palette-now">Warna <b data-color-now>' + esc(cur.name) + '</b></p>' +
      '<div class="fit__palette-row" role="radiogroup" aria-label="Warna ' + esc(it.short || it.name) + '">' +
      list.map(function (c) {
        var on = c.id === cur.id;
        return '<button type="button" class="fit__dot' + (lightSwatch(c.swatch) ? ' is-light' : '') + '" role="radio" aria-checked="' + on + '"' +
          ' tabindex="' + (on ? 0 : -1) + '" data-color="' + esc(c.id) + '" title="' + esc(c.name) + '" aria-label="' + esc(c.name) + '"' +
          ' style="--sw:' + esc(c.swatch) + '"></button>';
      }).join('') + '</div>';
  }

  // desktop: hovering a colour previews it on the photo; leaving the swatches restores the choice
  var previewing = null, previewCat = null;
  function previewColor(colorId) {
    var it = items[state[activeCat]];
    var c = colorList(it).filter(function (x) { return x.id === colorId; })[0];
    if (!c || previewing === colorId) return;
    previewing = colorId; previewCat = activeCat;
    mount(activeCat, [{ src: c.src, z: (it.layers[0] || {}).z || 50 }]);
    var now = el.colors.querySelector('[data-color-now]');
    if (now) now.textContent = c.name;
  }
  function endPreview() {
    if (previewing === null) return;
    previewing = null;
    mount(previewCat, layersOf(items[state[previewCat]]));
    renderColors();
  }

  function renderLook() {
    el.look.innerHTML = CATS.map(function (c) {
      var it = items[state[c]];
      var end = it.productUrl
        ? '<a href="' + esc(it.productUrl) + '" target="_blank" rel="noopener">Lihat produk di Shopee</a>'
        : '<em>' + (it.experimental ? 'Eksperimen, belum dijual' : 'Tautan belum ada') + '</em>';
      return '<li><small>' + esc(catLabel(c)) + '</small><span>' + esc(it.name) + ' · ' + esc(colorName(it)) + '</span>' + end + '</li>';
    }).join('');
  }

  function stageReady() { return catalog.stage.every(function (s) { return s.status === 'ready' && s.src && !failed[s.src]; }); }

  function renderFlags() {
    var missing = [];
    catalog.stage.forEach(function (s) { if (!(s.status === 'ready' && s.src)) missing.push(s.label); });
    CATS.forEach(function (c) { var it = items[state[c]]; if (!isReady(it)) missing.push(catLabel(c) + ': ' + itemLabel(it)); });
    var errors = Object.keys(failed);

    var noBase = !stageReady();
    el.empty.hidden = !noBase;
    el.missing.innerHTML = missing.map(function (m) { return '<li>' + esc(m) + '</li>'; }).join('');

    var flag = '';
    if (errors.length) flag = 'Gagal memuat ' + errors.length + ' layer: ' + errors.map(function (s) { return s.split('/').pop(); }).join(', ');
    else if (!noBase && missing.length) flag = 'Aset menunggu: ' + missing.join(' · ');
    el.flag.hidden = !flag;
    el.flag.textContent = flag;
    el.flag.classList.toggle('is-error', errors.length > 0);

    el.view.setAttribute('aria-label', noBase
      ? 'Foto model belum tersedia. Pilihan: ' + CATS.map(function (c) { return itemLabel(items[state[c]]); }).join(', ')
      : 'Model memakai ' + CATS.map(function (c) { return items[state[c]].name + ' ' + colorName(items[state[c]]); }).join(', '));
    renderStatus();
  }

  function renderStatus() {
    var rows = [], total = 0, ok = 0;
    catalog.stage.forEach(function (s) { total++; var r = s.status === 'ready' && s.src; if (r) ok++; rows.push([s.label, r]); });
    catalog.items.forEach(function (it) { total++; var r = isReady(it); if (r) ok++; rows.push([it.id + ' · ' + itemLabel(it), r]); });
    el.statusCount.textContent = 'Status aset: ' + ok + ' / ' + total + ' siap';
    el.statusList.innerHTML = rows.map(function (r) { return '<li class="' + (r[1] ? 'ok' : '') + '">' + (r[1] ? '✓ ' : '… ') + esc(r[0]) + '</li>'; }).join('');
  }

  // ——— keyboard: roving tabindex for tabs and the radio tray ———
  function roving(container, selector, e, onPick) {
    var nodes = Array.prototype.slice.call(container.querySelectorAll(selector));
    var i = nodes.indexOf(document.activeElement);
    if (i < 0) return;
    var n = { ArrowRight: i + 1, ArrowDown: i + 1, ArrowLeft: i - 1, ArrowUp: i - 1, Home: 0, End: nodes.length - 1 }[e.key];
    if (n === undefined) return;
    e.preventDefault();
    n = (n + nodes.length) % nodes.length;
    onPick(nodes[n]);
  }

  function bind() {
    el.tabs.addEventListener('click', function (e) {
      var b = e.target.closest('[data-cat]'); if (!b) return;
      activeCat = b.getAttribute('data-cat'); renderTabs(); renderTray(); renderColors();
    });
    el.tabs.addEventListener('keydown', function (e) {
      roving(el.tabs, '[data-cat]', e, function (b) {
        activeCat = b.getAttribute('data-cat'); renderTabs(); renderTray(); renderColors();
        el.tabs.querySelector('[data-cat="' + activeCat + '"]').focus();
      });
    });
    el.tray.addEventListener('click', function (e) {
      var b = e.target.closest('[data-id]'); if (!b) return;
      select(activeCat, b.getAttribute('data-id'));
      el.tray.querySelector('[data-id="' + state[activeCat] + '"]').focus();
    });
    el.tray.addEventListener('keydown', function (e) {
      roving(el.tray, '[data-id]', e, function (b) {
        select(activeCat, b.getAttribute('data-id'));
        el.tray.querySelector('[data-id="' + state[activeCat] + '"]').focus();
      });
    });
    el.colors.addEventListener('click', function (e) {
      var b = e.target.closest('[data-color]'); if (!b) return;
      selectColor(activeCat, b.getAttribute('data-color'));
      var on = el.colors.querySelector('[aria-checked="true"]');
      if (e.detail === 0) on.focus(); else on.focus({ preventScroll: true });
    });
    el.colors.addEventListener('keydown', function (e) {
      roving(el.colors, '[data-color]', e, function (b) {
        selectColor(activeCat, b.getAttribute('data-color'));
        el.colors.querySelector('[aria-checked="true"]').focus();
      });
    });
    el.colors.addEventListener('pointerover', function (e) {
      if (e.pointerType !== 'mouse') return;
      var b = e.target.closest('[data-color]'); if (b) previewColor(b.getAttribute('data-color'));
    });
    el.colors.addEventListener('pointerleave', function (e) { if (e.pointerType === 'mouse') endPreview(); });
    el.reset.addEventListener('click', function () {
      colorOf = {};
      CATS.forEach(function (c) { select(c, defaults[c], { silent: true }); });
      el.live.textContent = 'Tampilan dikembalikan ke awal.';
    });
  }

  // ——— close-up zoom: one transform on the layer stack, so every layer stays pixel-aligned ———
  var zoom = (function () {
    var MIN = 1, MAX = 4, STEP = 1.5, TAP = 2.5;
    var s = 1, tx = 0, ty = 0, on = false;
    var box = $('[data-zoom]'), out = $('[data-zoom-level]'), hint = $('[data-zoom-hint]');
    var bIn = $('[data-zoom-in]'), bOut = $('[data-zoom-out]'), bFit = $('[data-zoom-fit]'), bFull = $('[data-zoom-full]');
    var reduce = window.matchMedia('(prefers-reduced-motion: reduce)');
    var pts = new Map(), pinch = null, drag = null, moved = false, downAt = 0;

    function size() { var r = el.stage.getBoundingClientRect(); return { w: r.width, h: r.height, x: r.left, y: r.top }; }
    function clamp() {
      var z = size();
      tx = Math.min(0, Math.max(z.w - z.w * s, tx));
      ty = Math.min(0, Math.max(z.h - z.h * s, ty));
    }
    function apply(animate) {
      clamp();
      el.layers.classList.toggle('is-animating', !!animate && !reduce.matches);
      el.layers.style.transform = s === 1 ? '' : 'translate(' + tx + 'px,' + ty + 'px) scale(' + s + ')';
      el.stage.classList.toggle('is-zoomed', s > 1.001);
      out.textContent = Math.round(s * 100) + '%';
      bOut.disabled = s <= MIN + 0.001; bIn.disabled = s >= MAX - 0.001; bFit.disabled = s <= MIN + 0.001;
    }
    // zoom to `next` keeping the stage point (cx, cy) under the same spot
    function zoomAt(next, cx, cy, animate) {
      next = Math.max(MIN, Math.min(MAX, next));
      tx = cx - (cx - tx) * (next / s);
      ty = cy - (cy - ty) * (next / s);
      s = next;
      if (s === 1) { tx = 0; ty = 0; }
      apply(animate);
    }
    function centre() { var z = size(); return [z.w / 2, z.h / 2]; }
    function local(e) { var z = size(); return [e.clientX - z.x, e.clientY - z.y]; }

    function down(e) {
      if (!on || e.target.closest('[data-zoom]')) return;
      el.stage.setPointerCapture(e.pointerId);
      pts.set(e.pointerId, local(e));
      if (pts.size === 1) { moved = false; downAt = Date.now(); drag = { p: local(e), tx: tx, ty: ty }; }
      if (pts.size === 2) {
        var a = Array.from(pts.values());
        pinch = { d: Math.hypot(a[0][0] - a[1][0], a[0][1] - a[1][1]), s: s };
        drag = null; moved = true;
      }
    }
    function move(e) {
      if (!pts.has(e.pointerId)) return;
      pts.set(e.pointerId, local(e));
      if (pinch && pts.size === 2) {
        var a = Array.from(pts.values());
        var d = Math.hypot(a[0][0] - a[1][0], a[0][1] - a[1][1]);
        zoomAt(pinch.s * d / pinch.d, (a[0][0] + a[1][0]) / 2, (a[0][1] + a[1][1]) / 2, false);
      } else if (drag) {
        var p = local(e), dx = p[0] - drag.p[0], dy = p[1] - drag.p[1];
        if (Math.abs(dx) + Math.abs(dy) > 4) moved = true;
        if (s > 1 && moved) { el.stage.classList.add('is-dragging'); tx = drag.tx + dx; ty = drag.ty + dy; apply(false); }
      }
    }
    function up(e) {
      if (!pts.has(e.pointerId)) return;
      var p = pts.get(e.pointerId);
      pts.delete(e.pointerId);
      el.stage.classList.remove('is-dragging');
      if (pts.size < 2) pinch = null;
      if (e.type === 'pointerup' && pts.size === 0 && !moved && Date.now() - downAt < 400) {
        // tap / click: zoom in at that point, or back to fit
        if (s > 1.001) zoomAt(1, p[0], p[1], true); else zoomAt(TAP, p[0], p[1], true);
      }
      if (pts.size === 0) drag = null;
    }
    function wheel(e) {
      // trackpad pinch arrives as ctrl+wheel; plain wheel keeps scrolling the page
      if (!on || !(e.ctrlKey || e.metaKey)) return;
      e.preventDefault();
      var p = local(e);
      zoomAt(s * Math.exp(-e.deltaY * 0.01), p[0], p[1], false);
    }
    function key(e) {
      if (!on || e.target !== el.stage) return;
      var c = centre(), k = e.key, pan = 60;
      if (k === '+' || k === '=') zoomAt(s * STEP, c[0], c[1], true);
      else if (k === '-' || k === '_') zoomAt(s / STEP, c[0], c[1], true);
      else if (k === '0' || k === 'Escape') { if (s === 1) return; zoomAt(1, c[0], c[1], true); }
      else if (s > 1 && k === 'ArrowLeft') { tx += pan; apply(true); }
      else if (s > 1 && k === 'ArrowRight') { tx -= pan; apply(true); }
      else if (s > 1 && k === 'ArrowUp') { ty += pan; apply(true); }
      else if (s > 1 && k === 'ArrowDown') { ty -= pan; apply(true); }
      else return;
      e.preventDefault();
    }
    function full() {
      var room = el.stage.closest('.fit__room');
      if (document.fullscreenElement) document.exitFullscreen();
      else if (room.requestFullscreen) room.requestFullscreen().catch(function () {});
    }

    return {
      enable: function () {
        if (on) return;
        on = true;
        box.hidden = false; hint.hidden = false;
        if (!document.fullscreenEnabled) bFull.hidden = true;
        el.stage.addEventListener('pointerdown', down);
        el.stage.addEventListener('pointermove', move);
        el.stage.addEventListener('pointerup', up);
        el.stage.addEventListener('pointercancel', up);
        el.stage.addEventListener('wheel', wheel, { passive: false });
        el.stage.addEventListener('keydown', key);
        bIn.addEventListener('click', function () { var c = centre(); zoomAt(s * STEP, c[0], c[1], true); });
        bOut.addEventListener('click', function () { var c = centre(); zoomAt(s / STEP, c[0], c[1], true); });
        bFit.addEventListener('click', function () { var c = centre(); zoomAt(1, c[0], c[1], true); });
        bFull.addEventListener('click', full);
        document.addEventListener('fullscreenchange', function () {
          bFull.setAttribute('aria-label', document.fullscreenElement ? 'Keluar dari layar penuh' : 'Layar penuh');
          requestAnimationFrame(function () { apply(false); });
        });
        window.addEventListener('resize', function () { apply(false); });
        // the hint goes away after the first close-up
        el.stage.addEventListener('transitionend', function () { if (s > 1) hint.hidden = true; });
        apply(false);
      }
    };
  })();

  // ——— boot ———
  function init(data) {
    catalog = data;
    el.stage.style.aspectRatio = catalog.canvas.width + ' / ' + catalog.canvas.height;
    catalog.items.forEach(function (it) { items[it.id] = it; (byCat[it.category] = byCat[it.category] || []).push(it); });
    var q = new URLSearchParams(location.search);
    CATS.forEach(function (c) {
      defaults[c] = byCat[c][0].id;
      var fromUrl = q.get(QUERY[c]);
      state[c] = items[fromUrl] && items[fromUrl].category === c ? fromUrl : defaults[c];
      var col = q.get(CQUERY[c]);
      if (col && colorList(items[state[c]]).some(function (x) { return x.id === col; })) colorOf[state[c]] = col;
    });
    // first paint waits for every group, so the stripped base (head, hands, shoes) never shows alone
    el.layers.style.visibility = 'hidden';
    Promise.all([mount('stage', catalog.stage)]
      .concat(CATS.map(function (c) { return mount(c, layersOf(items[state[c]])); }))
      .concat([mount('override', [].concat.apply([], activeOverrides().map(function (o) { return o.layers || []; })))]))
      .then(function () { el.layers.style.visibility = ''; el.stage.classList.add('is-ready'); zoom.enable(); });
    renderTabs(); renderTray(); renderColors(); renderLook(); renderFlags();
    bind();
    // warm the cache for every other ready layer so later swaps are instant
    var idle = window.requestIdleCallback || function (fn) { return setTimeout(fn, 300); };
    idle(function () {
      catalog.items.forEach(function (it) { readyLayers(layersOf(it)).forEach(function (l) { load(l.src); }); });
      CATS.forEach(function (c) { warmColors(items[state[c]]); });
      (catalog.overrides || []).forEach(function (o) { readyLayers(o.layers).forEach(function (l) { load(l.src); }); });
    });
  }

  fetch(CATALOG_URL, { cache: 'no-cache' })
    .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
    .then(init)
    .catch(function (err) {
      el.empty.hidden = false;
      el.flag.hidden = false; el.flag.classList.add('is-error');
      el.flag.textContent = 'Katalog gagal dimuat (' + err.message + '). Buka lewat server lokal, bukan file://.';
    });
})();
