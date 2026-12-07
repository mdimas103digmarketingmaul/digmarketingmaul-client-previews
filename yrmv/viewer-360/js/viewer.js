(() => {
  // 24 photo frames, 15° apart. Frame 0 = outer side (toe right), 6 = front,
  // 12 = inner side, 18 = back. Dragging left brings the toe toward the viewer.
  const N = 24;
  const BASE = './assets/spin/olive-men/';
  const NAMES = { 0: 'sisi luar', 6: 'depan', 12: 'sisi dalam', 18: 'belakang' };
  const AUTO_MS = 150;      // autoplay: time per frame
  const STEP_MS = 45;       // preset buttons: time per frame
  const MAX_ZOOM = 2.6;

  const stage = document.querySelector('.stage');
  const view = document.getElementById('spin-view');
  const img = document.getElementById('frame');
  const loader = document.getElementById('loader');
  const bar = loader.querySelector('span');
  const hint = document.getElementById('hint');
  const dial = document.getElementById('dial');
  const autoBtn = document.getElementById('autoplay');
  const resetBtn = document.getElementById('reset');
  const viewButtons = [...document.querySelectorAll('[data-view]')];

  const pad = (i) => String(i).padStart(2, '0');
  const mod = (i) => ((i % N) + N) % N;
  const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  if (window.matchMedia('(pointer: coarse)').matches) {
    document.getElementById('hint-text').textContent = 'Geser untuk memutar · cubit untuk zoom';
  }

  // ---------- Frames ----------
  const size = () => (view.clientWidth * (window.devicePixelRatio || 1) > 1000 ? 'lg' : 'sm');
  const set = size();
  const urls = Array.from({ length: N }, (_, i) => `${BASE}${set}/${pad(i)}.jpg`);
  const hdUrl = (i) => `${BASE}hd/${pad(i)}.jpg`;
  const frames = new Array(N);
  const hd = new Map();
  let loaded = 0;

  img.src = urls[0];
  urls.forEach((u, i) => {
    const im = new Image();
    im.decoding = 'async';
    im.src = u;
    const done = () => {
      frames[i] = im;
      loaded += 1;
      bar.style.width = `${Math.round((loaded / N) * 100)}%`;
      if (loaded === N) ready();
    };
    (im.decode ? im.decode() : Promise.resolve()).then(done, done);
  });

  // ---------- Dial ----------
  for (let i = 0; i < N; i++) {
    const t = document.createElement('i');
    if (i % 6 === 0) t.className = 'q';
    dial.appendChild(t);
  }
  const ticks = [...dial.children];

  // ---------- State ----------
  let pos = 0;          // continuous frame position
  let shown = -1;
  let zoom = 1, panX = 0, panY = 0;
  let autoplay = !reduceMotion;
  let isReady = false;
  let userTouched = false;
  let hintTimer;

  const render = () => {
    const f = mod(Math.round(pos));
    if (f !== shown) {
      shown = f;
      const big = zoom > 1.05 && hd.get(f);
      img.src = big ? big.src : (frames[f] ? frames[f].src : urls[f]);
      ticks.forEach((t, i) => t.classList.toggle('on', i === f));
      view.setAttribute('aria-valuenow', String(f * 15));
      view.setAttribute('aria-valuetext', `${f * 15}°${NAMES[f] ? ', ' + NAMES[f] : ''}`);
      viewButtons.forEach((b) => b.classList.toggle('is-active', Number(b.dataset.view) === f && !spinning()));
      if (zoom > 1.05) loadHd(f);
    }
  };

  // ---------- Zoom ----------
  const applyZoom = () => {
    const w = view.clientWidth, h = view.clientHeight;
    const maxX = 0, minX = w - w * zoom;
    const maxY = 0, minY = h - h * zoom;
    panX = Math.min(maxX, Math.max(minX, panX));
    panY = Math.min(maxY, Math.max(minY, panY));
    img.style.transform = zoom === 1 ? '' : `translate(${panX}px, ${panY}px) scale(${zoom})`;
    const z = zoom > 1.05;
    view.classList.toggle('is-zoomed', z);
    stage.classList.toggle('is-zoomed', z);
    if (z) loadHd(shown);
  };
  const zoomAt = (factor, cx, cy) => {
    const r = view.getBoundingClientRect();
    const x = cx === undefined ? r.width / 2 : cx - r.left;
    const y = cy === undefined ? r.height / 2 : cy - r.top;
    const nz = Math.min(MAX_ZOOM, Math.max(1, zoom * factor));
    panX = x - ((x - panX) * nz) / zoom;
    panY = y - ((y - panY) * nz) / zoom;
    zoom = nz;
    if (zoom === 1) { panX = 0; panY = 0; }
    applyZoom();
  };
  const loadHd = (f) => {
    if (f < 0 || hd.has(f)) return;
    const im = new Image();
    hd.set(f, null);
    im.src = hdUrl(f);
    (im.decode ? im.decode() : Promise.resolve()).then(() => {
      hd.set(f, im);
      if (shown === f && zoom > 1.05) img.src = im.src;
    }, () => hd.delete(f));
  };

  // ---------- Motion ----------
  let raf = 0, last = 0, target = null, velocity = 0;
  const spinning = () => autoplay || target !== null || Math.abs(velocity) > 0.001;

  const tick = (t) => {
    const dt = last ? Math.min(64, t - last) : 16;
    last = t;
    if (target !== null) {
      const d = target - pos;
      const step = (dt / STEP_MS) * Math.sign(d);
      if (Math.abs(d) <= Math.abs(step)) { pos = target; target = null; shown = -1; }
      else pos += step;
    } else if (Math.abs(velocity) > 0.001) {
      pos += velocity * dt;
      velocity *= Math.pow(0.0025, dt / 1000);   // friction
      if (Math.abs(velocity) < 0.002) { velocity = 0; pos = Math.round(pos); shown = -1; }
    } else if (autoplay && isReady && zoom === 1) {
      pos += dt / AUTO_MS;
    }
    render();
    raf = requestAnimationFrame(tick);
  };

  const setAutoplay = (on) => {
    autoplay = on;
    autoBtn.classList.toggle('is-on', on);
    autoBtn.setAttribute('aria-pressed', String(on));
    shown = -1;
  };

  const hideHint = () => {
    userTouched = true;
    clearTimeout(hintTimer);
    hint.classList.add('is-gone');
  };

  const goTo = (f) => {
    const cur = Math.round(pos);
    let d = mod(f - cur);
    if (d > N / 2) d -= N;
    velocity = 0;
    target = cur + d;
    pos = cur;
  };

  function ready() {
    isReady = true;
    loader.classList.add('is-done');
    hintTimer = setTimeout(() => { if (!userTouched) hint.classList.add('is-visible'); }, 700);
  }

  // ---------- Pointer: drag to spin, drag to pan when zoomed, pinch to zoom ----------
  const pointers = new Map();
  let dragX = 0, dragY = 0, dragPos = 0, lastMoveT = 0, lastMoveX = 0, pinch = null;
  const pxPerFrame = () => Math.max(10, view.clientWidth / 30);

  view.addEventListener('pointerdown', (e) => {
    view.setPointerCapture(e.pointerId);
    pointers.set(e.pointerId, { x: e.clientX, y: e.clientY });
    hideHint();
    setAutoplay(false);
    target = null; velocity = 0;
    if (pointers.size === 2) {
      const [a, b] = [...pointers.values()];
      pinch = { d: Math.hypot(a.x - b.x, a.y - b.y), z: zoom };
      return;
    }
    dragX = e.clientX; dragY = e.clientY; dragPos = pos;
    lastMoveT = performance.now(); lastMoveX = e.clientX;
    view.classList.add('is-dragging');
  });

  view.addEventListener('pointermove', (e) => {
    if (!pointers.has(e.pointerId)) return;
    const prev = pointers.get(e.pointerId);
    pointers.set(e.pointerId, { x: e.clientX, y: e.clientY });
    if (pointers.size === 2 && pinch) {
      const [a, b] = [...pointers.values()];
      const d = Math.hypot(a.x - b.x, a.y - b.y);
      zoomAt((pinch.z * d) / pinch.d / zoom, (a.x + b.x) / 2, (a.y + b.y) / 2);
      return;
    }
    if (zoom > 1.05) {
      panX += e.clientX - prev.x;
      panY += e.clientY - prev.y;
      applyZoom();
      return;
    }
    pos = dragPos - (e.clientX - dragX) / pxPerFrame();
    const now = performance.now();
    if (now - lastMoveT > 0) {
      const v = -((e.clientX - lastMoveX) / pxPerFrame()) / (now - lastMoveT);
      velocity = 0.6 * velocity + 0.4 * v;
    }
    lastMoveT = now; lastMoveX = e.clientX;
  });

  const endPointer = (e) => {
    if (!pointers.has(e.pointerId)) return;
    pointers.delete(e.pointerId);
    if (pointers.size < 2) pinch = null;
    if (pointers.size === 0) {
      view.classList.remove('is-dragging');
      if (zoom > 1.05 || performance.now() - lastMoveT > 80) velocity = 0;
      velocity = Math.max(-0.05, Math.min(0.05, velocity));
      if (!velocity) { pos = Math.round(pos); shown = -1; }
    }
  };
  view.addEventListener('pointerup', endPointer);
  view.addEventListener('pointercancel', endPointer);

  view.addEventListener('wheel', (e) => {
    e.preventDefault();
    hideHint();
    setAutoplay(false);
    zoomAt(Math.exp(-e.deltaY * 0.0022), e.clientX, e.clientY);
  }, { passive: false });

  view.addEventListener('dblclick', (e) => {
    hideHint();
    setAutoplay(false);
    if (zoom > 1.05) { zoom = 1; panX = 0; panY = 0; applyZoom(); }
    else zoomAt(2.2 / zoom, e.clientX, e.clientY);
  });

  view.addEventListener('keydown', (e) => {
    const k = e.key;
    if (k === 'ArrowLeft' || k === 'ArrowRight') {
      e.preventDefault(); hideHint(); setAutoplay(false);
      target = null; velocity = 0;
      pos = Math.round(pos) + (k === 'ArrowLeft' ? 1 : -1);
    } else if (k === '+' || k === '=') { zoomAt(1.25); }
    else if (k === '-') { zoomAt(0.8); }
  });

  // ---------- Panel ----------
  viewButtons.forEach((btn) => {
    btn.addEventListener('click', () => {
      hideHint();
      setAutoplay(false);
      zoom = 1; panX = 0; panY = 0; applyZoom();
      goTo(Number(btn.dataset.view));
    });
  });

  autoBtn.addEventListener('click', () => {
    target = null; velocity = 0;
    if (!autoplay) { zoom = 1; panX = 0; panY = 0; applyZoom(); }
    setAutoplay(!autoplay);
  });

  resetBtn.addEventListener('click', () => {
    zoom = 1; panX = 0; panY = 0; applyZoom();
    goTo(0);
    setAutoplay(!reduceMotion);
  });

  document.querySelectorAll('[data-zoom]').forEach((btn) => {
    btn.addEventListener('click', () => {
      hideHint();
      setAutoplay(false);
      zoomAt(btn.dataset.zoom === 'in' ? 1.35 : 1 / 1.35);
    });
  });

  window.addEventListener('resize', applyZoom);
  setAutoplay(autoplay);
  render();
  raf = requestAnimationFrame(tick);
})();
