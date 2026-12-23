"""Shared parts for the generated pages: page shell, navbar/footer, and section components.
Navbar, footer and the download section are read from ../../qris/index.html, so that page stays the one template."""
import html as H
from garis import D as GARIS, svg as garis_svg
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]          # hijra-bank/
TPL = (ROOT / 'qris/index.html').read_text()
VER = 'v=22'
RIP = 'https://storage.googleapis.com/prod-hijra-riplay-document/'

# old URL on hijra.id -> folder in this preview (the slug stays the same on the new site)
LOCAL = ['mulai-hijra', 'tabungan', 'qris', 'ppob', 'cardless-withdrawal', 'deposito', 'cwld', 'hria',
         'pembiayaan-modal-kerja', 'pembiayaan-investasi', 'pembiayaan-anjak-piutang', 'pembiayaan-pemilikan-rumah',
         'hijra-for-business', 'qris-soundbox', 'blog', 'visi-misi', 'manajemen-hijra', 'career', 'faq', 'whistleblowing-system',
         'laporan-tata-kelola', 'hubungi-kami', 'aduan-nasabah', 'ringkasan-informasi',
         'terms-conditions', 'privacy-policy', 'ambulance']
GROUP = {'ekosistem': 'Ekosistem', 'blog': 'Blog', 'visi-misi': 'Tentang Hijra', 'manajemen-hijra': 'Tentang Hijra',
         'career': 'Tentang Hijra', 'laporan-tata-kelola': 'Tentang Hijra', 'ambulance': 'Tentang Hijra',
         **dict.fromkeys(['hijra-for-business', 'pembiayaan-modal-kerja', 'pembiayaan-investasi', 'pembiayaan-anjak-piutang', 'qris-soundbox'], 'Institusi'),
         **dict.fromkeys(['faq', 'whistleblowing-system', 'hubungi-kami', 'aduan-nasabah', 'ringkasan-informasi', 'terms-conditions', 'privacy-policy'], 'Bantuan')}
# every other page belongs to Individu (navbar revisi 2027: Individu, Institusi, Ekosistem, Blog, Tentang Hijra, Bantuan)


def relink(s, cur=None):
    """Point navbar, footer and in-page links to the local pages. Written for pages one folder deep ('../')."""
    s = re.sub(r'href="\./" aria-current="page"', 'href="../qris/"', s)
    for slug in LOCAL:
        s = re.sub(r'href="https://hijra\.id/%s/?" target="_blank" rel="noopener"' % re.escape(slug), 'href="../%s/"' % slug, s)
    if cur:
        s = s.replace('href="../%s/"' % cur, 'href="./" aria-current="page"')
    return s


def mark_group(s, slug):
    s = s.replace('nav__top is-active', 'nav__top')
    g = GROUP.get(slug, 'Individu')
    return re.sub(r'class="nav__top"([^>]*)>%s(?=[<])' % re.escape(g), r'class="nav__top is-active"\1>%s' % g, s, count=1)


def deep(s, R):
    return s if R == '../' else s.replace('"../', '"' + R).replace("'../", "'" + R)


NAV = TPL[TPL.index('<header'):TPL.index('</header>') + 9]
FOOT = TPL[TPL.index('<footer'):TPL.index('</footer>') + 9]
DL = TPL[TPL.index('<section class="dl"'):]
DL = DL[:DL.index('</section>') + 10]


def shell(slug, title, desc, body, nav='nav nav--ink', R='../', cur=None, pre='', lang='id'):
    head = mark_group(relink(NAV, cur or slug), slug).replace('class="nav nav--ink"', 'class="%s"' % nav)
    if 'solid' in nav:
        head = head.replace('data-nav>', 'data-nav data-nav-solid>', 1)
    foot = relink(FOOT, cur or slug)
    out = f'''<!doctype html>
<html lang="id">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>{title} · Hijra Bank</title>
  <meta name="description" content="{H.escape(desc)} Preview internal oleh DIGMARKETINGMAUL.">
  <meta name="robots" content="noindex, nofollow">
  <meta name="theme-color" content="#011419">
  <link rel="icon" href="../home-exploration/shared/assets/brand/favicon-32.png" type="image/png" sizes="32x32">
  <link rel="apple-touch-icon" href="../home-exploration/shared/assets/brand/favicon-180.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,700&family=Nunito:wght@500;700;800&family=Poppins:wght@500;600;700&family=Roboto+Mono:wght@500;700&display=swap" rel="stylesheet">
{pre}  <link rel="stylesheet" href="../home-exploration/shared/core.css">
  <link rel="stylesheet" href="../home/css/home.css?v=13">
  <link rel="stylesheet" href="../qris/css/qris.css?v=5">
  <link rel="stylesheet" href="../halaman/css/halaman.css?{VER}">
  <script>document.documentElement.classList.add('js'); window.HB_ROOT = '../home-exploration/';</script>
</head>
<body class="pg">
  <!-- dibuat oleh halaman/build/build.py; ubah isinya di halaman/build/pages.py -->
  <a class="skip" href="#main">Lewati ke konten</a>

  {head}

  <main id="main"{'' if lang == 'id' else ' lang="%s"' % lang}>
{body}
  </main>

  {foot}

  <script src="../home-exploration/shared/core.js"></script>
  <script src="../home-exploration/js/nav.js"></script>
  <script src="../halaman/js/halaman.js?{VER}"></script>
</body>
</html>
'''
    if 'id="unduh"' not in body:
        out = out.replace('href="#unduh"', 'href="../mulai-hijra/#unduh"')
    return deep(out, R)


# ---------- small pieces ----------
def h2(a, b='', id='', cls=''):
    i = f' id="{id}"' if id else ''
    m = f' <span class="mute">{b}</span>' if b else ''
    return f'<h2 class="h2 rv{" " + cls if cls else ""}"{i}>{a}{m}</h2>'


def ic(n, alt=''):
    if n in GARIS:  # line icon in a soft tile (3D icons retired 22 Dec 2026)
        return f'<span class="gi-t">{garis_svg(n)}</span>'
    return f'<img src="../halaman/assets/ikon/{n}.webp" alt="{alt}" loading="lazy">'


def btn(label, href, cls='btn--ink', ext=False):
    e = ' target="_blank" rel="noopener"' if ext else ''
    return f'<a class="btn {cls}" href="{href}"{e}>{label} <span class="btn__arr" aria-hidden="true">→</span></a>'


LEGAL = 'Berizin dan diawasi OJK dan Bank Indonesia. Peserta penjaminan LPS.'


def copy(t, lead, b1, b2=None, legal=LEGAL):
    two = f'<a class="hero__more" href="{b2[1]}">{b2[0]}</a>' if b2 else ''
    return f'''<div class="hx__copy">
        <h1 class="hero__t">{t}</h1>
        <p class="hero__lead">{lead}</p>
        {f'<div class="hero__cta">{b1}{two}</div>' if b1 else ''}
        {f'<p class="hero__legal">{legal}</p>' if legal else ''}
      </div>'''


def hero_photo(src, alt, c, op='50% 40%', iw='72%', size=(1400, 939), srcset=''):
    ss = f' srcset="{srcset}" sizes="(max-width: 860px) 160vw, 80vw"' if srcset else ''
    return f'''    <section class="hx hx--photo" style="--op:{op};--iw:{iw}">
      <img class="hx__img" src="{src}"{ss} alt="{alt}" width="{size[0]}" height="{size[1]}" fetchpriority="high">
      <div class="hx__in">{c}</div>
    </section>'''


def hero_baru(n, alt, c, mk='transparent, #000 30%', op='100% 40%', iw='88%'):
    """Foto 16:9 dengan orang di kanan. mk: bagian kiri foto yang disamarkan ke warna halaman."""
    p = f'../halaman/assets/foto/hero-{n}-'
    return hero_photo(p + '2400.webp', alt, c, op, iw, (2400, 1340), ', '.join(f'{p}{w}.webp {w}w' for w in (1400, 2400, 3840))).replace(
        'class="hx hx--photo" style="', f'class="hx hx--photo hx--baru" style="--iww:{iw};--mk:linear-gradient(90deg, {mk});')


def facts_row(rows):
    return '    <section class="fxs"><div class="w">' + facts(rows).replace('class="fx"', f'class="fx fx--r rv" style="--n:{len(rows)}"') + '</div></section>'


def hero_split(c, vis, tone='hx--mist'):
    return f'''    <section class="hx hx--split {tone}">
      <div class="hx__in">{c}<div class="hx__vis">{vis}</div></div>
    </section>'''


def hero_type(c, dark=False, extra=''):
    return f'''    <section class="hx hx--type{' hx--dark' if dark else ''}">
      <div class="hx__in">{c}{extra}</div>
    </section>'''


def facts(rows):
    return '<dl class="fx">' + ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in rows) + '</dl>'


def sec(inner, cls='', id=''):
    i = f' id="{id}"' if id else ''
    return f'    <section class="sec {cls}"{i}><div class="w">{inner}</div></section>'


def cards(items, cls=''):
    return f'<div class="kc {cls}">' + ''.join(
        f'<article class="kc__i rv">{ic(i)}<div><h3>{t}</h3><p>{p}</p></div></article>' for i, t, p in items) + '</div>'


def rows(items):
    return '<dl class="rw rv">' + ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in items) + '</dl>'


def ul(items):
    return '<ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'


def checks(items):
    return '<ul class="ls rv">' + ''.join(f'<li><span>{x}</span></li>' for x in items) + '</ul>'


def duo(left, right, mid=False, stick=False):
    return f'<div class="duo{" duo--mid" if mid else ""}"><div{" class=" + chr(34) + "duo__stick" + chr(34) if stick else ""}>{left}</div><div>{right}</div></div>'


def faq(items, name='fq'):
    return '<div class="fq rv">' + ''.join(
        f'<details name="{name}"><summary>{q}</summary><div class="fq__a">{a if a.startswith("<") else "<p>" + a + "</p>"}</div></details>' for q, a in items) + '</div>'


def faq_sec(items, cls='sec--pale', more=None):
    m = f'<p class="lead">Tidak menemukan jawabannya? <a class="more" style="margin:0" href="../faq/{more or ""}">Buka Pusat Bantuan <span aria-hidden="true">→</span></a></p>'
    return sec(duo(h2('Yang sering', 'ditanyakan.', cls='h2--s') + m, faq(items), stick=True), cls, 'faq')


def table(head, body, hi=2, cap='', c=True, num=()):
    th = ''.join(f'<th scope="col"{" class=hi" if i == hi else ""}>{x}</th>' for i, x in enumerate(head))
    tr = ''
    for r in body:
        tr += f'<tr><th scope="row">{r[0]}</th>' + ''.join(
            '<td{}{}>{}</td>'.format(
                (' class="%s"' % ' '.join(x for x in ['hi' if i == hi else '', 'num' if i in num else ''] if x)) if (i == hi or i in num) else '',
                f' data-l="{re.sub("<[^>]+>", "", head[i])}"' if c else '', x)
            for i, x in enumerate(r) if i) + '</tr>'
    return f'<table class="tb{" tb--c" if c else ""} rv"><caption class="sr-only">{cap}</caption><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>'


YES = '<span class="yes" role="img" aria-label="Ya"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.5 12.5l3.6 3.6 7.6-8"/></svg></span>'
NO = '<span class="no" role="img" aria-label="Tidak"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 7l10 10M17 7L7 17"/></svg></span>'


def steps(a, b, items, cls=''):
    """items: (icon html, title, text, visual html)"""
    li = ''
    for n, (icon, t, p, _) in enumerate(items, 1):
        on = n == 1
        li += f'''
            <li class="st__item{' is-on' if on else ''}" data-step>
              <button type="button" aria-expanded="{'true' if on else 'false'}" aria-controls="st-{n}"><span class="st__ic">{icon}</span><span class="st__t"><small>Langkah {n}</small>{t}</span></button>
              <div class="st__d" id="st-{n}"><p>{p}</p></div>
              <i class="st__bar" aria-hidden="true"></i>
            </li>'''
    vis = ''.join(v.replace('>', f' data-shot{"" if n else ""}>', 1) if False else f'<div data-shot class="{"is-on" if not n else ""}">{v}</div>' for n, (_, _, _, v) in enumerate(items))
    return f'''    <section class="st {cls}" id="cara">
      <div class="w st__grid" data-steps>
        <div class="st__copy">
          {h2(a, b)}
          <ol class="st__list">{li}
          </ol>
          <button class="st__again" type="button" data-steps-play hidden>Putar ulang</button>
        </div>
        <div class="st__phone rv"><div class="stg">{vis}</div></div>
      </div>
    </section>'''


def steps_foto(a, b, items, cls=''):
    """Steps with real photos (preview 1, QRIS Soundbox). items: (title, text, src, alt, object-position).
    A line runs once around the photo while the step plays; when it closes, the next photo comes. No repeated text in the picture."""
    n = len(items)
    ring = '<svg class="st__ring" viewBox="0 0 60 60" aria-hidden="true"><circle cx="30" cy="30" r="27"/></svg>'
    line = '<svg class="sf__line" aria-hidden="true"><rect class="sf__track"/><rect class="sf__run"/></svg>'
    vis = []
    for i, (t, p, src, alt, pos) in enumerate(items):
        vis.append((t, p, f'''<figure class="sf">{line}<div class="sf__ph"><img class="sf__img" src="{src}" alt="{alt}" loading="lazy" style="object-position:{pos}"><span class="sf__tag">{i + 1}/{n}</span></div></figure>'''))
    return steps(a, b, [(f'{ring}<b>{i + 1}</b>', t, p, v) for i, (t, p, v) in enumerate(vis)], 'st--w st--foto ' + cls)


def art(n):
    return f'<img src="../halaman/assets/ikon/{n}.webp" alt="" loading="lazy">'


# ---------- phone ----------
BAR = '<div class="dev__bar"><span>09.41</span><i></i><b></b></div>'
TAB = '<img class="dev__tab" src="../home-exploration/shared/assets/brand/tabbar.webp" alt="" loading="lazy">'


def dev(inner, tab=False, alt=''):
    a = f' role="img" aria-label="{alt}"' if alt else ' aria-hidden="true"'
    return f'<div class="dev"{a}><div class="dev__s{" dev__s--tab" if tab else ""}">{BAR}{inner}{TAB if tab else ""}</div></div>'


def dev_shot(n, alt):
    return dev(f'<img class="dev__img" src="../home-exploration/shared/assets/app/{n}.jpg" alt="" loading="lazy">', True, alt)


def ap_rows(r):
    return '<div class="ap__r">' + ''.join(f'<span>{a}<b>{b}</b></span>' for a, b in r) + '</div>'


def dev_form(title, label, value, r, b, alt, mono=False):
    v = f'<div class="ap__f">{value}</div>' if mono else f'<div class="ap__n">{value}</div>'
    return dev(f'<div class="ap"><div class="ap__h">{title}</div><div class="ap__l">{label}</div>{v}{ap_rows(r)}<div class="ap__b">{b}</div></div>', False, alt)


def dev_pin(amount):
    k = ''.join(f'<b>{x}</b>' for x in ['1', '2', '3', '4', '5', '6', '7', '8', '9', 'Lupa', '0', 'Hapus'])
    return dev(f'<div class="ap"><div class="ap__h">Masukkan PIN</div><div class="ap__l" style="text-align:center">{amount}</div><div class="ap__p"><i></i><i></i><i></i><i></i><i></i><i></i></div><div class="ap__k">{k}</div></div>', False, 'Layar memasukkan PIN')


def dev_ok(title, r, alt):
    return dev(f'<div class="ap"><div class="ap__ok"><svg viewBox="0 0 24 24"><path d="M5.5 12.5l4.2 4.2 9-9.6"/></svg></div><div class="ap__t">{title}</div>{ap_rows(r)}<div class="ap__b">Selesai</div></div>', False, alt)


# ---------- closing blocks ----------
def riplay(url, what):
    return f'''    <section class="rip" id="riplay">
      <div class="w rip__card rv">
        <span class="rip__vis">{garis_svg('riplay', 'gi', 1.5)}</span>
        <div class="rip__tx">
          <h2>Ringkasan Informasi Produk &amp; Layanan</h2>
          <p>Baca dulu Ringkasan Informasi Produk dan Layanan (RIPLAY) {what} dari BPRS Hijra ALAMI.</p>
          <a class="btn btn--ink" href="{RIP}{url}" target="_blank" rel="noopener">Lihat RIPLAY <span class="rip__pdf">PDF</span></a>
        </div>
      </div>
    </section>'''


def download(a='Unduh Hijra Bank', b='sekarang.', p=None):
    s = DL.replace('Unduh Hijra Bank<br><span class="mute">sekarang.</span>', f'{a}<br><span class="mute">{b}</span>')
    if p:
        s = re.sub(r'<p>Saatnya #LifeUpgrade.*?</p>', f'<p>{p}</p>', s)
    return '    ' + s


ADDR = 'Ruko Pondok Indah Plaza 1, Jl. Metro Duta Sektor II Blok UA No. 7-8, Pondok Indah, Jakarta Selatan 12310'


def contact(a, b, p, id='kontak', en=False):
    r = [('Live chat', 'Sahabat Hijra di aplikasi Hijra Bank. Senin–Jumat, 08.00–17.00 WIB'),
         ('Datang langsung', ADDR + '. Senin–Jumat, 09.00–15.00 WIB, kecuali hari libur'),
         ('Media sosial', '<a href="https://www.instagram.com/ikuthijra/" target="_blank" rel="noopener">Instagram @ikuthijra</a>, <a href="https://www.tiktok.com/@ikuthijra" target="_blank" rel="noopener">TikTok @ikuthijra</a>, <a href="https://www.threads.com/@ikuthijra" target="_blank" rel="noopener">Threads @ikuthijra</a>, <a href="https://www.facebook.com/HijraBankID/" target="_blank" rel="noopener">Facebook Hijra Bank</a> dan <a href="https://twitter.com/sahabathijra" target="_blank" rel="noopener">X @sahabathijra</a>')]
    if en:
        r = [('Visit us', ADDR.replace('Jakarta Selatan', 'South Jakarta') + '. Monday to Friday, 09.00–15.00 WIB'),
             ('Social media', r[2][1].replace(' dan ', ' and '))]
    jam = 'Monday to Friday, 08.00–17.00 WIB' if en else 'Senin–Jumat, 08.00–17.00 WIB'
    left = f'{h2(a, b)}<p class="ct__p">{p}</p><a class="ct__tel" href="tel:1500317" aria-label="Telepon Call Center 1500317">1500317</a><p class="ct__p" style="margin-top:10px">Call Center, {jam}</p>'
    return f'    <section class="ct" id="{id}"><div class="w">{duo(left, rows(r), mid=True)}</div></section>'


def nexts(items, title=('Lihat juga', 'layanan lain.'), cls='sec--tight'):
    n = ' nx--3' if len(items) == 3 else ''
    return sec(h2(*title, cls='h2--s') + f'<div class="nx{n}">' + ''.join(
        f'<a class="rv" href="../{s if "#" in s else s + "/"}"><b>{t}</b><span>{p}<i aria-hidden="true">→</i></span></a>' for s, t, p in items) + '</div>', cls)
