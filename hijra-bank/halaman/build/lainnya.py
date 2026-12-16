"""About, help and blog pages. Text comes from hijra.id (read 16 Des 2026)."""
import artikel_deposito
import json
from html import unescape
from layanan import *
import soundbox  # noqa: F401  menambah halaman qris-soundbox
import laporan  # noqa: F401  laporan, RIPLAY, pengaduan, hubungi kami
import pelengkap  # noqa: F401  legal, ambulans, acara

MON = ['Januari', 'Februari', 'Maret', 'April', 'Mei', 'Juni', 'Juli', 'Agustus', 'September', 'Oktober', 'November', 'Desember']
tgl = lambda s: f'{int(s[8:10])} {MON[int(s[5:7]) - 1]} {s[:4]}'

# ================================================================ Visi & Misi
page('visi-misi', 'Visi & Misi', 'Visi, misi, legalitas, dan perjalanan Hijra Bank sejak ALAMI berdiri pada 2017.', [
    hero_type(copy('Sejahtera bersama, <em>dengan teknologi.</em>', 'Visi Hijra Bank: mewujudkan masyarakat yang sejahtera dengan menggunakan teknologi dan berdasarkan prinsip syariah.', '', None, '')),
    f'    <img class="ph-band" src="../halaman/assets/foto/hero-visi-2400.webp" srcset="../halaman/assets/foto/hero-visi-1400.webp 1400w, ../halaman/assets/foto/hero-visi-2400.webp 2400w, ../halaman/assets/foto/hero-visi-3840.webp 3840w" sizes="100vw" alt="Pasangan muda dan para tetangga membagikan paket bahan makanan di gang perumahan" width="2400" height="1340">',
    sec(duo(h2('Tiga misi', 'yang kami jalankan.'), rows([
        ('Mudah digunakan', 'Membangun solusi keuangan syariah yang kompetitif dan mudah digunakan.'),
        ('Terbuka luas', 'Membuka akses keuangan syariah yang lebih luas dan meningkatkan inklusi keuangan.'),
        ('Berdampak baik', 'Mewujudkan kontribusi positif bagi masyarakat luas dengan mendukung setiap tujuan baik dari seluruh pemangku kepentingan.')]), stick=True)),
    sec(h2('Perjalanan', 'kami.') + '''<ol class="tl rv">
      <li><h3>2017</h3><ul><li>ALAMI resmi berdiri sebagai perusahaan fintech syariah</li></ul></li>
      <li><h3>2020</h3><ul><li>ALAMI resmi mendapatkan tanda berizin dari OJK</li><li>ALAMI Mobile Apps diluncurkan</li><li>Total penyaluran mencapai Rp325 miliar</li></ul></li>
      <li><h3>2021</h3><ul><li>Penghargaan the best P2P Financing Platform dari The Asset</li><li>ALAMI mengakuisisi BPRS Cempaka Al-Amin, lalu menyempurnakan teknologinya</li></ul></li>
      <li><h3>2022</h3><ul><li>Hijra Bank diluncurkan</li></ul></li></ol>''', 'sec--sky'),
    sec(duo(h2('Legalitas', 'Hijra Bank.'), '''<div class="prose rv"><p>Hijra Bank memiliki izin usaha sejak 2009 berdasarkan Keputusan Gubernur Bank Indonesia No. 11/16/KEP.GBI/DpG/2009 tanggal 25 Maret 2009 tentang Pemberian Izin Usaha PT Bank Pembiayaan Rakyat Syariah Cempaka Al Amin.</p>
      <p>Sehubungan dengan perubahan nama, Otoritas Jasa Keuangan memberikan persetujuan melalui Surat No. SR-84/KR.011/2021 tanggal 20 Mei 2021 perihal Penetapan Penggunaan Izin Usaha BPRS dengan Nama Baru, dari PT BPRS Cempaka Al Amin menjadi PT BPRS Hijra Alami.</p>
      <p><a class="more" href="https://hijra.id/blog/uncategorized/info-perubahan-nama-menjadi-pt-bank-perekonomian-rakyat-syariah-hijra-alami/" target="_blank" rel="noopener">Info perubahan nama terbaru <span aria-hidden="true">→</span></a></p></div>''', stick=True)),
    nexts([('manajemen-hijra', 'Manajemen', 'Orang-orang di balik Hijra Bank'), ('career', 'Karier', 'Tumbuh bersama tim kami')], ('Kenali', 'kami lebih dekat.')),
    download()], )

# ================================================================ Manajemen
team = [('Dewan Pengawas', 'Syariah.', 'Pengawas dan penasihat Hijra agar selalu selaras dengan prinsip syariah.', [
    ('bahruddin', 'Drs. H. Bahruddin Moyensyah, M.M.', 'Ketua Dewan Pengawas Syariah', 'Meraih gelar Master of Management dari STIE IPWI Jakarta pada 1999. Sebelumnya lulus dari Fakultas Ushuluddin/Dakwah UIN Syarif Hidayatullah Jakarta pada 1988 dan Fakultas Ushuluddin Universitas Islam Syekh Yusuf pada 1984.'),
    ('samsi', 'Dr. Samsi, S.H.I., M.A.', 'Anggota Dewan Pengawas Syariah', 'Meraih gelar doktor dari Fakultas Tafsir Institut PTIQ Jakarta pada 2022, gelar master dari Fakultas Syariah Institut Ilmu Al-Quran pada 2013, dan lulus dari Fakultas Syariah STAI Darunnajah Jakarta pada 2002. Bersertifikasi Dewan Pengawas Syariah sejak 2019.')]),
    ('Dewan', 'Komisaris.', 'Para pengawas kinerja dan manajemen Hijra.', [
    ('dima', 'Dima Audra Djani', 'Komisaris Utama', 'Memiliki gelar Sarjana Manajemen Bisnis bidang Keuangan dan Kewirausahaan dari Universitas RMIT (2009) dan MBA dari INSEAD (2018). Sebelumnya memegang berbagai posisi Corporate Investment Banking di Citigroup dan Societe Generale, dengan jabatan terakhir VP di Societe Generale.'),
    ('nuri', 'Nuri Wulandari', 'Komisaris Independen', 'Memiliki gelar Doktor Ilmu Manajemen dari Universitas Indonesia dan Master of Science bidang Marketing dari University of Birmingham, Inggris. Memegang posisi sebagai Komisaris BPR sejak 2008.')]),
    ('', 'Direksi.', 'Para direksi yang berwenang untuk pengelolaan dan berbagai kebijakan di Hijra.', [
    ('nizar', 'Mochamad Nizar Mustaqim', 'Direktur Utama', 'Sarjana Ekonomi dari Universitas Padjadjaran (2012) dan Magister Manajemen dari STIE Ekuitas (2023). Berpengalaman lebih dari 12 tahun di perbankan syariah, fintech, dan pengembangan ekosistem bisnis. Sebelumnya Head of Strategy and Development di Hijra Bank, VP of Feed and Fund di eFishery, Head of Product dan Head of Operations di ALAMI Sharia, serta berkarier di Bank Muamalat.')])]
page('manajemen-hijra', 'Manajemen', 'Dewan Pengawas Syariah, Dewan Komisaris, dan Direksi Hijra Bank.', [
    hero_type(copy('Orang-orang yang <em>menjaga amanahmu.</em>', 'Kenali Dewan Pengawas Syariah, Dewan Komisaris, dan Direksi Hijra Bank.', '', None, '')),
    sec(''.join('<div class="grp">' + duo(h2(a or b, b if a else '', cls='h2--s') + f'<p class="lead">{p}</p>', '<div class="pp">' + ''.join(
        f'<article class="rv"><img src="../halaman/assets/tim/{i}.webp" alt="{n}" width="300" height="250" loading="lazy"><div><h3>{n}</h3><p class="pp__r">{r}</p><p class="pp__b">{x}</p></div></article>' for i, n, r, x in L) + '</div>', stick=True).replace('class="duo"', 'class="duo duo--pp"') + '</div>' for a, b, p, L in team)),
    nexts([('visi-misi', 'Visi &amp; Misi', 'Arah dan perjalanan Hijra Bank'), ('career', 'Karier', 'Tumbuh bersama tim kami')], ('Kenali', 'kami lebih dekat.')),
    download()], )

# ================================================================ Karier (halaman aslinya berbahasa Inggris)
val = [('Sharia First', 'Sharia principles are our ultimate guide to balance work and worship.'), ('Bold Mission', 'Growing business and doing syi’ar, one step at a time, for a more prosperous society.'),
       ('Receptive to Feedback', 'Constructive feedback is exceedingly appreciated to boost our development.'), ('Best Ideas Win', 'A strong desire to invent brilliant ideas and take data-driven decisions.'),
       ('Customer Obsessed', 'Focusing on customers’ needs, releasing rapid solutions, and prioritizing their satisfaction.'), ('Think and Act like Owners', 'Thinking and behaving like owners who are accountable for every decision and action.'),
       ('Strive for Excellence', 'Being detail-oriented, embracing continuous learning, and raising the bar every day.')]
quo = [('zikri', 'Ahmad Zikri', 'Product Design Lead', 'The most comfortable workplace for me in the whole of my 9-year career. Not only do I find fulfillment for my material needs, I also feel my spiritual values have been fulfilled as well.'),
       ('daud', 'Daud Abdilah Zubaidi', 'Senior Front End Engineer', 'Aside from a very comfortable working culture, I also have a chance to develop myself. Not just as a better programmer, but also as the best Muslim I could be.'),
       ('deddy', 'Deddy Pamudji', 'Senior Core Banking Engineer', 'There is a great camaraderie among the employees that I could strongly sense. The management always appreciates every achievement and milestone completed by team members.'),
       ('suci', 'Suci Nurul Insani', 'Senior Program Manager', 'I learned a lot about what is allowed or not allowed in Islamic sharia principles. The vision and mission, which emphasizes making a positive impact on others, makes me more motivated to provide the best quality in my work.')]
page('career', 'Karier', 'Join the movement. Seven core values, benefits, and stories from the people of Hijra Bank.', [
    hero_type(copy('Do meaningful work. <em>Join the movement.</em>', 'Build sharia banking that people enjoy using, with a team that balances work and worship.', btn('See our values', '#values'), ('Meet the team', '#team'), ''), dark=True),
    sec(h2('Seven core values,', 'lived every day.') + '<div class="vl">' + ''.join(f'<article class="rv"><img src="../halaman/assets/karier/nilai-{n}.webp" alt="" loading="lazy"><div><h3>{t}</h3><p>{p}</p></div></article>' for n, (t, p) in enumerate(val, 1)) + '</div>', id='values'),
    sec(h2('Benefits', 'that matter.') + '<div class="kc kc--2">' + ''.join(f'<article class="kc__i rv" style="background:#fff;color:inherit"><img src="../halaman/assets/karier/{i}.webp" alt="" loading="lazy"><div><h3>{t}</h3><p style="color:#33464d">{p}</p></div></article>' for i, t, p in [
        ('remote', 'Grow everywhere', 'Remote working, forever. Be it from your home, café, or even Maldives, well, it doesn’t matter.'), ('sehat', 'Health insurance', 'A private insurance to cover up your medical needs.')]) + '</div>', 'sec--sky'),
    sec(h2('In their', 'own words.') + '<div data-tabs><div class="tabs" role="tablist" aria-label="Team stories" style="margin-top:32px">' + ''.join(f'<button role="tab" type="button" id="q-{i}" aria-controls="qp-{i}">{n}</button>' for i, n, _, _ in quo) + '</div><div class="qt">'
        + ''.join(f'<blockquote data-panel role="tabpanel" id="qp-{i}" aria-labelledby="q-{i}"><img src="../halaman/assets/karier/{i}.webp" alt="" width="320" height="320" loading="lazy"><div><p>“{t}”</p><footer><b>{n}</b>{r}</footer></div></blockquote>' for i, n, r, t in quo) + '</div></div>', id='team'),
    contact('Ready to be', 'your best version?', 'Questions about working at Hijra Bank? Call us or reach out on social media.', en=True)], lang='en', nav='nav')

# ================================================================ Pusat Bantuan
umum = ('Tentang Hijra Bank', [
    ('Apa itu Hijra?', 'Hijra adalah nama entitas perbankan syariah digital dari ALAMI Group, yang berasal dari bank syariah yang diakuisisi oleh ALAMI Group dan bertransformasi menjadi bank digital.'),
    ('Kenapa namanya Hijra?', 'Nama Hijra dipilih sebagai cerminan semangat hijrah finansial yang diinisiasi oleh ALAMI Group.'),
    ('Akad apa yang dipakai di Hijra Bank?', 'Rekening tabungan Hijra Bank menggunakan akad wadiah yad dhamanah. Penerima titipan (bank) bisa memanfaatkan titipan tersebut dengan seizin nasabah, dan harus mengembalikannya kapan pun diminta.'),
    ('Kenapa saya harus memasang aplikasi Hijra?', 'Dengan Hijra, kebutuhan transaksi finansialmu terpenuhi lewat teknologi yang aman, nyaman, dan memudahkan. Kamu juga menjadi bagian dari misi untuk memajukan ekonomi Indonesia menuju keberkahan.'),
    ('Apakah Hijra sudah berizin dari OJK, Bank Indonesia, dan DSN MUI?', 'Ya, Hijra sudah terdaftar di OJK, Bank Indonesia, serta DSN MUI.')])
cats = [('umum',) + umum] + [(k,) + FAQS[k] for k in ['hijra-for-business', 'qris-soundbox', 'deposito', 'cwld', 'hria', 'pembiayaan-pemilikan-rumah', 'pembiayaan-modal-kerja', 'pembiayaan-investasi', 'pembiayaan-anjak-piutang']]
LUP = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/></svg>'
total = sum(len(c[2]) for c in cats)
page('faq', 'Pusat Bantuan', 'Cari jawaban seputar rekening, deposito, pembiayaan, dan rekening bisnis Hijra Bank.', [
    f'''    <section class="hx hx--type hx--sky"><div class="hx__in"><div class="hx__copy"><h1 class="hero__t">Ada yang bisa <em>kami bantu?</em></h1>
      <form class="sr" role="search"><label class="sr-only" for="faq-q">Cari pertanyaan</label>{LUP}<input id="faq-q" data-faq-q type="search" placeholder="Cari, misalnya “nisbah”" autocomplete="off"></form>
      <p class="hero__legal" data-faq-live aria-live="polite" style="min-height:22px"></p></div></div></section>''',
    sec('<div class="hp"><nav class="hp__nav" aria-label="Topik bantuan">' + ''.join(f'<a href="#{i}">{t}<small>{len(q)}</small></a>' for i, t, q in cats) + '</nav><div data-faq>'
        + ''.join(f'<section id="{i}"><h2 class="sub" style="font-size:clamp(26px,2.4vw,36px)">{t}</h2>{faq(q, "f-" + i)}</section>' for i, t, q in cats)
        + '<p class="hp__0" data-faq-none hidden>Belum ada jawaban yang cocok. Coba kata lain, atau <a href="tel:1500317">telepon 1500317</a>.</p></div></div>'),
    contact('Masih perlu', 'bantuan?', 'Sahabat Hijra siap membantu lewat telepon, live chat, atau langsung di kantor.')], )

# ================================================================ Whistleblowing
wb = [('Fraud', 'Tindakan penyimpangan atau pembiaran yang sengaja dilakukan untuk mengelabui, menipu, atau memanipulasi perusahaan, nasabah, atau pihak lain, yang terjadi di lingkungan perusahaan dan/atau menggunakan sarana perusahaan, sehingga menimbulkan kerugian dan/atau pelakunya memperoleh keuntungan keuangan secara langsung maupun tidak langsung.', ['Kecurangan', 'Penipuan', 'Penggelapan aset', 'Pembocoran informasi', 'Tindak pidana perbankan (tipibank)']),
      ('Kode etik', 'Tindakan yang tidak sesuai dengan budaya perusahaan, yang dirumuskan dari nilai-nilai positif insan perusahaan sebagai acuan dalam mengambil keputusan dan bertindak.', []),
      ('Benturan kepentingan', 'Tindakan yang menyebabkan seseorang, dalam menjalankan tugasnya, mempunyai kepentingan di luar kepentingan dinas, baik pribadi, keluarga, maupun pihak lain, sehingga dimungkinkan kehilangan objektivitas dalam mengambil keputusan dan kebijakan.', []),
      ('Pelanggaran hukum', 'Tindakan yang melanggar hukum yang berlaku di Indonesia.', []),
      ('Penyuapan &amp; gratifikasi', 'Tindakan menawarkan, menjanjikan, memberikan, menerima, atau meminta keuntungan yang tidak semestinya dari nilai apa pun.', [])]
LIVE = 'https://hijra.id/whistleblowing-system/#form-report'
form = f'''<form class="fm" data-form novalidate autocomplete="off">
  <ol class="fm__st"><li>Pelapor</li><li>Pihak terlapor</li><li>Kejadian</li></ol>
  <fieldset><legend class="sub">Identitas pelapor</legend>
    <label class="all">Nama<input name="n" required></label><label>Nomor telepon<input name="t" type="tel" inputmode="tel" required></label><label>Email<input name="e" type="email" required></label></fieldset>
  <fieldset hidden><legend class="sub">Identitas pihak yang dilaporkan</legend>
    <label>Nama terlapor<input name="nt" required></label><label>Status terlapor<select name="s" required><option value="">Pilih status</option><option>Karyawan</option><option>Nasabah</option><option>Vendor</option><option>Lainnya</option></select></label></fieldset>
  <fieldset hidden><legend class="sub">Detail kejadian</legend>
    <label>Waktu awal<input name="w1" type="date" required></label><label>Waktu akhir<input name="w2" type="date"></label><label class="all">Lokasi kejadian<input name="l" required></label>
    <label class="all">Kronologi kejadian<textarea name="k" required></textarea></label><label class="all">Nominal terkait <small>Opsional, contoh: 1000000</small><input name="r" inputmode="numeric"></label>
    <label class="all">File pendukung <small>Opsional. Foto .jpg atau .png maksimal 20 MB, rekaman suara maksimal 2 menit, video maksimal 20 MB</small><input name="f" type="file" accept="image/*,audio/*,video/*"></label>
    <span class="all"><label class="ck"><input type="checkbox" name="c">Saya bersedia dihubungi oleh PIC Anti Fraud jika diperlukan informasi lebih lanjut</label></span></fieldset>
  <div class="fm__b"><button class="btn btn--line" type="button" data-prev hidden>Kembali</button><button class="btn btn--ink" type="submit" data-next>Selanjutnya</button></div>
</form>
<div class="fm fm__ok" data-form-ok tabindex="-1" hidden><h3 class="sub">Ini masih pratinjau desain</h3><p style="margin-top:12px">Isian tadi tidak dikirim dan tidak disimpan. Untuk laporan sungguhan, gunakan <a href="{LIVE}" target="_blank" rel="noopener">formulir resmi di hijra.id</a>.</p></div>
<p class="note">Pratinjau desain: formulir ini belum terhubung. Laporan resmi masih lewat <a href="{LIVE}" target="_blank" rel="noopener" style="text-decoration:underline">hijra.id</a>.</p>'''
page('whistleblowing-system', 'Whistleblowing System', 'Laporkan dugaan fraud, pelanggaran kode etik, atau benturan kepentingan. Identitas pelapor dirahasiakan.', [
    hero_type(copy('Lihat yang salah? <em>Sampaikan.</em>', 'Laporkan dugaan kecurangan, pelanggaran kode etik, maupun benturan kepentingan oleh pihak internal maupun eksternal. Identitasmu dirahasiakan dan dijamin oleh Hijra Bank.',
                   btn('Buat Laporan', '#form-report'), ('Apa saja yang bisa dilaporkan', '#jenis'), ''), dark=True),
    sec(duo(h2('Komitmen', 'Hijra.'), '<div class="prose rv"><p>Hijra berkomitmen membangun lingkungan bisnis yang berintegritas dan bersih, sehingga layanan yang kami berikan tepercaya.</p><p>Whistleblowing System (WBS) memberimu kesempatan untuk melaporkan dugaan pelanggaran yang merugikan perusahaan.</p></div>')),
    sec(h2('Lima jenis', 'pelanggaran.') + '<div class="wt" data-tabs><div class="tabs" role="tablist" aria-label="Jenis pelanggaran" style="margin-bottom:20px">' + ''.join(f'<button role="tab" type="button" id="w-{n}" aria-controls="wp-{n}">{t}</button>' for n, (t, _, _) in enumerate(wb)) + '</div>'
        + ''.join(f'<div data-panel role="tabpanel" id="wp-{n}" aria-labelledby="w-{n}"><h3 class="sub">{t}</h3><p>{p}</p>{"<ul>" + "".join(f"<li>{x}</li>" for x in l) + "</ul>" if l else ""}</div>' for n, (t, p, l) in enumerate(wb)) + '</div>', 'sec--sky', 'jenis'),
    sec(h2('Siapkan jawabannya', 'sebelum melapor.') + '<ul class="ask rv">' + ''.join(f'<li><b>{a}</b>{b}</li>' for a, b in [('Apa', 'Tindakan atau indikasi perbuatan yang diketahui'), ('Di mana', 'Tempat tindakan itu terjadi'), ('Kapan', 'Waktu tindakan tersebut dilakukan'), ('Siapa', 'Pihak-pihak yang terlibat'), ('Bagaimana', 'Cara tindakan tersebut dilakukan')]) + '</ul>'),
    sec(duo(h2('Buat', 'laporan.') + '<p class="lead">Identitas pelapor akan dirahasiakan dan dijamin oleh Hijra Bank.</p>', form, stick=True), 'sec--tight', 'form-report')], nav='nav')

# ================================================================ Blog
posts = json.loads((Path(__file__).parent / 'blog.json').read_text())
CAT = {45: ('lifestyle', 'Lifestyle'), 66: ('produk', 'Produk'), 56: ('ekonomi-syariah', 'Ekonomi Syariah'), 3: ('kajian', 'Kajian'), 28: ('promo', 'Promo'), 62: ('bisnis', 'Bisnis')}
ART = next(p for p in posts if p['slug'].startswith('deposito-online-10'))  # artikel utama di halaman Blog
CEK = next(p for p in posts if p['slug'].startswith('checklist-keuangan'))
BARU = (ART, CEK)  # sudah di-redesign; artikel lain masih membuka hijra.id


def apath(p):
    return 'blog/articles/' + p['slug']


def first(p):
    return next((CAT[c] for c in CAT if c in p['cat']), ('', 'Artikel'))


def href(p, base='../'):
    return f'href="{base}{apath(p)}/"' if p in BARU else f'href="{p["link"]}" target="_blank" rel="noopener"'


def card(p, lv='h3'):
    return f'''<article data-cats="{' '.join(CAT[c][0] for c in p['cat'] if c in CAT)}"><a {href(p)}><span class="bl__im"><img src="../halaman/assets/blog/{p['img']}" alt="" loading="lazy"></span><p class="mt"><b>{first(p)[1]}</b><span>{tgl(p['date'])}</span></p><{lv}>{p['title']}</{lv}></a></article>'''


used = [c for c in CAT if any(c in p['cat'] for p in posts)]
page('blog', 'Blog', 'Artikel, kajian, dan kabar terbaru dari Hijra Bank untuk keuangan yang lebih tertata.', [
    '    <div class="rd rd--p" aria-hidden="true"></div>',
    sec(f'''<h1 class="h2">Bacaan untuk <em>hidup yang lebih tertata.</em></h1>
      <div class="bl1"><a {href(ART)} tabindex="-1" aria-hidden="true"><img src="../halaman/assets/blog/{ART['img']}" alt="" width="1443" height="1090" fetchpriority="high"></a><a {href(ART)}><p class="mt"><b>Artikel utama</b><span>{tgl(ART['date'])}</span></p><h2>{ART['title']}</h2><p>{ART['ex']}</p><span class="more">Baca artikel <span aria-hidden="true">→</span></span></a></div>''').replace('class="sec "', 'class="sec" style="padding-top:calc(var(--nav) + clamp(40px,5vw,76px));padding-bottom:clamp(40px,5vw,72px)"'),
    sec(f'''<h2 class="sr-only">Semua artikel</h2><div class="bar"><div class="tabs" data-blog-cats><button type="button" data-cat="" aria-pressed="true">Semua</button>{''.join(f'<button type="button" data-cat="{CAT[c][0]}" aria-pressed="false">{CAT[c][1]}</button>' for c in used)}</div>
      <div class="sr"><label class="sr-only" for="bq">Cari artikel</label>{LUP}<input id="bq" data-blog-q type="search" placeholder="Cari artikel" autocomplete="off"></div></div>
      <div class="bl" data-blog>{''.join(card(p) for p in posts if p is not ART)}</div><p class="bl__0" data-blog-none hidden>Belum ada artikel yang cocok. Coba kata atau kategori lain.</p>
      <div class="bl__more"><button class="btn btn--ink" type="button" data-blog-more>Muat lebih banyak</button><a class="hero__more" href="https://hijra.id/articles/" target="_blank" rel="noopener">Arsip lengkap di hijra.id</a></div>''', 'sec--tight'),
    download('Tertata mulai', 'dari ponselmu.')], nav='nav solid nav--baca')

# ---------------------------------------------------------------- artikel yang sudah di-redesign
A = json.loads((Path(__file__).parent / 'artikel.json').read_text())


def artikel(p, body, toc, kat, alt, rel, unduh):
    url = p['link']
    menit = round(len(re.sub('<[^>]+>', ' ', body).split()) / 200)
    li = ''.join(f'<li><a href="#{i}">{t}</a></li>' for i, t in toc)
    PAGES[apath(p)] = shell('blog', p['title'], p['ex'], f'''    <div class="rd" aria-hidden="true"></div>
    <article>
      <header class="ar__h"><div class="w">
        <nav class="ar__b" aria-label="Remah roti"><a href="../blog/">Blog</a><span aria-hidden="true">/</span><a href="../blog/?kategori={kat[0]}">{kat[1]}</a></nav>
        <h1>{p['title']}</h1>
        <p class="mt"><span>Hijra Bank</span><span>{tgl(p['date'])}</span><span>{menit} menit baca</span></p>
        <img class="ar__c" src="../halaman/assets/blog/{p['img']}" alt="{alt}" width="1443" height="1090" fetchpriority="high">
      </div></header>
      <div class="w ar">
        <nav class="ar__toc" aria-label="Isi artikel"><h2>Isi artikel</h2><ol>{li}</ol></nav>
        <div class="ar__m" data-article>{body}
          <p class="ar__sh">Bagikan <a href="https://wa.me/?text={url}" target="_blank" rel="noopener">WhatsApp</a><a href="https://www.facebook.com/sharer/sharer.php?u={url}" target="_blank" rel="noopener">Facebook</a><button type="button" data-copy="{url}">Salin tautan</button></p>
        </div>
      </div>
    </article>

{sec(h2('Bacaan', 'berikutnya.', cls='h2--s') + '<div class="bl" style="margin-top:36px">' + ''.join(card(x) for x in rel) + '</div>', 'sec--pale')}

{download(*unduh)}''', nav='nav solid nav--baca', R='../../../', cur='__')


artikel(CEK, A['body'], A['toc'], CAT[45], 'Perempuan muda berhijab mencatat anggaran di meja, pasangannya mengecek ponsel',
        [p for p in posts if p is not CEK and 45 in p['cat'] and 28 not in p['cat']][:3],
        ('Pisahkan uangmu', 'dengan Hijra Box.', 'Kebutuhan, tagihan, dana darurat, dan target. Masing-masing punya tempatnya di satu aplikasi.'))
artikel(ART, artikel_deposito.BODY, artikel_deposito.TOC, CAT[28], 'Poster Deposito Spesial Hijra Bank, bagi hasil setara sampai dengan 10% p.a., dengan keluarga muda di ruang tamu',
        [p for p in posts if p['slug'].startswith(('simulasi-deposito', 'merdeka-maximalkan-dana-spesial-kemerdekaan-depobox-max-9-p-a', 'simpan-dana'))][:3],
        ('Rencana keluargamu', 'mulai dari sini.', 'Buka rekening dan tempatkan deposito langsung dari aplikasi.'))
