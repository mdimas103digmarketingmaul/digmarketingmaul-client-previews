/* HARIAKU — Coba Yuk, embedded in the main page.
   The layered mix & match from /hariaku/try-me/ (one fixed model, every garment a full-canvas photo layer)
   mounted as a component: the rail above picks the top, this panel picks colours, hijab and bottom.

   HKCoba.mount(root, { base: '../try-me/' }) → Promise<api>
     api.byCat.top / .hijab / .bottom   catalog items
     api.state                          { hijab, top, bottom } item ids
     api.select(cat, id)                swap one category (only that category's layers change)
     api.color(cat, colorId)            pick a colour of the chosen item
     api.colorOf(item)                  the item's current colour { id, name, swatch } (or a stand-in)
     api.stage                          the stage element (the rail flies garments into it)
   Events on root: 'hk:coba:change' (detail = { cat, item, color }) */
(function () {
  'use strict';
  var CATS = ['hijab', 'top', 'bottom'];

  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function slug(s) { return String(s || '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, ''); }
  function light(hex) {
    var n = parseInt(String(hex).replace('#', ''), 16);
    return (0.299 * ((n >> 16) & 255) + 0.587 * ((n >> 8) & 255) + 0.114 * (n & 255)) > 150;
  }

  function mount(root, opts) {
    opts = opts || {};
    var BASE = opts.base || '../try-me/';
    var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

    root.classList.add('cy');
    root.innerHTML =
      '<div class="cy__room">' +
        '<div class="cy__stage" data-stage>' +
          '<div class="cy__view" role="img" aria-label="Model"><div class="cy__layers" data-layers></div></div>' +
          '<p class="cy__flag" data-flag hidden></p>' +
        '</div>' +
      '</div>' +
      '<div class="cy__bar">' +
        '<div class="cy__now">' +
          '<img class="cy__nowimg" data-nowimg alt="">' +
          '<div class="cy__nowtext"><p class="cy__kicker">Atasan</p><h3 class="cy__name" data-name></h3></div>' +
          '<div class="cy__colors" data-colors="top"></div>' +
          '<a class="btn btn--shop cy__buy" data-buy target="_blank" rel="noopener"><span data-icon="bag"></span>Shopee</a>' +
        '</div>' +
        '<div class="cy__more">' +
          '<div class="cy__group"><p class="cy__kicker">Kerudung</p><div class="cy__chips" data-chips="hijab"></div><div class="cy__colors" data-colors="hijab"></div></div>' +
          '<div class="cy__group"><p class="cy__kicker">Bawahan</p><div class="cy__chips" data-chips="bottom"></div></div>' +
        '</div>' +
      '</div>' +
      '<p class="cy__note">Simulasi visual pada satu model. Kerudung dan bawahan untuk padu padan, belum dijual.</p>' +
      '<p class="sr" aria-live="polite" data-live></p>';
    if (window.HK && HK.icons) root.querySelectorAll('[data-icon]').forEach(function (n) { n.innerHTML = HK.icons[n.getAttribute('data-icon')] || ''; });

    var $ = function (s) { return root.querySelector(s); };
    var el = { stage: $('[data-stage]'), layers: $('[data-layers]'), flag: $('[data-flag]'), live: $('[data-live]'), name: $('[data-name]'), buy: $('[data-buy]'), nowimg: $('[data-nowimg]') };

    var catalog, items = {}, byCat = {}, state = {}, colorPick = {}, mounted = {}, tokens = {}, cache = {}, failed = {};

    function colorList(it) { return it.colors || []; }
    function currentColor(it) {
      var list = colorList(it);
      if (!list.length) return { id: slug(it.color), name: it.color, swatch: it.swatch };
      var id = colorPick[it.id] || it.defaultColor;
      return list.filter(function (c) { return c.id === id; })[0] || list[0];
    }
    function layersOf(it) {
      var c = currentColor(it);
      if (!c.src) return it.layers;
      return [{ src: c.src, z: (it.layers[0] || {}).z || 50 }];
    }
    function thumbOf(it) { var c = currentColor(it); return c.thumbnail || it.thumbnail; }
    function url(p) { return BASE + p + (p.indexOf('?') < 0 ? '?' : '&') + 'v=' + encodeURIComponent(catalog.version); }

    // decode before swap; a newer pick drops a stale one; failures are shown, never hidden
    function load(src) {
      if (!cache[src]) cache[src] = new Promise(function (res) {
        var img = new Image();
        img.alt = ''; img.decoding = 'async'; img.draggable = false;
        img.onload = function () { (img.decode ? img.decode() : Promise.resolve()).catch(function () {}).then(function () { res(img); }); };
        img.onerror = function () { failed[src] = true; res(null); };
        img.src = url(src);
      });
      return cache[src];
    }
    function swap(group, defs) {
      var token = tokens[group] = (tokens[group] || 0) + 1;
      defs = (defs || []).filter(function (l) { return l.src; });
      return Promise.all(defs.map(function (l) { return load(l.src); })).then(function (imgs) {
        if (token !== tokens[group]) return;
        (mounted[group] || []).forEach(function (i) { i.remove(); });
        mounted[group] = [];
        imgs.forEach(function (img, i) {
          if (!img) return;
          img.style.zIndex = defs[i].z;
          el.layers.appendChild(img);
          mounted[group].push(img);
        });
        var bad = Object.keys(failed);
        el.flag.hidden = !bad.length;
        el.flag.textContent = bad.length ? 'Gagal memuat ' + bad.length + ' foto' : '';
      });
    }
    function overrides() {
      return [].concat.apply([], (catalog.overrides || []).filter(function (o) {
        return Object.keys(o.when || {}).every(function (k) { return state[k] === o.when[k]; });
      }).map(function (o) { return o.layers || []; }));
    }
    function warm(it) {
      var idle = window.requestIdleCallback || function (f) { return setTimeout(f, 300); };
      idle(function () { colorList(it).forEach(function (c) { if (c.src) load(c.src); }); });
    }
    function emit(cat) {
      var it = items[state[cat]];
      root.dispatchEvent(new CustomEvent('hk:coba:change', { bubbles: true, detail: { cat: cat, item: it, color: currentColor(it) } }));
    }

    // ——— rendering ———
    function dots(cat) {
      var box = root.querySelector('[data-colors="' + cat + '"]'), it = items[state[cat]], list = colorList(it), cur = currentColor(it);
      box.innerHTML = '<p class="cy__cname">' + (list.length > 1 ? list.length + ' warna · ' : '') + '<b data-cname>' + esc(cur.name) + '</b></p>' +
        (list.length > 1 ? '<div class="cy__dots" role="radiogroup" aria-label="Warna">' + list.map(function (c) {
          var on = c.id === cur.id;
          return '<button type="button" class="cy__dot' + (light(c.swatch) ? ' is-light' : '') + '" role="radio" aria-checked="' + on + '" data-color="' + esc(c.id) + '" title="' + esc(c.name) + '" aria-label="' + esc(c.name) + '" style="--sw:' + esc(c.swatch) + '"></button>';
        }).join('') + '</div>' : '');
    }
    function chips(cat) {
      root.querySelector('[data-chips="' + cat + '"]').innerHTML = byCat[cat].map(function (it) {
        var on = state[cat] === it.id, t = thumbOf(it);
        return '<button type="button" class="cy__chip" role="radio" aria-checked="' + on + '" data-cat="' + cat + '" data-id="' + it.id + '" title="' + esc(it.name) + '">' +
          '<span class="cy__thumb">' + (t ? '<img src="' + esc(url(t)) + '" alt="" loading="lazy">' : '') + '</span><span class="cy__chip-name">' + esc(it.short || it.name) + '</span></button>';
      }).join('');
    }
    function renderTop() {
      var it = items[state.top];
      el.name.textContent = it.short || it.name;
      if (opts.cut) el.nowimg.src = opts.cut(it, currentColor(it));
      el.buy.href = it.productUrl || 'https://shopee.co.id/hariakustudio';
      dots('top');
    }
    function render() { renderTop(); chips('hijab'); dots('hijab'); chips('bottom'); }

    function select(cat, id, quiet) {
      if (!items[id] || items[id].category !== cat) return;
      var prev = items[state[cat]];
      // same colour, other style (hijab): keep the colour the shopper picked
      if (prev && prev.id !== id && colorPick[prev.id] && !colorPick[id] && colorList(items[id]).some(function (c) { return c.id === colorPick[prev.id]; })) colorPick[id] = colorPick[prev.id];
      state[cat] = id;
      swap(cat, layersOf(items[id]));
      swap('override', overrides());
      warm(items[id]);
      render();
      if (!quiet) { el.live.textContent = items[id].name + ', ' + currentColor(items[id]).name + '.'; emit(cat); }
    }
    function color(cat, cid) {
      var it = items[state[cat]];
      if (!colorList(it).some(function (c) { return c.id === cid; })) return;
      colorPick[it.id] = cid;
      swap(cat, layersOf(it));
      render();
      el.live.textContent = 'Warna ' + currentColor(it).name + '.';
      emit(cat);
    }

    // hover a colour (mouse) = preview on the model; leave = back to the pick
    var preview = null;
    root.addEventListener('pointerover', function (e) {
      if (e.pointerType !== 'mouse') return;
      var b = e.target.closest('[data-color]'); if (!b) return;
      var cat = b.closest('[data-colors]').getAttribute('data-colors'), it = items[state[cat]];
      var c = colorList(it).filter(function (x) { return x.id === b.getAttribute('data-color'); })[0];
      if (!c || (preview && preview.c === c.id)) return;
      preview = { cat: cat, c: c.id };
      swap(cat, [{ src: c.src, z: (it.layers[0] || {}).z || 50 }]);
      var n = b.closest('[data-colors]').querySelector('[data-cname]'); if (n) n.textContent = c.name;
    });
    root.addEventListener('pointerout', function (e) {
      if (!preview || e.pointerType !== 'mouse') return;
      var box = e.target.closest('[data-colors]');
      if (box && box.contains(e.relatedTarget)) return;
      var cat = preview.cat; preview = null;
      swap(cat, layersOf(items[state[cat]])); dots(cat);
    });
    root.addEventListener('click', function (e) {
      var d = e.target.closest('[data-color]');
      if (d) { preview = null; color(d.closest('[data-colors]').getAttribute('data-colors'), d.getAttribute('data-color')); return; }
      var c = e.target.closest('[data-chips] [data-id]');
      if (c) select(c.getAttribute('data-cat'), c.getAttribute('data-id'));
    });

    return fetch(BASE + 'data/catalog.json', { cache: 'no-cache' })
      .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
      .then(function (data) {
        catalog = data;
        el.stage.style.aspectRatio = catalog.canvas.width + ' / ' + catalog.canvas.height;
        catalog.items.forEach(function (it) { items[it.id] = it; (byCat[it.category] = byCat[it.category] || []).push(it); });
        CATS.forEach(function (c) { state[c] = (opts.start && items[opts.start[c]] && opts.start[c]) || byCat[c][0].id; });
        if (opts.start && opts.start.topColor) colorPick[state.top] = opts.start.topColor;
        // first paint waits for every layer, so the stripped base never shows alone
        el.layers.style.visibility = 'hidden';
        Promise.all([swap('stage', catalog.stage)].concat(CATS.map(function (c) { return swap(c, layersOf(items[state[c]])); })).concat([swap('override', overrides())]))
          .then(function () { el.layers.style.visibility = ''; el.stage.classList.add('is-ready'); });
        render();
        var idle = window.requestIdleCallback || function (f) { return setTimeout(f, 600); };
        idle(function () { catalog.items.forEach(function (it) { layersOf(it).forEach(function (l) { if (l.src) load(l.src); }); }); });
        return {
          el: root, stage: el.stage, catalog: catalog, byCat: byCat, items: items, state: state,
          select: function (cat, id) { select(cat, id); },
          color: color, colorOf: currentColor
        };
      })
      .catch(function (err) {
        el.flag.hidden = false;
        el.flag.textContent = 'Katalog Coba Yuk gagal dimuat (' + err.message + ').';
        throw err;
      });
  }

  window.HKCoba = { mount: mount };
})();
