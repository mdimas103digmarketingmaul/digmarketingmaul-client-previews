"""Laporan & Tata Kelola, Ringkasan Informasi Produk, Pengaduan Nasabah, Hubungi Kami.
Sumber (dibaca 17 Des 2026): hijra.id/publikasi-bprs, /laporan-tahunan-bprs, /laporan-keberlanjutan, /tata-kelola-perusahaan,
/piagam-internal-audit, /aduan-nasabah, /laporan-pengaduan-nasabah. Ukuran file dibaca dari server, bukan dari tabel lama.
Hubungi Kami tidak punya halaman asal; isinya kontak resmi dari /aduan-nasabah, /faq dan footer.
Laporan baru: tambahkan satu baris di paling atas daftarnya."""
import json
from layanan import *

UP = 'https://hijra.id/wp-content/uploads/'
MAP = 'https://www.google.com/maps/search/?api=1&query=Hijra+Bank+Ruko+Pondok+Indah+Plaza+1+Jl.+Metro+Duta+Sektor+II+Blok+UA+No.+7-8+Jakarta+Selatan'
UND = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 4v11M7 10.500l5 5 5-5M5 20h14"/></svg>'


def files(items, baru=True):
    """items: (judul, keterangan, url, ukuran)"""
    return '<ul class="dok rv">' + ''.join(
        f'<li><a href="{u}" target="_blank" rel="noopener"><span class="dok__t"><b>{t}{"<em>Terbaru</em>" if baru and not n else ""}</b>{f"<small>{k}</small>" if k else ""}</span><span class="dok__s">PDF, {z}</span><span class="dok__i">{UND}</span></a></li>'
        for n, (t, k, u, z) in enumerate(items)) + '</ul>'


def shelf(groups, label):
    """groups: (id, judul, pengantar, isi html, jumlah)"""
    return sec(f'<div class="hp hp--fl"><nav class="hp__nav" aria-label="{label}">' + ''.join(f'<a href="#{i}">{t}<small>{n}</small></a>' for i, t, _, _, n in groups) + '</nav><div>'
               + ''.join(f'<section id="{i}"><h2 class="h2 h2--s">{t}</h2><p class="lead">{p}</p>{b}</section>' for i, t, p, b, _ in groups) + '</div></div>')


# ================================================================ Laporan & Tata Kelola
KEU = [('Triwulan III 2026', '', '2026/10/Laporan-Keuangan-Publikasi-BPRS-Hijra-Alami-Triwulan-III-2026.pdf', '801 KB'),
       ('Triwulan II 2026', '', '2026/07/Laporan-Keuangan-Publikasi-BPRS-Hijra-Alami-Triwulan-II-2026.pdf', '801 KB'),
       ('Triwulan I 2026', '', '2026/05/Laporan-Keuangan-Publikasi-BPRS-Hijra-Alami-Triwulan-I-2026.pdf', '801 KB'),
       ('Triwulan IV 2025', '', '2026/05/Laporan-Keuangan-Publikasi-BPRS-Hijra-Alami-Triwulan-IV-2025.pdf', '801 KB'),
       ('Triwulan III 2025', '', '2025/10/Laporan-Keuangan-Publikasi-BPRS-Hijra-Alami-Triwulan-III-2025.pdf', '750 KB'),
       ('Triwulan II 2025', '', '2025/05/laporan-keuangan-publikasi-bprs-hijra-alami-triwulan-II-2025.pdf', '704 KB'),
       ('Triwulan I 2025', '', '2025/05/laporan-keuangan-publikasi-bprs-hijra-alami-triwulan-I-2025.pdf', '788 KB'),
       ('Triwulan IV 2024', '', '2025/05/laporan-keuangan-publikasi-bprs-hijra-alami-triwulan-IV-2024.pdf', '877 KB')]
THN = [('Laporan Tahunan 2025', '', '2026/05/Laporan-Tahunan-Annual-Report-PT-BPRS-Hijra-Alami-2025.pdf', '10,5 MB'),
       ('Laporan Tahunan 2024', '', '2025/05/laporan-tahunan-annual-report-bprs-hijra-alami-tahun-2024.pdf', '18,8 MB')]
KBL = [('Laporan Keberlanjutan 2025', '', '2026/05/Laporan-Keberlanjutan-Sustainability-Report-Hijra-Bank-2025.pdf', '8,7 MB'),
       ('Laporan Keberlanjutan 2024', '', '2025/04/laporan-keberlanjutan-hijra-bank-2024.pdf', '22,9 MB')]
TKL = [('Laporan Tata Kelola 2025', '', '2026/05/Laporan-Tata-Kelola-PT-BPRS-Hijra-Alami-2025.pdf', '4 MB'),
       ('Laporan Tata Kelola 2024', '', '2025/05/laporan-tahunan-pelaksanaan-tata-kelola-bprs-hijra-alami-2024.pdf', '865 KB'),
       ('Laporan Tata Kelola 2023', '', '2024/02/laporan-tahunan-pelaksanaan-tata-kelola-bprs-hijra-alami-2023.pdf', '634 KB'),
       ('Laporan Tata Kelola 2022', '', '2023/01/c8154891-laporan-tahunan-pelaksanaan-tata-kelola-bprs-hijra-alami-2022_signed.pdf', '6,7 MB')]
AUD = [('Piagam Internal Audit Hijra Bank', '', '2026/03/001_PIAGAM-INTERNAL-AUDIT-HIJRA-BANK_X_2025-Piagam-Internal-Audit.pdf', '910 KB')]
up = lambda L: [(a, b, UP + c, d) for a, b, c, d in L]
page('laporan-tata-kelola', 'Laporan & Tata Kelola', 'Laporan keuangan publikasi, laporan tahunan, laporan keberlanjutan, laporan tata kelola, dan Piagam Internal Audit Hijra Bank.', [
    hero_type(copy('Laporan kami, <em>terbuka untukmu.</em>', 'Baca dan unduh laporan PT BPRS Hijra Alami, dari kondisi keuangan sampai pelaksanaan tata kelola.', '', None, '')),
    shelf([
        ('keuangan', 'Laporan keuangan', 'Laporan Keuangan Publikasi, terbit setiap triwulan.', files(up(KEU)), len(KEU)),
        ('tahunan', 'Laporan tahunan', 'Pencapaian, inovasi, dan kondisi keuangan Hijra Bank selama satu tahun penuh.', files(up(THN)), len(THN)),
        ('keberlanjutan', 'Laporan keberlanjutan', 'Kinerja ekonomi, sosial, dan lingkungan Hijra Bank, beserta strategi dan tata kelola keberlanjutannya.', files(up(KBL)), len(KBL)),
        ('tata-kelola', 'Laporan tata kelola', 'Pelaksanaan tata kelola perusahaan, disampaikan secara akurat, transparan, dan sesuai prinsip syariah.', files(up(TKL)), len(TKL)),
        ('audit', 'Piagam Internal Audit', 'Audit internal memberi penilaian yang independen dan objektif atas manajemen risiko, pengendalian, dan tata kelola. Piagam ini menegaskan independensinya dan mengatur pelaporannya kepada Direktur Utama, Dewan Komisaris, Dewan Pengawas Syariah, atau regulator.', files(up(AUD), False), 1),
    ], 'Jenis laporan'),
    nexts([('aduan-nasabah/#laporan', 'Penanganan pengaduan', 'Jumlah dan status pengaduan per tahun'), ('manajemen-hijra', 'Manajemen', 'Dewan Pengawas Syariah, Komisaris, dan Direksi'), ('whistleblowing-system', 'Whistleblowing System', 'Laporkan dugaan pelanggaran')], ('Lihat', 'juga.')),
    ])

# ================================================================ Ringkasan Informasi Produk
r = lambda t, v, u, z, s: (t, v, RIP + u, z, s)
APP = [r('Aplikasi Hijra', 'Versi 28 Mei 2024', 'mobile/hijra-mobile-28-05-2024.pdf', '139 KB', 'mulai-hijra'),
       r('Tabungan Hijra', 'Versi 28 Mei 2024', 'account/hijra-account-28-05-2024.pdf', '307 KB', 'tabungan'),
       r('QRIS', 'Versi 9 Oktober 2024', 'qris/hijra-qris-riplay-2024-10-09.pdf', '2,5 MB', 'qris'),
       r('Isi Ulang &amp; Tagihan', 'Versi 28 Mei 2024', 'payment/hijra-payment-28-05-2024.pdf', '113 KB', 'ppob'),
       r('Tarik Tunai Tanpa Kartu', '', 'cardlesswithdrawal/HijraCardlessWithdrawal-RingkasanInformasiProdukdanLayananRIPLAY-BPRSHijraALAMI.pdf', '179 KB', 'cardless-withdrawal')]
DEP = [r('Deposito', 'Versi 28 Mei 2024', 'deposit/hijra-general-deposit-28-05-2024.pdf', '207 KB', 'deposito'),
       r('Deposito Wakaf (CWLD)', 'Versi 28 Mei 2024', 'deposit/hijra-cash-waqf-linked-deposit-28-05-2024.pdf', '298 KB', 'cwld'),
       r('Investment Account (HRIA)', 'Versi 13 September 2024', 'hria/hijra-restricted-investment-account-riplay-umum-13-09-2024.pdf', '129 KB', 'hria')]
PMB = [r('Pembiayaan Modal Kerja', 'Versi 28 Mei 2024', 'financing/hijra-working-capital-financing-28-05-2024.pdf', '143 KB', 'pembiayaan-modal-kerja'),
       r('Pembiayaan Investasi', 'Versi 28 Mei 2024', 'financing/hijra-term-financing-28-05-2024.pdf', '141 KB', 'pembiayaan-investasi'),
       r('Pembiayaan Anjak Piutang', 'Versi 28 Mei 2024', 'financing/hijra-invoice-financing-28-05-2024.pdf', '134 KB', 'pembiayaan-anjak-piutang'),
       r('Hijra Home Financing', 'Versi 28 Mei 2024', 'financing/hijra-home-financing-28-05-2024.pdf', '151 KB', 'pembiayaan-pemilikan-rumah')]


def rip_files(L):
    s = files([x[:4] for x in L], False)
    for x in L:
        a = s.index(f'href="{x[2]}"')
        b = s.index('</a></li>', a) + 4
        s = s[:b] + f'<a class="dok__p" href="../{x[4]}/">Lihat layanan<span class="sr-only"> {x[0]}</span></a>' + s[b:]
    return s.replace('class="dok rv"', 'class="dok dok--p rv"')


page('ringkasan-informasi', 'Ringkasan Informasi Produk', 'Ringkasan Informasi Produk dan Layanan (RIPLAY) untuk semua produk Hijra Bank: rekening, deposito, investasi, dan pembiayaan.', [
    hero_type(copy('Pahami dulu, <em>baru pilih.</em>', 'Ringkasan Informasi Produk dan Layanan (RIPLAY) menjelaskan manfaat, biaya, risiko, dan ketentuan tiap produk dari BPRS Hijra ALAMI.', '', None, '')),
    shelf([('rekening', 'Rekening &amp; pembayaran', 'Untuk menabung, membayar, dan bertransaksi setiap hari.', rip_files(APP), len(APP)),
           ('simpanan', 'Deposito &amp; investasi', 'Untuk dana yang ingin kamu kembangkan.', rip_files(DEP), len(DEP)),
           ('pembiayaan', 'Pembiayaan', 'Untuk kebutuhan usaha dan rumah.', rip_files(PMB), len(PMB))], 'Kelompok produk'),
    contact('Ada istilah', 'yang membingungkan?', 'Tanyakan sebelum memakai produknya. Sahabat Hijra siap menjelaskan.')])

# ================================================================ Pengaduan Nasabah
Y = json.loads((Path(__file__).parent / 'aduan.json').read_text())
n = lambda v: f'{v:,}'.replace(',', '.')
BERSIH = {'Layanan Digital (Digital Banking)': 'Layanan digital', 'Quick Response Code Indonesian Standard (QRIS)': 'QRIS', 'Sistem Pembayaran lainnya (PPOB)': 'Isi ulang dan tagihan (PPOB)'}
ringkas = [(BERSIH.get(p, p), re.sub(r'^[\d.]+ ', '', x[0]).replace('Lainnya: ', '').replace('/ ', '/').replace('Double Transfer', 'Double transfer'), x[1], x[2]) for p, L in Y['2025'] for x in L if x[1]]
ringkas = [(a, b.replace('/', '/<wbr>'), c, d) for a, b, c, d in ringkas]
ringkas.sort(key=lambda x: -x[2])
tot25 = sum(x[2] for x in ringkas)
kol = ['Selesai: sudah diberi tanggapan oleh Bank', 'Dalam proses: ditangani Bank', 'Dalam proses: sudah diberi tanggapan', 'Sengketa: LAPS SJK', 'Sengketa: pengadilan dan pihak lain']
penuh = '<div class="scr" tabindex="0" role="region" aria-label="Tabel lengkap pengaduan 2025"><table class="tf"><thead><tr><th scope="col">Kategori permasalahan</th><th scope="col">Jumlah</th>' + ''.join(f'<th scope="col">{k}</th>' for k in kol) + '</tr></thead>' + ''.join(
    f'<tbody><tr><th colspan="7" scope="rowgroup">{p}</th></tr>' + ''.join(f'<tr{" class=on" if x[1] else ""}><th scope="row">{x[0]}</th>' + ''.join(f'<td>{n(v)}</td>' for v in x[1:]) + '</tr>' for x in L) + '</tbody>' for p, L in Y['2025']) + '</table></div>'


def lap(y):
    if y == '2025':
        t = table(['Produk', 'Masalah', 'Jumlah', 'Selesai'], [(a, b, n(c), n(d)) for a, b, c, d in ringkas], hi=9, cap='Pengaduan nasabah 2025')
        t += f'<p class="note">Kategori lain tidak memiliki pengaduan.</p><div class="fq" style="margin-top:26px"><details><summary>Lihat tabel lengkap 2025</summary>{penuh}</details></div>'
        tot, sel = tot25, sum(x[3] for x in ringkas)
    else:
        t = table(['Jenis pengaduan', 'Jumlah', 'Selesai', 'Dalam proses', 'Tidak selesai'], [(a, n(j), n(s), n(p), n(x)) for a, s, p, x, j in Y[y]], hi=9, cap=f'Pengaduan nasabah {y}')
        tot, sel = sum(x[4] for x in Y[y]), sum(x[1] for x in Y[y])
    return f'<p class="lp__n"><b>{n(tot)}</b> pengaduan, <b>{n(sel)}</b> selesai ditangani</p>{t}'


mail = lambda a: f'<a href="mailto:{a}">{a}</a>'
luar = [('OJK', 'Otoritas Jasa Keuangan', 'Sampaikan ke OJK jika kamu tidak puas dengan penanganan Bank dan aduanmu memenuhi kriteria yang dapat ditangani OJK.', [
            ('Telepon', '<a href="tel:157">157</a>, Senin–Jumat, 08.00–17.00 WIB, kecuali hari libur'), ('Email', mail('konsumen@ojk.go.id')), ('Portal (APPK)', '<a href="https://kontak157.ojk.go.id/" target="_blank" rel="noopener">kontak157.ojk.go.id</a>'),
            ('Surat', 'Anggota Dewan Komisioner Otoritas Jasa Keuangan, Bidang Edukasi dan Perlindungan Konsumen, Menara Radius Prawiro Lantai 2, Komplek Perkantoran Bank Indonesia, Jl. MH. Thamrin No. 2, Jakarta Pusat 10350')],
         'Lampirkan saat mengirim surat resmi', ['Bukti sudah mengadu ke lembaga jasa keuangan terkait, dan/atau jawabannya', 'Identitas diri, atau surat kuasa jika diwakili', 'Deskripsi atau kronologi pengaduan', 'Dokumen pendukung'],
         'Dokumen yang diminta perlu dilengkapi paling lambat 10 hari kerja sejak pemberitahuan. Lewat dari itu pengaduan dianggap batal, kecuali dalam kondisi tertentu yang bisa diperpanjang hingga 10 hari kerja.'),
        ('LAPS SJK', 'Lembaga Alternatif Penyelesaian Sengketa Sektor Jasa Keuangan', 'LAPS SJK menyediakan mediasi dan arbitrase, sesuai Peraturan OJK Nomor 61/POJK.07/2020.', [
            ('Telepon', '<a href="tel:+62212527700">021-2527700</a>'), ('Email', mail('info@lapssjk.id')), ('Website', '<a href="https://lapssjk.id" target="_blank" rel="noopener">lapssjk.id</a>'),
            ('Alamat', 'Gedung Menara Karya Lt. 25 Unit G-H, Jl. HR Rasuna Said Blok X-5 Kav 1-2, Jakarta 12950')],
         'Syarat sebelum mengajukan', ['Sudah diupayakan dulu lewat musyawarah dan negosiasi dengan Bank', 'Sengketa bersifat keperdataan, serta tidak sedang diproses atau sudah diputus instansi lain yang berwenang'],
         'Sengketa di luar ketentuan tersebut memerlukan persetujuan OJK.')]
tabs = lambda pre, label, names: f'<div class="tabs" role="tablist" aria-label="{label}">' + ''.join(f'<button role="tab" type="button" id="{pre}-{i}" aria-controls="{pre}p-{i}">{t}</button>' for i, t in enumerate(names)) + '</div>'
SAL = [('Call Center', '<a href="tel:1500317">1500317</a>. Senin–Jumat, 08.00–17.00 WIB'), ('Live chat', 'Sahabat Hijra di aplikasi Hijra Bank. Senin–Jumat, 08.00–17.00 WIB'), ('Email', mail('halo@hijra.id')),
       ('Media sosial', '<a href="https://www.instagram.com/ikuthijra/" target="_blank" rel="noopener">Instagram @ikuthijra</a>, <a href="https://www.tiktok.com/@ikuthijra" target="_blank" rel="noopener">TikTok @ikuthijra</a>, <a href="https://www.threads.com/@ikuthijra" target="_blank" rel="noopener">Threads @ikuthijra</a>, <a href="https://www.facebook.com/HijraBankID/" target="_blank" rel="noopener">Facebook Hijra Bank</a> dan <a href="https://twitter.com/sahabathijra" target="_blank" rel="noopener">X @sahabathijra</a>'),
       ('Kantor', f'{ADDR}. Senin–Jumat, 09.00–15.00 WIB. <a href="{MAP}" target="_blank" rel="noopener">Buka peta</a>')]
page('aduan-nasabah', 'Pengaduan Nasabah', 'Cara menyampaikan pengaduan ke Hijra Bank, batas waktu penyelesaian, jalur OJK dan LAPS SJK, serta laporan penanganan pengaduan.', [
    hero_type(copy('Ada keluhan? <em>Sampaikan ke kami.</em>', 'Setiap aduan dicatat, diberi tanda terima, dan ditangani sampai ada jawabannya.', btn('Telepon 1500317', 'tel:1500317'), ('Saluran lainnya', '#saluran'), '')).replace('hx--type', 'hx--type hx--sky'),
    facts_row([('Aduan lisan', '5 hari kerja<small>Paling lama</small>'), ('Aduan tertulis', '10 hari kerja<small>Paling lama, sejak dokumen pendukung diterima</small>'), ('Jika perlu perpanjangan', '10 hari kerja<small>Tambahan, dengan pemberitahuan</small>')]),
    sec(h2('Dari aduan', 'sampai ada jawabannya.') + '''<ol class="cr cr--4 rv">
      <li><b>Langkah 1</b><h3>Sampaikan</h3><p>Kamu atau perwakilanmu menghubungi salah satu saluran resmi. Aduan langsung dicatat.</p></li>
      <li><b>Langkah 2</b><h3>Verifikasi</h3><p>Kami memeriksa identitasmu, dan meminta dokumen pendukung jika diperlukan.</p></li>
      <li><b>Langkah 3</b><h3>Penanganan</h3><p>Kamu menerima bukti tanda terima berisi jangka waktu penyelesaian. Unit terkait menangani aduanmu.</p></li>
      <li><b>Langkah 4</b><h3>Jawaban</h3><p>Kami yang menghubungimu untuk menyampaikan hasilnya. Belum puas? Kamu bisa menyanggah.</p></li></ol>'''),
    sec(duo(h2('Pilih', 'salurannya.'), rows(SAL), stick=True), 'sec--sky', 'saluran'),
    sec(duo(h2('Kapan bisa', 'lebih lama?') + '<p class="lead">Kami memberi tahu jika aduanmu membutuhkan waktu tambahan.</p>', faq([
        ('Perpanjangan hingga 10 hari kerja', '<p>Berlaku jika:</p>' + ul(['Kantor yang menerima pengaduan berbeda dengan tempat terjadinya masalah', 'Pengaduan memerlukan penelitian khusus terhadap data atau dokumen Bank', 'Ada hal lain di luar kendali Bank'])),
        ('Penyelesaian di luar jangka waktu tersebut', '<p>Dapat dilakukan jika penyelesaiannya memerlukan tindak lanjut pihak lain, dan tindak lanjut itu memengaruhi jangka waktu penyelesaian oleh Bank.</p>')], 'fw'), stick=True)),
    sec(h2('Belum puas', 'dengan hasilnya?') + '<p class="lead">Kamu bisa melanjutkan aduan ke lembaga di luar Bank.</p><div class="wt" data-tabs style="margin-top:34px">' + tabs('l', 'Lembaga', [x[0] for x in luar]).replace('class="tabs"', 'class="tabs" style="margin-bottom:20px"')
        + ''.join(f'<div data-panel role="tabpanel" id="lp-{i}" aria-labelledby="l-{i}"><h3 class="sub">{b}</h3><p>{p}</p>{rows(k)}<h4>{jd}</h4><ul>{"".join(f"<li>{x}</li>" for x in sy)}</ul><p class="wt__n">{ct}</p></div>' for i, (_, b, p, k, jd, sy, ct) in enumerate(luar)) + '</div>', 'sec--sky', 'ojk'),
    sec(h2('Laporan penanganan', 'pengaduan.') + '<p class="lead">Data pengaduan yang diterima PT BPRS Hijra Alami, dipublikasikan setiap tahun.</p><div data-tabs class="lp">' + tabs('y', 'Tahun laporan', list(Y))
        + ''.join(f'<div data-panel role="tabpanel" id="yp-{i}" aria-labelledby="y-{i}">{lap(y)}</div>' for i, y in enumerate(Y)) + '</div>', id='laporan'),
    nexts([('faq', 'Pusat Bantuan', 'Mungkin jawabannya sudah ada'), ('hubungi-kami', 'Hubungi Kami', 'Semua kontak resmi Hijra Bank'), ('whistleblowing-system', 'Whistleblowing System', 'Laporkan dugaan pelanggaran')], ('Butuh', 'yang lain?')),
    ])

# ================================================================ Hubungi Kami
IK = {'chat': '<path d="M4 5.500h16v11H11l-4.500 3.500v-3.500H4z"/><path d="M8.500 11h.01M12 11h.01M15.500 11h.01"/>', 'mail': '<path d="M3.500 6h17v12h-17z"/><path d="M4 6.500l8 6.500 8-6.500"/>', 'sos': '<rect x="4" y="4" width="16" height="16" rx="4.500"/><circle cx="12" cy="12" r="3.600"/><path d="M16.500 7.500h.01"/>'}
kk = lambda i, t, p, a: f'<article class="rv"><svg viewBox="0 0 24 24" aria-hidden="true">{IK[i]}</svg><h3>{t}</h3><p>{p}</p><p class="kk__a">{a}</p></article>'
page('hubungi-kami', 'Hubungi Kami', 'Kontak resmi Hijra Bank: Call Center 1500317, live chat Sahabat Hijra, email, media sosial, dan alamat kantor.', [
    '''    <section class="hx hx--type hx--dark"><div class="hx__in"><div class="hx__copy"><h1 class="hero__t">Ngobrol dengan <em>Sahabat Hijra.</em></h1>
      <p class="hero__lead">Telepon, chat, kirim email, atau datang langsung ke kantor kami.</p>
      <a class="ct__tel" href="tel:1500317" aria-label="Telepon Call Center 1500317">1500317</a><p class="ct__p" style="margin-top:10px">Call Center, Senin–Jumat, 08.00–17.00 WIB</p></div></div></section>''',
    sec(h2('Cara lain', 'menghubungi kami.') + '<div class="kk">'
        + kk('chat', 'Live chat', 'Chat Sahabat Hijra lewat aplikasi Hijra Bank. Senin–Jumat, 08.00–17.00 WIB.', '<a class="more" href="../mulai-hijra/#unduh">Unduh aplikasinya <span aria-hidden="true">→</span></a>')
        + kk('mail', 'Email', 'Untuk pertanyaan yang perlu penjelasan panjang atau lampiran dokumen.', '<a class="more" href="mailto:halo@hijra.id">halo@hijra.id <span aria-hidden="true">→</span></a>')
        + kk('sos', 'Media sosial', 'Ikuti kabar terbaru dan sapa kami di sana.', '<a class="more" href="https://www.instagram.com/ikuthijra/" target="_blank" rel="noopener">Instagram @ikuthijra <span aria-hidden="true">→</span></a><a class="more" href="https://www.tiktok.com/@ikuthijra" target="_blank" rel="noopener">TikTok @ikuthijra <span aria-hidden="true">→</span></a><a class="more" href="https://www.threads.com/@ikuthijra" target="_blank" rel="noopener">Threads @ikuthijra <span aria-hidden="true">→</span></a><a class="more" href="https://www.facebook.com/HijraBankID/" target="_blank" rel="noopener">Facebook Hijra Bank <span aria-hidden="true">→</span></a><a class="more" href="https://twitter.com/sahabathijra" target="_blank" rel="noopener">X @sahabathijra <span aria-hidden="true">→</span></a>') + '</div>'),
    sec(duo(h2('Datang', 'ke kantor.') + f'<p style="margin-top:30px">{btn("Buka di Google Maps", MAP, ext=True)}</p>', rows([('Alamat', 'Ruko Pondok Indah Plaza 1, Komplek Pertokoan Plaza Pondok Indah, Jl. Metro Duta Sektor II Blok UA No. 7-8, Pondok Indah, Kebayoran Lama, Jakarta Selatan 12310'), ('Jam buka', 'Senin–Jumat, 09.00–15.00 WIB, kecuali hari libur'), ('Merchant QRIS Soundbox', '<a href="https://wa.me/6285353729815" target="_blank" rel="noopener">WhatsApp 0853-5372-9815</a>, tim Funding Hijra Bank')])), 'sec--sky', 'kantor'),
    nexts([('faq', 'Pusat Bantuan', 'Cari jawaban tanpa menunggu'), ('aduan-nasabah', 'Pengaduan Nasabah', 'Sampaikan keluhan dan pantau batas waktunya'), ('whistleblowing-system', 'Whistleblowing System', 'Laporkan dugaan pelanggaran')], ('Mungkin', 'ini yang kamu cari.'), ''),
    ], nav='nav')
