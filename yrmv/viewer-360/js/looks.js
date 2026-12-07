(() => {
  const BASE = './assets/looks/olive-men/';
  const LOOKS = [
    { id: '00', cat: 'Daily',   name: 'Kaos putih & chino',        alt: 'kaos putih dan chino' },
    { id: '01', cat: 'Kantor',  name: 'Oxford biru & chino navy',  alt: 'kemeja oxford biru dan chino navy' },
    { id: '02', cat: 'Kantor',  name: 'Blazer navy tanpa dasi',    alt: 'blazer navy, kemeja putih dan celana abu-abu' },
    { id: '03', cat: 'Formal',  name: 'Setelan jas & dasi',        alt: 'setelan jas abu tua dan dasi' },
    { id: '04', cat: 'Ibadah',  name: 'Gamis putih & kopiah',      alt: 'gamis putih dan kopiah' },
    { id: '05', cat: 'Ibadah',  name: 'Baju koko & peci',          alt: 'baju koko dan peci' },
    { id: '06', cat: 'Batik',   name: 'Batik parang · kondangan',  alt: 'kemeja batik dan celana hitam' },
    { id: '09', cat: 'Weekend', name: 'Polo rajut & celana krem',  alt: 'polo rajut cokelat dan celana krem' },
  ];
  const list = document.getElementById('look-list');
  const img = document.getElementById('look-img');
  const cat = document.getElementById('look-cat');
  const nm = document.getElementById('look-name');
  if (!list || !img) return;

  const cache = new Map();
  const preload = (l) => {
    if (cache.has(l.id)) return cache.get(l.id);
    const im = new Image(); im.src = BASE + l.id + '.jpg';
    const p = (im.decode ? im.decode() : Promise.resolve()).catch(() => {}).then(() => im);
    cache.set(l.id, p); return p;
  };

  let cur = 0, token = 0;
  const select = (i, focus) => {
    cur = (i + LOOKS.length) % LOOKS.length;
    const l = LOOKS[cur], t = ++token;
    [...list.children].forEach((b, k) => {
      b.setAttribute('aria-selected', k === cur ? 'true' : 'false');
      b.tabIndex = k === cur ? 0 : -1;
    });
    if (focus) list.children[cur].focus();
    cat.textContent = l.cat; nm.textContent = l.name;
    img.classList.add('is-swap');
    preload(l).then(() => {
      if (t !== token) return;
      img.src = BASE + l.id + '.jpg';
      img.alt = 'Model memakai C1 Olive dengan ' + l.alt;
      requestAnimationFrame(() => img.classList.remove('is-swap'));
    });
  };

  LOOKS.forEach((l, i) => {
    const b = document.createElement('button');
    b.type = 'button'; b.className = 'look-chip'; b.setAttribute('role', 'option');
    b.innerHTML = '<img src="' + BASE + 't' + l.id + '.jpg" alt="" width="200" height="200" loading="lazy">' +
                  '<span class="c">' + l.cat + '</span><span class="n">' + l.name + '</span>';
    b.addEventListener('click', () => select(i));
    b.addEventListener('pointerenter', () => preload(l));
    list.appendChild(b);
  });
  list.addEventListener('keydown', (e) => {
    const d = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[e.key];
    if (d) { e.preventDefault(); select(cur + d, true); }
  });
  select(0);

  // warm the cache once the section is near
  const io = 'IntersectionObserver' in window ? new IntersectionObserver((es) => {
    if (es.some((x) => x.isIntersecting)) { LOOKS.forEach(preload); io.disconnect(); }
  }, { rootMargin: '400px' }) : null;
  if (io) io.observe(list); else LOOKS.forEach(preload);
})();
