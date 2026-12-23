"""Product pages. Text comes from the same page on hijra.id (read 16 Des 2026)."""
from lib import *

# real step photos (22 Dec 2026), Magnific page "Revisi 05", panels 04-06. Replaces the 3D art in step players.
def ph(k, alt, pos='50% 40%'):
    return ('../halaman/assets/foto/langkah-' + k + '.webp', alt, pos)


def fsteps(a, b, items, cls=''):
    """old-style step items (icon, title, text, ph(...)) -> steps_foto"""
    return steps_foto(a, b, [(t, p, *v) for (_, t, p, v) in items], cls)


P = '../home/assets/photo/'
F = '../halaman/assets/foto/'
PAGES, FAQS = {}, {}
TILES = [('tile-haji-v3', 'Haji &amp; Umrah', 'Rp16.250.000'), ('tile-rumah-v3', 'Rumah', 'Rp36.540.000'), ('tile-qurban-v3', 'Qurban', 'Rp2.100.000'),
         ('tile-darurat-v3', 'Dana Darurat', 'Rp9.400.000'), ('tile-sedekah-v3', 'Sedekah', 'Rp750.000')]


def tiles(n=5):
    return ''.join(f'<figure><img src="{P}{f}.webp" alt="" width="566" height="539"><figcaption>{t}<small>{n}</small></figcaption></figure>' for f, t, n in TILES[:n])


def page(slug, title, desc, blocks, **k):
    PAGES[slug] = shell(slug, title, desc, '\n\n'.join(blocks), **k)


# ================================================================ Aplikasi Hijra Bank
daftar = dev('<div class="ap"><div class="ap__h">Daftar Hijra Bank</div><div class="ap__n" style="margin-top:8cqw;font-size:8cqw">3 langkah mudah</div><div class="ap__l" style="margin-top:1cqw">Cuma 5 menit</div>'
             + '<div class="ap__s"><span><b>1</b>Buat akun</span><span><b>2</b>Unggah dokumen</span><span><b>3</b>Lengkapi data diri</span></div>' + '<div class="ap__b">Mulai Sekarang</div></div>', False, 'Layar pendaftaran Hijra Bank dengan tiga langkah')
page('mulai-hijra', 'Aplikasi Hijra Bank', 'Buka rekening, atur uang, bayar, dan beribadah lebih mudah dalam satu aplikasi Hijra Bank.', [
    hero_photo(P + 'scene-listrik-v4.webp', 'Pria muda tersenyum melihat ponselnya di ruang keluarga', copy(
        'Semua urusan bank, <em>selesai dari rumah.</em>', 'Buka rekening, atur uang, bayar tagihan, sampai cek waktu salat. Satu aplikasi yang menemani hijrahmu.',
        btn('Unduh Hijra Bank', '#unduh'), ('Lihat fiturnya', '#fitur')), op='62% 60%', iw='78%'),
    sec(h2('Lima alasan', 'betah di Hijra.') + f'''<div class="ap5">
      <article class="rv"><div class="ap5__tx"><h3>Pendaftaran cepat</h3><p>Pembuatan akun yang mudah, aman, cepat, dan sepenuhnya online.</p></div><div class="ap5__v">{daftar}</div></article>
      <article class="rv"><div class="ap5__tx"><h3>Atur uang pakai Hijra Box</h3><p>Bebas mengatur keuangan dengan lebih mudah sesuai kebutuhan.</p></div><div class="ap5__v"><div class="ap5__bx">{tiles(5)}<figure><img src="{P}tile-haji-v3.webp" alt="" width="566" height="539" style="visibility:hidden"></figure></div></div></article>
      <article class="rv"><div class="ap5__tx"><h3>Aktifkan dampakmu</h3><p>Tentukan program dukunganmu, kami yang salurkan donasinya.</p></div><div class="ap5__v"><img src="{F}sedekah-potong.webp" alt="Pria muda menyerahkan paket bahan makanan kepada tetangganya" loading="lazy" style="--op:50% 34%"></div></article>
      <article class="rv"><div class="ap5__tx"><h3>Sahabat Hijra siap bantu</h3><p>Customer support siap membantu melalui aplikasi dan layanan telepon.</p></div><div class="ap5__v"><div class="ap5__sv"><span><b>1500317</b>Call Center</span><span><b>Live chat</b>Langsung dari aplikasi</span></div></div></article>
      <article class="rv"><div class="ap5__tx"><h3>Fitur islami untuk ibadah</h3><p>Senantiasa mengingatkan ibadah sebagai kunci utama menjemput berkah.</p></div><div class="ap5__v">{dev_shot('app-islamic-features', 'Layar fitur islami di aplikasi Hijra Bank')}</div></article>
    </div><p class="note">Saldo dan tampilan ilustrasi.</p>''', id='fitur'),
    sec(duo(h2('Kenapa', 'harus Hijra?') + '<p class="lead">Dengan teknologi terkini yang aman dalam genggaman, Hijra Bank menghadirkan kemudahan bertransaksi dan menabung dalam satu aplikasi.</p>',
            table(['Yang kamu dapat', 'Hijra', 'Bank lain'], [
                ['Pendaftaran 5 menit yang sepenuhnya online', YES, NO], ['Transaksi aman antarbank', YES, YES], ['Customer support siap membantu', YES, NO],
                ['Atur uang dalam rekening seperti Hijra Box', YES, NO], ['Fitur islami untuk bantu ibadah', YES, YES]], hi=1, cap='Perbandingan Hijra dan bank lain', c=False), stick=True), 'sec--sky'),
    riplay('mobile/hijra-mobile-28-05-2024.pdf', 'aplikasi Hijra'), download('Mulai Hijra', 'hari ini.')], )

# ================================================================ Tabungan
goals = [('liburan', 'Liburan Keluarga'), ('nikah', 'Nikah'), ('umrah', 'Haji &amp; Umrah'), ('didik', 'Pendidikan Anak'), ('rumah', 'Rumah Pertama'), ('darurat', 'Dana Darurat'), ('qurban', 'Qurban'), ('belanja', 'Belanja Bulanan')]
gsrc = {'liburan': 'kartu-liburan-v5', 'nikah': 'kartu-nikah-v5', 'umrah': 'kartu-umrah', 'didik': 'kartu-didik', 'rumah': 'kartu-rumah', 'darurat': 'kartu-darurat-v5', 'qurban': 'kartu-qurban-v4', 'belanja': 'kartu-belanja-v5'}
page('tabungan', 'Tabungan & Hijra Box', 'Tabungan wadiah Hijra Bank: setor dan tarik kapan saja, pisahkan dana untuk setiap tujuan dengan Hijra Box.', [
    hero_split(copy('Satu tabungan. <em>Banyak tujuan.</em>', 'Simpan uangmu di Tabungan Hijra, lalu pisahkan untuk tiap rencana dengan Hijra Box. Setor dan tarik kapan saja kamu perlu.',
                    btn('Buka Rekening', '#unduh'), ('Lihat ketentuannya', '#ketentuan')), f'<div class="bx">{tiles()}</div><p class="note" style="text-align:center">Saldo ilustrasi.</p>', 'hx--sky'),
    f'    <section class="sec" style="padding-bottom:clamp(40px,5vw,72px)"><div class="w">{h2("Tiap niat baik", "punya tempatnya.")}</div><div class="gl" tabindex="0" role="region" aria-label="Contoh tujuan menabung">'
    + ''.join(f'<figure><img src="{P}{gsrc[k]}.webp" alt="" width="900" height="1205" loading="lazy"><figcaption>{t}</figcaption></figure>' for k, t in goals) + '</div></section>',
    sec(duo(h2('Titipan yang', 'terjaga.') , f'''<div class="prose rv"><p>Tabungan Hijra memakai prinsip wadiah yad dhamanah, yaitu titipan. Bank boleh memanfaatkan titipan itu dengan seizinmu, dan mengembalikannya kapan pun kamu minta.</p>
      <p>Setoran dan penarikan dapat dilakukan setiap saat, di kantor bank pada jam operasional kas atau lewat aplikasi untuk transaksi nontunai.</p>
      <p>Tabungan wadiah terbuka untuk perorangan maupun lembaga, seperti koperasi dan PT.</p></div>''', stick=True), 'sec--tight'),
    sec(duo(h2('Ringan', 'dari awal.') + '<p class="lead">Ketentuan untuk rekening pribadi yang dibuka lewat aplikasi Hijra Bank.</p>',
            rows([('Setoran awal', 'Tidak ada minimum'), ('Biaya admin bulanan', 'Tidak ada'), ('Saldo minimum', 'Tidak ada'), ('Rekening pasif', 'Tidak ada biaya'), ('Penutupan akun', 'Tidak ada biaya'),
                  ('Transfer ke bank lain', 'Gratis sesuai promo dan kuota level kamu. Setelah kuota gratis habis, berlaku biaya transfer normal. <a class="more" style="margin:0" href="https://hijra.id/blog/articles/pertahankan-saldo-makin-puas-gratis-transfer-di-hijra-bank-app/" target="_blank" rel="noopener">Lihat kuota tiap level <span aria-hidden="true">→</span></a>'), ('Akad', 'Wadiah yad dhamanah'), ('Penjaminan', 'LPS, sampai dengan Rp2 miliar per nasabah')]), stick=True), 'sec--sky', 'ketentuan'),
    riplay('account/hijra-account-28-05-2024.pdf', 'Tabungan Hijra'),
    nexts([('deposito', 'Deposito', 'Bagi hasil setiap bulan, mulai Rp1 juta'), ('qris', 'QRIS', 'Bayar langsung dari Hijra Box'), ('cardless-withdrawal', 'Tarik Tunai', 'Ambil uang di Indomaret tanpa kartu')]),
    download('Mulai menabung', 'dari ponselmu.')], )

# ================================================================ PPOB
prod = [('pulsa', 'Pulsa &amp; Paket Data', 'Beli langsung, tanpa perlu pindah-pindah aplikasi.'), ('listrik', 'Tagihan &amp; Token Listrik', 'Bayar tagihan atau beli token listrik, gampang dan cepat.'),
        ('ewallet', 'Saldo e-Wallet', 'Isi ulang saldo e-Wallet dengan biaya admin yang murah.'), ('internet', 'Internet &amp; TV', 'Bayar internet rumah atau TV, cukup masukkan nomormu.'),
        ('sekolah', 'Tagihan Sekolah', 'Mudahnya bayar SPP, UKT, atau biaya pendidikan lainnya.'), ('lainnya', 'Lainnya', 'Pilihan pembayaran dan pembelian lain akan terus bertambah.')]
page('ppob', 'Isi Ulang & Tagihan', 'Beli pulsa, bayar listrik, isi saldo e-Wallet, sampai bayar SPP sekolah dengan Hijra Payment.', [
    hero_photo(P + 'scene-pulsa-v4.webp', 'Pria muda mengisi pulsa lewat ponsel di ruang tunggu bandara', copy(
        'Beli, bayar, isi saldo. <em>Sekali buka.</em>', 'Pulsa, listrik, e-Wallet, sampai SPP sekolah. Lebih murah dan praktis pakai Hijra Payment.',
        btn('Buka Rekening', '#unduh'), ('Lihat caranya', '#cara')), op='50% 40%', iw='76%'),
    sec(h2('Semua tagihan', 'satu tempat.') + '<div class="kc">' + ''.join(f'<article class="kc__i rv" style="min-height:270px">{ic(i)}<div><h3>{t}</h3><p>{p}</p></div></article>' for i, t, p in prod) + '</div>'),
    sec(duo(h2('Lebih cepat', 'tiap bulannya.'), rows([('Transaksi cepat', 'Transaksi sebelumnya otomatis tersimpan, tanpa perlu memasukkan nomor tujuan lagi.'),
        ('Atur box pembayaran', 'Pilih dari Hijra Box mana yang akan menjadi sumber dana. Bisa tetap stay on budget.'),
        ('Sesuai syariat', 'Transaksi diambil dari tabungan wadiah yang ada di Hijra Box-mu.')])), 'sec--tight'),
    steps('4 langkah mudah', 'pakai Hijra&nbsp;Payment.', [
        ('<img src="../qris/assets/ikon-1.png" alt="">', 'Pilih produknya', 'Pilih ikon transaksi yang kamu mau di Beranda, atau buka menu Layanan.', dev_shot('app-services', 'Menu layanan aplikasi Hijra Bank')),
        ('<img src="../qris/assets/ikon-2.png" alt="">', 'Masukkan nomor pelanggan', 'Ketik nomor untuk transaksi baru, atau pilih nomor dari riwayat transaksimu.', dev_form('Token Listrik', 'Nomor meter / ID pelanggan', '1234 5678 901', [('Nominal', 'Rp100.000'), ('Dari', 'Box Utama')], 'Lanjut', 'Layar memasukkan nomor pelanggan listrik', True)),
        ('<img src="../qris/assets/ikon-3.png" alt="">', 'Masukkan PIN', 'Pastikan nominal pembayaran sudah benar dan sesuai, lalu konfirmasi dengan PIN.', dev_pin('Token listrik Rp100.000')),
        ('<img src="../qris/assets/ikon-4.png" alt="">', 'Transaksi berhasil', 'Selamat, transaksi Hijra Payment-mu berhasil.', dev_ok('Pembelian berhasil', [('Produk', 'Token listrik'), ('Nominal', 'Rp100.000'), ('Dari', 'Box Utama')], 'Layar transaksi berhasil'))]),
    riplay('payment/hijra-payment-28-05-2024.pdf', 'Hijra Payment'), download('Tagihan beres,', 'hati tenang.')], )

# ================================================================ Tarik tunai
page('cardless-withdrawal', 'Tarik Tunai Tanpa Kartu', 'Ambil uang tunai di Indomaret seluruh Indonesia tanpa kartu, cukup dengan kode dari aplikasi Hijra Bank.', [
    hero_baru('tarik', 'Pria muda menunjukkan ponselnya kepada kasir minimarket yang menyerahkan uang tunai', copy('Kartu ketinggalan? <em>Uang tetap <br>di tangan.</em>', 'Tarik tunai di Indomaret seluruh Indonesia, cukup dengan kode dari aplikasi Hijra Bank.',
                    btn('Buka Rekening', '#unduh'), ('Lihat caranya', '#cara')), iw='84%'),
    facts_row([('Biaya per penarikan', 'Rp5.000'), ('Sekali tarik', 'Rp50.000 sampai Rp1.000.000<small>Kelipatan Rp50.000</small>'), ('Limit per hari', 'Rp2.000.000'), ('Tempat penarikan', 'Indomaret<small>Seluruh Indonesia</small>')]),
    steps('3 langkah', 'di&nbsp;kasir Indomaret.', [
        ('<b>1</b>', 'Cek saldomu', 'Buka aplikasi Hijra Bank dan pastikan saldonya cukup.', dev_shot('app-home-demo-v2', 'Beranda aplikasi Hijra Bank dengan saldo')),
        ('<b>2</b>', 'Tunjukkan kodenya', 'Buka menu “Cardless Withdrawal”, lalu berikan kode penarikan kepada kasir.', dev(f'<div class="ap"><div class="ap__h">Cardless Withdrawal</div><div class="ap__l">Kode penarikan</div><div class="ap__c">482 917</div>{ap_rows([("Nominal", "Rp300.000"), ("Biaya", "Rp5.000"), ("Tempat", "Indomaret")])}<div class="ap__b">Salin kode</div></div>', False, 'Layar kode penarikan tunai')),
        ('<b>3</b>', 'Terima uangnya', 'Penarikan selesai, tanpa kartu sama sekali.', dev_ok('Tarik tunai berhasil', [('Nominal', 'Rp300.000'), ('Biaya', 'Rp5.000'), ('Merchant', 'Indomaret')], 'Layar tarik tunai berhasil'))], 'st--w'),
    sec(duo(h2('Apa itu', 'tarik tunai tanpa kartu?'), '<div class="prose rv"><p>Fitur penarikan uang yang bisa dilakukan tanpa kartu di gerai atau mesin milik mitra tarik tunai, dengan akad wakalah bil ujrah.</p><p>Merchant penarikan saat ini adalah Indomaret di seluruh Indonesia.</p></div>')),
    riplay('cardlesswithdrawal/HijraCardlessWithdrawal-RingkasanInformasiProdukdanLayananRIPLAY-BPRSHijraALAMI.pdf', 'Hijra Cardless Withdrawal'),
    download('Dompet tipis,', 'tetap aman.')], )

# ================================================================ Deposito
RATE = [(1, 29, 4.73), (3, 32, 5.22), (6, 36, 5.87), (12, 40, 6.52)]
idn = lambda x: str(x).replace('.', ',')
calc = f'''<form class="calc" data-calc data-min="1000000" id="kalkulator" aria-label="Kalkulator simulasi deposito">
  <label for="amt">Nominal penempatan</label>
  <div class="calc__in"><span aria-hidden="true">Rp</span><input id="amt" data-amt inputmode="numeric" autocomplete="off" value="10.000.000" aria-describedby="amt-e"></div>
  <p class="calc__err" id="amt-e" data-err aria-live="polite">Mulai dari Rp1.000.000</p>
  <input type="range" data-rng min="0" max="21" step="1" aria-label="Geser nominal penempatan">
  <fieldset><legend>Jangka waktu</legend><div class="calc__ten">{''.join(f'<label><input type="radio" name="tenor" value="{n}" data-rate="{r}"{" checked" if n == 12 else ""}>{n} bulan<small>{idn(r)}%</small></label>' for n, _, r in RATE)}</div></fieldset>
  <dl class="calc__out" aria-live="polite"><div><dt>Bagi hasil per bulan*</dt><dd data-o="month">Rp43.466</dd></div><div><dt>Nilai setelah <span data-o="ten">12</span> bulan</dt><dd data-o="total">Rp10.521.592</dd></div></dl>
  <p class="note" style="margin-top:14px;font-size:13.5px">*Simulasi setelah pajak 20%, dengan eq. rate <span data-o="rate">6,52%</span> per tahun. Tidak mengikat dan dapat berubah sewaktu-waktu.</p>
  <a class="btn btn--ink" href="#unduh">Buka Deposito <span class="btn__arr" aria-hidden="true">→</span></a>
</form>'''
FAQS['deposito'] = ('Deposito', [
    ('Apa yang dimaksud dengan nisbah bagi hasil?', 'Nisbah bagi hasil adalah perbandingan pembagian hasil usaha dari kerja sama antara nasabah dan bank, dinyatakan dalam persentase dan ditetapkan dalam akad mudharabah.'),
    ('Apa perbedaan bagi hasil dan nisbah?', 'Bagi hasil adalah pembagian hasil usaha yang dihitung dari pendapatan dalam satu bulan, sedangkan nisbah adalah porsi pembagian keuntungan dari pengelolaan dana.'),
    ('Apa yang dimaksud dengan equivalent rate per tahun?', 'Equivalent rate adalah gambaran bagi hasil per tahun dari pendapatan bank pada periode tertentu. Angka ini riwayat performa, bukan proyeksi ke masa yang akan datang.'),
    ('Bagaimana rumus perhitungan bagi hasil?', '<p>Nominal bagi hasil bergantung pada kinerja bank setiap bulannya dan diberikan sesuai porsi nisbah yang disepakati di awal. Perhitungannya sebagai berikut:</p><img src="../halaman/assets/foto/rumus-bagi-hasil.webp" alt="Rumus bagi hasil deposito" width="1600" height="444" loading="lazy">'),
    ('Apakah Hijra General Deposit dikenakan pajak?', 'Ya. Pajaknya 20% dari nilai bagi hasil apabila total deposito dan tabungan wadiah lebih dari Rp7.500.000, mengacu pada Peraturan Menteri Keuangan No. 212/PMK.03/2018 atau ketentuan perpajakan yang berlaku.'),
    ('Mengapa bagi hasil yang saya dapatkan berubah?', 'Bagi hasil bisa naik atau turun karena mengikuti pendapatan Hijra Bank.'),
    ('Kapan saya mendapatkan bagi hasil?', 'Setiap bulan. Jika kamu menarik dana sebelum jatuh tempo, bagi hasil bulan berjalan tidak akan kamu dapatkan.'),
    ('Apakah Hijra General Deposit dijamin oleh LPS?', 'Ya, dengan maksimum total dana tersimpan Rp2 miliar per nasabah, baik yang didepositokan maupun tabungan dalam Hijra Box.'),
    ('Apakah saya bisa memiliki lebih dari satu deposito?', 'Bisa. Kamu dapat membuat lebih dari satu box deposito, dengan jumlah keseluruhan box maksimum 20.'),
    ('Apakah saya bisa menambah dana saat deposito berjalan?', 'Tidak, tapi kamu dapat membuat box deposito baru dengan mudah.'),
    ('Deposito saya jatuh tempo dan tidak ingin diperpanjang otomatis. Apa yang harus dilakukan?', 'Konfirmasi pencairan saat muncul notifikasi H-1 jatuh tempo. ARO tidak akan berjalan dan kamu dapat mencairkan deposito tanpa biaya administrasi, lengkap dengan nominal pokok dan bagi hasilnya.'),
    ('Berapa lama proses pencairan dana?', 'Diproses 1x24 jam untuk nominal sampai dengan Rp50.000.000 dan 2x24 jam untuk nominal di atasnya, pada hari kerja pukul 08.00 sampai 16.00 WIB.'),
    ('Apakah saya bisa mencairkan beberapa deposito sekaligus sebelum jatuh tempo?', 'Bisa, dengan catatan setiap pencairan dikenakan biaya administrasi sesuai ketentuan yang berlaku.'),
    ('Apakah pencairan dikenakan biaya administrasi?', 'Pencairan saat jatuh tempo tidak dikenakan biaya. Pencairan sebelum jatuh tempo tidak mendapatkan bagi hasil bulan berjalan dan dikenakan biaya administrasi sesuai ketentuan bank.'),
    ('Kapan batas waktu saya membuat deposito?', 'Kamu dapat menempatkan dana kapan saja, kecuali saat pemeliharaan sistem harian pukul 23.00 sampai 03.00 WIB.'),
    ('Bisakah deposito offline dicairkan secara online?', 'Tidak bisa. Deposito yang dibuka offline harus dicairkan secara offline. Silakan hubungi Customer Service Sahabat Hijra.'),
    ('Bagaimana jika dana deposito ingin saya transfer ke bank lain?', '<p>Transfer ke sesama Hijra maksimal Rp50 juta per hari, dan ke bank lain maksimal Rp25 juta per hari.</p><p>Untuk jumlah di atas itu, kamu bisa datang ke kantor Hijra Bank di Pondok Indah Plaza 1 pada hari kerja, Senin sampai Jumat pukul 09.00–15.00 WIB.</p>')])
page('deposito', 'Deposito', 'Hijra General Deposit: bagi hasil setiap bulan, mulai Rp1.000.000, tenor 1 sampai 12 bulan. Hitung simulasinya di sini.', [
    hero_split(copy('Tiap bulan, <em>bagi hasilnya datang.</em>', 'Tempatkan dana mulai Rp1 juta di Hijra General Deposit, pilih jangka waktunya, dan terima bagi hasil setiap bulan setara hingga 6,52%* per tahun.',
                    btn('Buka Deposito', '#unduh'), ('Lihat nisbahnya', '#nisbah'), 'Simpananmu dijamin LPS sampai dengan Rp2 miliar.'), calc),
    sec(h2('Uangmu bekerja,', 'kamu tenang.') + cards([
        ('kalender', 'Jangka waktu beragam', 'Simpan uang di Deposito Hijra selama 1, 3, 6, atau 12 bulan.'), ('rupiah', 'Setoran awal ringan', 'Kamu sudah bisa membuka deposito mulai dari Rp1.000.000.'),
        ('tumpuk', 'Nisbah kompetitif', 'Bagi hasil bulanan dengan nisbah hingga 40%, setara hingga 6,52%* per tahun.'), ('tanpa-denda', 'Bebas biaya pencairan', 'Pencairan imbal hasil saat jatuh tempo tidak dikenakan biaya.'),
        ('ulang', 'Perpanjangan otomatis', 'Automatic Roll Over (ARO) memperpanjang masa depositomu secara otomatis.'), ('kubah', 'Akad mudharabah', 'Mengacu pada Fatwa DSN MUI No. 03/DSN-MUI/IV/2000.')])),
    sec(duo(h2('Nisbah', 'per&nbsp;jangka waktu.') + '<p class="lead">Deposito Mudharabah Muthlaqah. Kamu sebagai pemilik dana tidak memberikan pembatasan bagi bank dalam pengelolaan dananya.</p>',
            table(['Jangka waktu', 'Nasabah', 'Bank', 'Eq. rate per tahun*'], [[f'{n} bulan', f'{a}%', f'{100 - a}%', f'{idn(r)}%'] for n, a, r in RATE], hi=3, cap='Nisbah deposito', c=False, num=(1, 2, 3))
            + '<p class="note">*Persentase ini merupakan riwayat performa bisnis Hijra Bank dan bukan proyeksi ke masa yang akan datang. Bagi hasil sesungguhnya berasal dari nisbah nasabah dikali pendapatan bank pada bulan berjalan. Dijamin LPS sampai dengan Rp2 miliar.</p>', stick=True), 'sec--sky', 'nisbah'),
    steps('4 langkah mudah', 'buka deposito.', [
        ('<img src="../halaman/assets/ikon/depo-1.webp" alt="">', 'Pilih menu Deposito', 'Scroll ke bawah di Beranda dan pilih ikon “Deposito”, atau klik pintasannya di menu Layanan.', dev_shot('app-home-demo-v2', 'Beranda aplikasi dengan ikon Deposito')),
        ('<img src="../halaman/assets/ikon/depo-2.webp" alt="">', 'Isi nominal penempatan', 'Minimal penempatan Rp1.000.000. Pastikan saldo di box kamu cukup, ya.', dev_form('Deposito', 'Nominal penempatan', 'Rp10.000.000', [('Jangka waktu', '12 bulan'), ('Nisbah', '40%'), ('Dari', 'Box Utama')], 'Lanjut', 'Layar mengisi nominal deposito')),
        ('<img src="../halaman/assets/ikon/depo-3.webp" alt="">', 'Masukkan PIN', 'Pastikan seluruh data sudah benar dan sesuai, lalu konfirmasi dengan PIN.', dev_pin('Deposito Rp10.000.000')),
        ('<img src="../halaman/assets/ikon/depo-4.webp" alt="">', 'Deposito kamu jadi', 'Tinggal tunggu bagi hasil yang dicairkan tiap bulan ke rekeningmu.', dev_ok('Deposito berhasil dibuat', [('Nominal', 'Rp10.000.000'), ('Jangka waktu', '12 bulan'), ('Perpanjangan', 'Otomatis')], 'Layar deposito berhasil dibuat'))], 'st--w'),
    faq_sec(FAQS['deposito'][1], more='#deposito'), riplay('deposit/hijra-general-deposit-28-05-2024.pdf', 'Hijra General Deposit'),
    nexts([('cwld', 'Deposito Wakaf (CWLD)', 'Pokok kembali, bagi hasil jadi wakaf'), ('hria', 'Investment Account (HRIA)', 'Investasi terikat dengan proyek pilihan')], ('Pilihan', 'simpanan lain.')),
    download('Buka deposito', 'dari ponselmu.')], )

# ================================================================ CWLD
FAQS['cwld'] = ('Deposito Wakaf (CWLD)', [
    ('Bagaimana cara saya membuka rekening Hijra CWLD?', 'Seluruh proses dibantu oleh Funding Relationship Manager Hijra Bank. Kamu cukup melampirkan KTP untuk input data.'),
    ('Apa yang dimaksud nazhir?', 'Nazhir adalah pihak yang menerima harta benda wakaf dari wakif untuk dikelola dan dikembangkan sesuai dengan peruntukannya.'),
    ('Apakah saya mendapat laporan perkembangan proyek wakaf?', 'Tentu. Wakif akan mendapatkan laporan berupa PDF yang dikirimkan melalui email atau Funding Relationship Manager Hijra Bank.'),
    ('Berapa minimal dan maksimal setorannya?', 'Minimal Rp2.500.000, dan maksimal tergantung ketersediaan slot untuk CWLD periode ini.'),
    ('Apa yang dimaksud ikrar wakaf uang?', 'Pernyataan kehendak wakif untuk mewakafkan uangnya kepada nazhir untuk dikelola dan dimanfaatkan sesuai peruntukannya. Ikrar dibuat tertulis dan ditandatangani oleh wakif, nazhir, dan dua orang saksi, atau sesuai ketentuan yang disepakati.'),
    ('Apakah CWLD bisa ditutup sebelum jatuh tempo?', 'Khusus untuk produk ini, nasabah tidak dapat melakukan penutupan (break) CWLD.'),
    ('Apa yang dimaksud mauquf ‘alaih?', 'Pihak yang ditunjuk untuk memperoleh manfaat dari harta benda wakaf sesuai pernyataan kehendak wakif yang dituangkan dalam Akta Ikrar Wakaf.'),
    ('Apakah saya tetap mendapat bagi hasil?', 'Tidak. Seluruh bagi hasil disalurkan kepada nazhir untuk proyek wakaf produktif. Pokoknya dikembalikan seluruhnya kepada wakif.')])
page('cwld', 'Deposito Wakaf (CWLD)', 'Hijra Cash Waqf Linked Deposit: pokok deposito kembali saat jatuh tempo, bagi hasilnya menjadi wakaf untuk program kebaikan.', [
    hero_split(copy('Uangnya kembali. <em>Pahalanya mengalir.</em>', 'Tempatkan deposito, wakafkan bagi hasilnya. Hijra Cash Waqf Linked Deposit menyalurkannya ke program kesehatan, pendidikan, dan UMKM.',
                    btn('Hubungi Kami', '#kontak'), ('Lihat caranya', '#cara'), 'Dijamin LPS dengan maksimal penempatan Rp2 miliar.'),
               f'<img class="hx__frame" src="{F}sedekah-potong.webp" alt="Pria muda menyerahkan paket bahan makanan kepada tetangganya di depan rumah" width="1208" height="1430" fetchpriority="high" style="--op:50% 42%">', 'hx--mist'),
    sec(duo(h2('Deposito yang', 'sekaligus wakaf.'), '''<div class="prose rv"><p>Cash Waqf Linked Deposit (CWLD) adalah instrumen keuangan syariah yang menggabungkan wakaf uang dengan deposito. Pokok deposito menjadi harta wakaf temporer, dan bagi hasilnya dimanfaatkan untuk program sosial.</p>
      <p>Programnya dikelola oleh Lembaga Keuangan Syariah Penerima Wakaf Uang (LKS PWU), lalu disalurkan oleh nazhir tepercaya kepada mauquf ‘alaih, yaitu penerima manfaatnya.</p></div>''', stick=True)),
    sec(duo(h2('Ketentuan', 'CWLD.'), rows([('Minimal penempatan', 'Rp2.500.000'), ('Jangka waktu', 'Minimal 12 bulan'), ('Sumber dana wakaf', 'Bagi hasil atas pengelolaan dana wakaf uang temporer'), ('Akad', 'Penempatan dana: akad wakaf. Pembukaan deposito: mudharabah mutlaqah'),
        ('Bagi hasil (nisbah)', 'Sesuai ketentuan yang berlaku dan dapat berubah sewaktu-waktu'), ('Pajak bagi hasil', '20% dari bagi hasil deposito')]), stick=True), 'sec--sky'),
    sec(h2('Apa bedanya', 'dengan deposito biasa?') + '<div style="margin-top:40px">' + table(['Aspek', 'Deposito syariah biasa', 'Hijra CWLD'], [
        ['Pengelola dana', 'Bank syariah', 'Bank syariah sebagai LKS PWU, berkolaborasi dengan nazhir rekanan'],
        ['Skema investasi', 'Dana diinvestasikan secara tradisional oleh bank syariah', 'Dana diinvestasikan untuk menjaga harta sekaligus memberikan manfaat sosial melalui wakaf'],
        ['Bagi hasil', 'Nasabah menerima bagian dari keuntungan investasi', 'Nasabah tidak menerima bagi hasil langsung. Bagi hasil disalurkan untuk tujuan amal'],
        ['Manfaat spiritual', 'Kesempatan berinvestasi secara syariah', 'Manfaat yang sama, ditambah kontribusi pada kebaikan sosial dan pahala wakaf']], cap='Perbandingan deposito biasa dan CWLD') + '</div>'),
    fsteps('7 langkah', 'membuka CWLD.', [
        ('<b>1</b>', 'Mengisi formulir', 'Datang ke kantor Hijra Bank untuk membuka rekening CWLD. Formulirnya: pembukaan rekening deposito, rencana wakaf, pendaftaran wakaf uang, dan surat perintah transfer.', ph('h1', 'Nasabah berhijab mengisi formulir di kantor Hijra Bank, dibantu relationship manager')),
        ('<b>2</b>', 'Penyetoran dana', 'Setorkan dana untuk penempatan deposito di Hijra Bank.', ph('c2', 'Petugas layanan Hijra Bank menyerahkan bukti setoran kepada nasabah')),
        ('<b>3</b>', 'Akad', 'Pembukaan deposito dengan akad mudharabah mutlaqah dan nisbah yang disepakati, setelah periode pengumpulan dana berakhir.', ph('h2', 'Nasabah menandatangani dokumen akad di kantor Hijra Bank')),
        ('<b>4</b>', 'Ikrar dan sertifikat wakaf uang', 'Kamu melakukan ikrar wakaf uang temporer, lalu menerima sertifikat wakaf uang.', ph('c4', 'Nasabah menerima map sertifikat wakaf uang dari relationship manager')),
        ('<b>5</b>', 'Pengelolaan dana', 'Hijra Bank menyalurkan dana CWLD ke berbagai sektor usaha yang sesuai prinsip syariah.', ph('h4', 'Relationship manager Hijra Bank berkunjung ke toko roti milik seorang ibu, mencatat sambil mendengarkan')),
        ('<b>6</b>', 'Penyaluran imbal hasil', 'Imbal hasil disalurkan ke program wakaf melalui nazhir untuk penerima manfaat yang telah ditentukan.', ph('c6', 'Guru berhijab membacakan buku untuk anak-anak di perpustakaan madrasah')),
        ('<b>7</b>', 'Pokok kembali', 'Saat deposito jatuh tempo, pokok wakaf 100% dikembalikan kepadamu.', ph('h3', 'Nasabah berhijab membaca surat laporan di ruang tamu sambil memegang teh'))]),
    sec(duo(h2('Sudah berjalan:', 'Gerobak Berkah.') + '<p class="lead">Investasi untuk mendorong perekonomian umat melalui program Gerobak Berkah (GEBER) Wirausaha.</p><a class="more" href="https://hijra.id/cwld-geber/" target="_blank" rel="noopener">Lihat ikhtisar program <span aria-hidden="true">→</span></a>',
            rows([('Lokasi', 'Jakarta dan Depok'), ('Nazhir', 'Waqaf Warrior'), ('Pendanaan', 'Telah terpenuhi'), ('Program berikutnya', 'Segera hadir')]), mid=True)),
    f'''    <section class="sec sec--sky"><div class="w"><blockquote class="vs rv" style="margin:0;font-size:clamp(25px,3.1vw,46px);line-height:1.25">“Jika seseorang meninggal dunia, maka terputuslah amalannya kecuali tiga perkara: sedekah jariyah, ilmu yang dimanfaatkan, atau doa anak yang saleh.”</blockquote><p class="lead">Hadis riwayat Muslim no. 1631, dari Abu Hurairah radhiyallahu ‘anhu.</p></div></section>''',
    faq_sec(FAQS['cwld'][1], cls='', more='#cwld'), riplay('deposit/hijra-cash-waqf-linked-deposit-28-05-2024.pdf', 'Hijra CWLD'),
    contact('Mulai wakafnya', 'dari satu telepon.', 'Funding Relationship Manager Hijra Bank akan membantu prosesnya dari awal sampai selesai.')], )

# ================================================================ HRIA
FAQS['hria'] = ('Restricted Investment Account (HRIA)', [
    ('Apakah HRIA dijamin LPS?', '<p><b>Tidak.</b> Produk Hijra Restricted Investment Account tidak dijamin oleh Lembaga Penjamin Simpanan (LPS).</p>'),
    ('Risiko apa saja yang mungkin terjadi?', 'Risiko produk ini cukup tinggi. Apabila nasabah pembiayaan gagal bayar, nasabah investor menanggung 100% kerugian pokok dana pembiayaan, selama kegagalan tersebut bukan karena kelalaian bank sebagai pengelola dana dan/atau menyalahi substansi perjanjian.'),
    ('Apa saja manfaatnya?', '<ul><li>Imbal hasil yang lebih tinggi, dengan keleluasaan membiayai secara closed loop kepada nasabah pembiayaan.</li><li>Produk telah dikembangkan dan dianalisis oleh departemen Pengembangan Produk Syariah, Unit Kerja Sharia Compliance, dan DPS, serta disesuaikan dengan fatwa DSN MUI.</li></ul>'),
    ('Siapa saja yang boleh mengajukan?', 'Perseorangan dan badan hukum. Dokumennya ada di bagian persyaratan pada halaman HRIA.'),
    ('Bagaimana mekanisme penutupannya?', '<ul><li><b>Lunas.</b> Rekening ditutup apabila pembiayaan yang dibiayai oleh nasabah investor telah lunas.</li><li><b>Set off.</b> Rekening ditutup apabila nasabah tidak mampu membayar saat jatuh tempo, dengan mencairkan sertifikat Investment Account. Rekening otomatis ditutup 15 hari setelah menunggak.</li></ul>')])
page('hria', 'Hijra Restricted Investment Account', 'Investasi terikat untuk proyek pilihan, mulai Rp25 juta. Berisiko tinggi dan tidak dijamin LPS.', [
    hero_baru('hria', 'Pria muda berblazer meninjau laporan proyek di ruang rapat', copy('Pilih proyeknya. <em>Danai langsung.</em>', 'Hijra Restricted Investment Account mengelola danamu terpisah dari dana lain, dengan peluang imbal hasil lebih tinggi daripada deposito biasa dan risiko yang juga lebih tinggi.',
                    btn('Hubungi Kami', '#kontak'), ('Pahami risikonya', '#risiko'), 'Berisiko tinggi. Produk ini tidak dijamin LPS.')),
    facts_row([('Minimal pendanaan', 'Rp25.000.000<small>Maksimal 100% dari nominal pengajuan pembiayaan</small>'), ('Tenor', '1 bulan sampai 5 tahun'), ('Pajak', '15% dari imbal hasil<small>Sesuai ketentuan yang berlaku</small>'), ('Penjaminan LPS', 'Tidak dijamin')]),
    sec(duo(h2('Investasi', 'yang terikat.'), '<div class="prose rv"><p>Investasi Terikat Hijra adalah produk penghimpunan dana yang menggunakan Pembiayaan Yang Diterima (PYD) bank. Kamu sebagai investor menentukan batasan pengelolaan dana, yaitu kriteria proyek yang akan didanai.</p><p>Investor menanggung 100% risiko pada pembiayaan apabila terjadi gagal bayar.</p></div>', stick=True)),
    sec(h2('Cara kerjanya', 'untuk investor.') + cards([
        ('uang', 'Penempatan dana transparan', 'Kamu tahu ke mana uangmu diinvestasikan, dan dapat memantau kinerjanya langsung melalui Hijra Bank.'),
        ('pilih', 'Pilih jenis risikonya', 'Tentukan sesuai preferensimu: sektor industri, dampak, atau performa, berdasarkan tingkat pengembalian yang diinginkan.'),
        ('tanaman', 'Keuntungan dibagi', 'Rasio bagi hasil tergantung kinerja portofolio aset atau proyek yang mendasarinya, dan dinyatakan dalam kontrak.')])
        + '<div style="margin-top:56px">' + rows([('Akad', 'Mudharabah muqayyadah'), ('Imbal hasil', 'Sesuai ketentuan bank dan dapat berubah sewaktu-waktu'), ('Target nasabah', 'Perorangan dan badan hukum'), ('Pengelolaan', 'Dikelola Hijra Bank berdasarkan syarat dan ketentuan yang ditetapkan'), ('Fatwa', 'DSN MUI No. 07/DSN-MUI/IV/2000 tentang Pembiayaan Mudharabah (Qiradh) dan No. 115/DSN-MUI/IX/2017 tentang Akad Mudharabah')]) + '</div>', 'sec--tight'),
    sec(h2('Kenali risikonya', 'sebelum memilih.') + '<p class="lead">Dana HRIA dikelola terpisah dari dana tidak terikat. Imbal hasilnya bisa lebih tinggi, risikonya juga.</p><div style="margin-top:40px">' + table(['Aspek', 'Deposito syariah biasa', 'HRIA'], [
        ['Tujuan investasi', 'Instrumen berisiko rendah, tidak berdampak langsung pada pengembangan sektor riil', 'Instrumen berisiko tinggi dengan dampak langsung pada sektor riil, sektor produktif, dan industri halal'],
        ['Akad', 'Mudharabah mutlaqah', 'Mudharabah muqayyadah'],
        ['Pengelolaan', 'Dana dikelola dalam bentuk pool of funds oleh bank', 'Dana diinvestasikan langsung sesuai profil risiko dan preferensimu, pada proyek yang sudah dikurasi dengan prinsip kehati-hatian'],
        ['Imbal hasil &amp; pajak', 'Setara 3–6% per tahun (indikatif), PPh 20%', 'Mengikuti pendapatan riil proyek, dibagi berdasarkan nisbah yang disepakati'],
        ['Risiko', 'Rendah. Dilindungi LPS sampai dengan Rp2 miliar', '<b>Tinggi. Tidak dilindungi LPS</b> sesuai ketentuan regulasi yang berlaku']], cap='Perbandingan deposito biasa dan HRIA') + '</div>', 'sec--sky', 'risiko'),
    fsteps('5 langkah', 'membuka HRIA.', [
        ('<b>1</b>', 'Pengajuan permohonan', 'Ajukan permohonan pembukaan produk kepada Hijra Bank. <a href="#dokumen">Lihat dokumennya</a>', ph('h1', 'Nasabah berhijab mengisi formulir permohonan di kantor Hijra Bank')),
        ('<b>2</b>', 'Akad', 'Akad mudharabah muqayyadah dengan bank, lengkap dengan syarat terkait dana investasimu.', ph('h2', 'Nasabah menandatangani dokumen akad di kantor Hijra Bank')),
        ('<b>3</b>', 'Penyaluran dana', 'Bank menyalurkan dana kepada nasabah pembiayaan sesuai persyaratanmu.', ph('h4', 'Relationship manager Hijra Bank berkunjung ke toko roti milik seorang ibu, mencatat sambil mendengarkan')),
        ('<b>4</b>', 'Pembayaran oleh nasabah pembiayaan', 'Nasabah pembiayaan membayar pokok dan imbal hasil kepada bank.', ph('h5', 'Ibu pemilik toko roti mengonfirmasi pembayaran angsuran di ponselnya')),
        ('<b>5</b>', 'Pengembalian kepada investor', 'Bank mengembalikan pokok serta bagi hasil sesuai nisbah yang telah disepakati.', ph('h3', 'Nasabah berhijab membaca surat laporan di ruang tamu sambil memegang teh'))]),
    sec(duo(h2('Siapkan', 'dokumennya.') + '<p class="lead">Tunjukkan dokumen asli dan serahkan salinannya. Semua masih berlaku dari instansi yang berwenang.</p>', f'''<div data-tabs><div class="tabs" role="tablist" aria-label="Jenis nasabah"><button role="tab" type="button" id="t-a" aria-controls="p-a">Perorangan</button><button role="tab" type="button" id="t-b" aria-controls="p-b">Badan hukum</button></div>
      <div data-panel role="tabpanel" id="p-a" aria-labelledby="t-a" style="margin-top:24px">{checks(["KTP atau e-KTP", "NPWP", "Spesimen tanda tangan", "Form penempatan HRIA"])}</div>
      <div data-panel role="tabpanel" id="p-b" aria-labelledby="t-b" style="margin-top:24px">{checks(["Akta pendirian atau anggaran dasar dan perubahannya", "Fotokopi NIB", "Fotokopi NPWP perusahaan", "Fotokopi KTP pengurus perusahaan", "Fotokopi NPWP pengurus perusahaan, kecuali lembaga keuangan", "Surat kuasa, bila dikuasakan", "Spesimen tanda tangan", "Form penempatan HRIA"])}</div></div>''', stick=True), id='dokumen'),
    faq_sec(FAQS['hria'][1], more='#hria'), riplay('hria/hijra-restricted-investment-account-riplay-umum-13-09-2024.pdf', 'HRIA'),
    contact('Diskusikan dulu', 'dengan kami.', 'Funding Relationship Manager Hijra Bank akan menjelaskan proyek, imbal hasil, dan risikonya.')], )

# ================================================================ Pembiayaan produktif
BIAYA = [['Provisi', 'Tidak ada'], ['Administrasi', 'Sesuai real cost yang dikeluarkan bank saat menganalisis pembiayaan'], ['Notaris atau pengikatan agunan', 'Sesuai biaya yang ditagihkan berdasarkan ketentuan bank'], ['Meterai', 'Bergantung pada jumlah dokumen'],
         ['Survei atau appraisal', 'Sesuai ketentuan bank yang berlaku'], ['Asuransi', 'Sesuai ketentuan yang berlaku'], ['Denda keterlambatan', 'Tidak ada']]
AG = 'Agunan utama: cash collateral, tanah, bangunan', 'Agunan tambahan: kendaraan bermotor, penjaminan, aset fisik, tagihan termin proyek, piutang usaha, persediaan'
RISK = '<ul><li>Agunan yang dijaminkan kepada bank dapat dieksekusi jika nasabah tidak dapat melunasi pembiayaan atau terjadi gagal bayar.</li><li>Riwayat pembiayaan tercatat pada Sistem Layanan Informasi Keuangan (SLIK) ketika nasabah menunggak pembayaran.</li></ul>'
TOLAK = 'Ya, kemungkinan itu ada. Hijra Bank dapat menolak permohonan apabila tidak memenuhi persyaratan dan peraturan yang berlaku.'
SYA = 'Ya. Produk ini telah melalui pengembangan dan analisis dari departemen Pengembangan Produk Syariah, Unit Kerja Sharia Compliance, dan DPS, serta disesuaikan dengan fatwa DSN MUI.'
DENDA = 'Tidak. Apabila terjadi keterlambatan pembayaran, Hijra Bank tidak mengenakan denda kepada nasabah.'
BFAQ = 'Ya, di antaranya administrasi, notaris, meterai, survei, dan asuransi sesuai ketentuan. Tidak ada biaya provisi dan tidak ada denda keterlambatan.'
POKOK = 'Mulai dari Rp1.000.000 sampai batas maksimal yang ditentukan oleh bank.'
F_UMUM = ['No. 111/DSN-MUI/IX/2017 tentang Akad Jual Beli Murabahah', 'No. 08/DSN-MUI/IV/2000 tentang Pembiayaan Musyarakah', 'No. 115/DSN-MUI/IX/2017 tentang Akad Mudharabah', 'No. 07/DSN-MUI/IV/2000 tentang Pembiayaan Mudharabah (Qiradh)',
          'No. 06/DSN-MUI/IV/2000 tentang Jual Beli Istishna', 'No. 22/DSN-MUI/III/2002 tentang Jual Beli Istishna Paralel', 'No. 09/DSN-MUI/IV/2000 tentang Pembiayaan Ijarah', 'No. 44/DSN-MUI/VIII/2004 tentang Pembiayaan Multijasa', 'No. 73/DSN-MUI/XI/2008 tentang Musyarakah Mutanaqisah']
DOK = 'Ajukan lewat Relationship Manager dan lengkapi data serta dokumen untuk analisis. <a href="#dokumen">Lihat dokumennya</a>'


def fin(slug, nama, title, desc, hero, fx, about, kartu, spec, langkah, fatwa, faqs, pdf, nx, foto):
    FAQS[slug] = (nama, faqs)
    page(slug, title, desc, [
        hero_baru(foto[0], foto[1], copy(hero[0], hero[1], btn('Hubungi Kami', '#kontak'), ('Lihat syaratnya', '#dokumen')), foto[2]), facts_row(fx),
        sec(duo(h2(*about[0]), f'<div class="prose rv">{about[1]}</div>', stick=True)),
        sec(cards(kartu).replace('margin-top', 'margin-top'), 'sec--tight'),
        sec(duo(h2('Ketentuan', 'pembiayaan.'), rows(spec), stick=True), 'sec--sky'),
        fsteps(*langkah),
        sec(duo(h2('Dokumen', 'yang&nbsp;disiapkan.') + checks(['Dokumen <i>underlying</i> transaksi', 'Dokumen legalitas perusahaan', 'Dokumen pengajuan pembiayaan', 'Dokumen lain yang dibutuhkan, sesuai ketentuan yang berlaku']).replace('class="ls', 'style="margin-top:36px" class="ls'),
                h2('Biaya', 'pengajuan.') + '<div style="margin-top:20px">' + table(['Jenis biaya', 'Keterangan'], BIAYA, hi=9, cap='Biaya pengajuan', c=False) + '</div>').replace('class="duo"', 'class="duo duo--eq"'), id='dokumen'),
        faq_sec(faqs + [('Fatwa apa yang menjadi acuan produk ini?', '<p>Fatwa DSN MUI:</p>' + ul(fatwa))], more='#' + slug),
        riplay('financing/' + pdf, nama), nexts(nx, ('Pembiayaan', 'lainnya.')),
        contact('Ceritakan', 'kebutuhan usahamu.', 'Relationship Manager kami akan membantu menyiapkan pengajuan dan menjawab pertanyaanmu.')])


ANALISIS = ('<b>2</b>', 'Pengajuan dianalisis', 'Pengajuanmu dianalisis oleh tim internal Hijra Bank.', ph('p2', 'Relationship manager Hijra Bank menelaah laporan keuangan bersama pemilik usaha'))
AKAD = ('<b>3</b>', 'Akad', 'Setelah disetujui Komite Pembiayaan, kamu melakukan akad dengan Hijra Bank.', ph('p3', 'Pemilik usaha menandatangani dokumen akad bersama relationship manager Hijra Bank'))
CAIR = ('<b>4</b>', 'Pencairan dana', 'Hijra Bank mencairkan dana kepadamu.', ph('p4', 'Pemilik usaha kopi di samping mesin sangrai baru dan karung biji kopi'))
BAYAR = 'Pembayaran imbal hasil dan pokok', 'Bayar imbal hasil dan pokok sesuai tenor yang telah ditentukan.', ph('p5', 'Pemilik usaha kopi mengonfirmasi pembayaran di ponselnya, rak penuh kemasan kopi')
NX = {'m': ('pembiayaan-modal-kerja', 'Working Capital', 'Modal kerja untuk satu siklus usaha'), 'i': ('pembiayaan-investasi', 'Term Financing', 'Beli aset dan ekspansi jangka panjang'),
      'a': ('pembiayaan-anjak-piutang', 'Invoice Financing', 'Cairkan invoice lebih awal')}

fin('pembiayaan-modal-kerja', 'Hijra Working Capital Financing', 'Pembiayaan Modal Kerja', 'Hijra Working Capital Financing: pembiayaan modal kerja jangka pendek untuk bahan baku sampai proyek berbasis kontrak.',
    ('Modal kerja siap, <em>usaha jalan terus.</em>', 'Penuhi kebutuhan operasional jangka pendek dengan Hijra Working Capital Financing, dari pengadaan bahan baku sampai proyek berbasis kontrak.'),
    [('Pokok pembiayaan', 'Mulai Rp1.000.000<small>Sampai batas maksimal yang ditentukan bank</small>'), ('Tenor', 'Maksimal 1 tahun'), ('Denda keterlambatan', 'Tidak ada')],
    (('Dua jenis', 'modal kerja.'), '''<p>Pembiayaan untuk memenuhi modal kerja yang habis dalam satu siklus aktivitas usaha, seperti pengadaan bahan baku atau kebutuhan operasional lainnya.</p></div>''' + rows([
        ('Umum', 'Untuk pengeluaran yang habis dalam satu siklus aktivitas usaha.'), ('Transaksional', 'Untuk membiayai proyek berdasarkan transaksi atau kontrak kerja.')]).replace('class="rw', 'style="margin-top:32px" class="rw') + '<div>'),
    [('jam', 'Mudah dan cepat', 'Proses pengajuan ringkas dan sederhana, agar modal kerja terpenuhi dengan cepat.'), ('tanpa-denda', 'Tidak ada denda', 'Tidak ada denda jika terjadi keterlambatan pembayaran.'), ('kubah', 'Sesuai syariah', 'Dikembangkan, dianalisis, dan disesuaikan dengan fatwa DSN MUI.')],
    [('Imbal hasil', 'Sesuai ketentuan yang berlaku dan dapat berubah sewaktu-waktu'), ('Angsuran', ul(['Umum: cicilan', 'Transaksional: cicilan atau dibayar di akhir tenor (lump sum)'])), ('Jenis agunan', ul(AG)), ('Akad', 'Murabahah, istishna, IMBT, MMQ, musyarakah, mudharabah')],
    ('5 langkah', 'pengajuan.', [('<b>1</b>', 'Persiapkan dokumen', DOK, ph('p1', 'Pemilik usaha kopi merapikan dokumen pengajuan di meja kerjanya')), ANALISIS, AKAD, CAIR, ('<b>5</b>', *BAYAR)]), F_UMUM,
    [('Berapa besar pokok pembiayaan yang bisa diajukan?', POKOK), ('Berapa lama tenor pembiayaan?', 'Maksimal 1 tahun untuk pembiayaan modal kerja.'), ('Jenis agunan apa saja yang bisa dijaminkan?', ul(AG)), ('Akad apa yang digunakan?', 'Murabahah, istishna, IMBT, MMQ, musyarakah, dan mudharabah.'),
     ('Apakah ada denda jika terlambat membayar?', DENDA), ('Risiko apa saja yang mungkin terjadi?', RISK), ('Apakah pengajuan ini dikenakan biaya?', BFAQ), ('Apakah pengajuan bisa ditolak?', TOLAK), ('Apakah pembiayaan ini sudah mengutamakan aspek syariah?', SYA)],
    'hijra-working-capital-financing-28-05-2024.pdf', [NX['i'], NX['a']],
    ('modal', 'Pemilik usaha roti mencatat persediaan di dapur produksinya', 'transparent 8%, #000 34%'))

fin('pembiayaan-investasi', 'Hijra Term Financing', 'Pembiayaan Investasi', 'Hijra Term Financing: pembiayaan jangka panjang untuk membeli aset, modernisasi, ekspansi, atau relokasi usaha.',
    ('Asetnya sekarang, <em>tumbuhnya panjang.</em>', 'Hijra Term Financing membantu usahamu membeli aset fisik, melakukan modernisasi, ekspansi, sampai relokasi dengan pembiayaan jangka panjang yang fleksibel.'),
    [('Pokok pembiayaan', 'Mulai Rp1.000.000<small>Sampai batas maksimal yang ditentukan bank</small>'), ('Tenor', 'Maksimal 5 tahun<small>Khusus sektor pendidikan maksimal 8 tahun</small>'), ('Grace period', 'Maksimal 6 bulan')],
    (('Untuk langkah', 'yang lebih besar.'), '<p>Pembiayaan barang modal yang diperlukan untuk aktivitas usaha atau investasi: rehabilitasi, modernisasi, ekspansi, atau relokasi tempat usaha.</p><p>Fasilitas ini diperuntukkan bagi kebutuhan usaha jangka panjang berupa pembelian aset fisik.</p>'),
    [('centang', 'Mudah beli aset', 'Penuhi kebutuhan investasi perusahaan untuk pembelian aset.'), ('tanpa-denda', 'Tidak ada denda', 'Hijra Bank tidak mengenakan denda apabila terjadi keterlambatan pembayaran.'), ('kubah', 'Sesuai syariah', 'Telah dikembangkan, dianalisis, dan disesuaikan dengan fatwa DSN MUI.')],
    [('Imbal hasil atau ujrah', 'Sesuai ketentuan yang berlaku dan dapat berubah sewaktu-waktu'), ('Angsuran', 'Cicilan'), ('Grace period', 'Maksimal 6 bulan atau disesuaikan dengan proyek yang dikerjakan'), ('Jenis agunan', ul(AG)), ('Akad', 'Murabahah, istishna, MMQ, IMBT, musyarakah, mudharabah')],
    ('5 langkah', 'pengajuan.', [('<b>1</b>', 'Persiapkan dokumen', DOK, ph('p1', 'Pemilik usaha kopi merapikan dokumen pengajuan di meja kerjanya')), ANALISIS, AKAD, CAIR, ('<b>5</b>', *BAYAR)]), F_UMUM + ['No. 27/DSN-MUI/III/2002 tentang Ijarah Muntahiyah Bit Tamlik'],
    [('Berapa besar pokok yang bisa diajukan?', POKOK), ('Berapa lama tenornya?', 'Maksimal 5 tahun, khusus sektor pendidikan maksimal 8 tahun. Grace period maksimal 6 bulan atau disesuaikan dengan proyek yang dikerjakan.'), ('Risiko apa saja yang mungkin terjadi?', RISK), ('Apakah pengajuan bisa ditolak?', TOLAK), ('Apakah pengajuan ini dikenakan biaya?', BFAQ)],
    'hijra-term-financing-28-05-2024.pdf', [NX['m'], NX['a']],
    ('investasi', 'Pemilik bengkel kayu di samping mesin potong barunya', 'transparent 34%, #000 50%'))

TEN = ['Akad plafon maksimal 12 bulan, dengan kelonggaran tarik (availability period) paling lama 6 bulan', 'Pembiayaan maksimal 6 bulan sejak pencairan']
fin('pembiayaan-anjak-piutang', 'Hijra Invoice Financing', 'Pembiayaan Anjak Piutang', 'Hijra Invoice Financing: ubah invoice menjadi arus kas lebih awal, penagihannya diurus Hijra Bank.',
    ('Invoice belum cair? <em>Kasmu tetap lancar.</em>', 'Hijra Invoice Financing mengurus penagihan piutangmu, dengan atau tanpa dana talangan, untuk transaksi perdagangan dalam maupun luar negeri.'),
    [('Pokok pembiayaan', 'Mulai Rp1.000.000<small>Sampai batas maksimal yang ditentukan bank</small>'), ('Tenor', 'Maksimal 6 bulan<small>Sejak pencairan, dengan akad plafon 12 bulan</small>'), ('Pembayaran', 'Di akhir tenor')],
    (('Piutang yang', 'bekerja untukmu.'), '<p>Pembiayaan dalam bentuk jasa pengurusan penagihan piutang berdasarkan bukti tagihan (invoice), baik disertai maupun tanpa talangan (qardh).</p><p>Fasilitas ini untuk nasabah yang memiliki tagihan kepada pihak ketiga (payor) dari transaksi perdagangan dalam atau luar negeri.</p>'),
    [('talangan', 'Arus kas lebih pasti', 'Kamu mendapat dana talangan sehingga likuiditas terjaga, dan piutangnya diurus Hijra.'), ('tanpa-denda', 'Tidak ada denda', 'Hijra Bank tidak mengenakan denda apabila terjadi keterlambatan pembayaran.'), ('kubah', 'Sesuai syariah', 'Telah dikembangkan, dianalisis, dan disesuaikan dengan fatwa DSN MUI.')],
    [('Imbal hasil atau ujrah', 'Sesuai ketentuan yang berlaku dan dapat berubah sewaktu-waktu'), ('Jangka waktu', ul(TEN)), ('Angsuran', 'Dibayar di akhir tenor (lump sum atau bullet payment)'), ('Jenis agunan', ul(('Dokumen invoice',) + AG)), ('Akad', 'Wakalah bil ujrah dan qardh')],
    ('6 langkah', 'pengajuan.', [('<b>1</b>', 'Persiapkan dokumen', DOK, ph('p1', 'Pemilik usaha kopi merapikan dokumen pengajuan di meja kerjanya')), ANALISIS, ('<b>3</b>', 'Akad', 'Akad wakalah bil ujrah untuk pengurusan dokumen, verifikasi, dan penagihan, serta akad qardh sebagai dana talangan.', ph('p3', 'Pemilik usaha menandatangani dokumen akad bersama relationship manager Hijra Bank')),
        ('<b>4</b>', 'Pencairan dana', 'Hijra Bank mencairkan dana talangan (qardh) kepadamu.', ph('p4', 'Pemilik usaha kopi di samping mesin sangrai baru dan karung biji kopi')), ('<b>5</b>', 'Verifikasi dan penagihan', 'Hijra Bank mengurus, memverifikasi, dan menagih payor sesuai jatuh tempo invoice.', ph('p6', 'Relationship manager Hijra Bank memeriksa tumpukan invoice satu per satu')), ('<b>6</b>', *BAYAR)]),
    ['No. 10/DSN-MUI/IV/2000 tentang Wakalah', 'No. 19/DSN-MUI/IV/2001 tentang Al-Qardh', 'No. 67/DSN-MUI/III/2008 tentang Anjak Piutang Syariah', 'No. 43/DSN-MUI/VIII/2004 tentang Ganti Rugi (Ta’widh)', 'No. 113/DSN-MUI/IX/2017 tentang Akad Wakalah bi Al-Ujrah', 'No. 129/DSN-MUI/VII/2019 tentang Biaya Riil sebagai Ta’widh Akibat Wanprestasi'],
    [('Mengapa memilih Hijra Invoice Financing?', 'Arus kas lebih pasti karena pengurusan, verifikasi, dan penagihan piutang dialihkan kepada Hijra Bank. Dana talangan (qardh) membuat likuiditas datang lebih cepat dan memperlancar siklus bisnismu.'), ('Berapa besar pokok yang bisa diajukan?', POKOK), ('Berapa lama tenornya?', ul(TEN)),
     ('Jenis agunan apa saja yang bisa dijaminkan?', ul(('Dokumen invoice',) + AG)), ('Akad apa yang digunakan?', 'Wakalah bil ujrah dan qardh.'), ('Apakah ada denda jika terlambat membayar?', DENDA), ('Risiko apa saja yang mungkin terjadi?', RISK), ('Apakah pengajuan ini dikenakan biaya?', BFAQ), ('Apakah pengajuan bisa ditolak?', TOLAK), ('Apakah pembiayaan ini sudah mengutamakan aspek syariah?', SYA)],
    'hijra-invoice-financing-28-05-2024.pdf', [NX['m'], NX['i']],
    ('anjak', 'Pengelola gudang berhijab memeriksa dokumen tagihan di samping tumpukan kardus', 'transparent 40%, #000 53%'))

# ================================================================ Hijra Home
FORM = 'https://hijra.id/form-ppr-hijra-home/'
W = ['Akta pendirian atau perubahan, jika usaha berupa PT atau CV', 'NPWP', 'TDP atau SIUP, dapat diganti dengan NIB', 'SITU atau SKDU', 'Dokumen perizinan lain sesuai bidang usaha', 'Laporan keuangan minimal 2 tahun terakhir. Untuk limit sampai Rp250 juta, boleh catatan atau bon penjualan', 'Laporan penjualan atau catatan transaksi 6 bulan terakhir', 'Rekening koran 6 bulan terakhir', 'SPT pajak tahun terakhir']
K = ['Slip gaji terakhir', 'Slip gaji pasangan, jika ada', 'Surat keterangan kerja dari perusahaan', 'Rekening koran 3 bulan terakhir', 'Laporan SPT atau PPh 21 terakhir, jika ada']
PR = ['Izin praktik profesi', 'NPWP', 'Bukti atau slip pembayaran customer', 'Rekening koran 6 bulan terakhir', 'SPT pajak tahun terakhir']
DD = ['NPWP', 'KTP, dan KTP pasangan jika ada', 'Kartu Keluarga', 'Akta nikah atau cerai, jika ada', 'Surat pisah harta, jika ada']
FAQS['pembiayaan-pemilikan-rumah'] = ('Hijra Home Financing', [
    ('Apakah ini sama dengan KPR?', 'Pembiayaan Pemilikan Rumah (Hijra Home) adalah program pembiayaan dari Hijra Bank untuk memfasilitasi nasabah memiliki hunian pribadi sesuai dengan syariat Islam.'),
    ('Akad apa yang digunakan?', 'Akad murabahah atau akad istishna’.'),
    ('Tipe rumah seperti apa yang bisa diajukan?', '<ul><li>Rumah ready stock ataupun indent untuk dijadikan hunian.</li><li>Untuk rumah pertama, kedua, dan seterusnya.</li></ul>'),
    ('Berapa saja tenor yang tersedia?', 'Mulai dari 1 sampai dengan 15 tahun.'),
    ('Berapa lama proses pengecekannya?', 'Informasi terkait pengajuan diberikan dalam waktu 7 hari kerja setelah kamu mengirim formulir.'),
    ('Bagaimana mekanisme pengajuannya?', '<ol><li>Temukan rumah idamanmu.</li><li>Isi form pengajuan yang telah kami sediakan.</li><li>Tunggu proses pengecekan oleh tim Hijra Bank.</li><li>Kamu akan dihubungi untuk kelanjutan prosesnya.</li><li>Setelah disetujui, buat akun Hijra Bank jika belum punya.</li></ol>'),
    ('Berapa biaya yang harus saya bayar per tahun?', 'Pembayaran disesuaikan dengan tenor pilihanmu. Kamu bisa menanyakan simulasi pembiayaan melalui tim Hijra Bank.'),
    ('Bagaimana jika ada keterlambatan pembayaran?', 'Hijra Bank tidak mengenakan denda keterlambatan. Namun keterlambatan akan berpengaruh terhadap SLIK nasabah. Kami akan mengingatkanmu secara berkala.'),
    ('Bagaimana jika nasabah gagal bayar?', 'Mekanisme terhadap nasabah yang gagal bayar atau wanprestasi dijelaskan lebih lanjut dalam dokumen akad.'),
    ('Bisakah Hijra Home dilunasi lebih cepat?', 'Bisa, minimal setelah 12 bulan angsuran berjalan. Hubungi Hijra Bank untuk mengetahui nominal terbaru yang harus dilunasi.')])
page('pembiayaan-pemilikan-rumah', 'Hijra Home Financing', 'Pembiayaan pemilikan rumah dengan cicilan tetap sampai lunas, limit Rp100 juta sampai Rp5 miliar, tenor hingga 15 tahun.', [
    hero_photo(P + 'tujuan-rumah-v5-2400.webp', 'Pasangan muda memegang kunci di depan rumah baru mereka', copy(
        'Pulang ke <em>rumah sendiri.</em>', 'Wujudkan rumah impianmu bersama Hijra Home. Cicilannya tetap sampai lunas, untuk karyawan maupun pengusaha.',
        btn('Ajukan Pembiayaan', FORM, ext=True), ('Lihat syaratnya', '#syarat')), op='36% 40%', iw='70%', size=(2400, 1340),
        srcset=f'{P}tujuan-rumah-v5-1400.webp 1400w, {P}tujuan-rumah-v5-2400.webp 2400w, {P}tujuan-rumah-v5-3840.webp 3840w'),
    sec(h2('Cicilan yang', 'tidak bikin kaget.') + cards([
        ('rumah-cepat', 'Cicilan tetap, proses mudah', 'Nominal angsuran sama sampai lunas. Terbuka untuk semua, baik karyawan maupun pengusaha.'),
        ('rumah-dp', 'Tanpa biaya tersembunyi', 'Bebas biaya admin, biaya asuransi hingga ratusan juta, biaya appraisal, hingga denda keterlambatan.'),
        ('rumah-syariah', 'Akad yang jelas', 'Menggunakan akad murabahah atau istishna’ yang sesuai syariat Islam.')])),
    sec(duo(h2('Syarat', 'pengajuan.') + '<p class="lead">Hijra Home tersedia untuk rumah di Jabodetabek, Serang, dan Cilegon.</p>', rows([('Limit pembiayaan', 'Rp100 juta sampai Rp5 miliar'), ('Jangka waktu', 'Maksimal 15 tahun'), ('Tipe properti', 'Rumah tapak'), ('Usia', '21 sampai 55 tahun'), ('Kewarganegaraan', 'Indonesia')]), stick=True), 'sec--sky', 'syarat'),
    fsteps('3 langkah', 'menuju&nbsp;rumahmu.', [
        ('<b>1</b>', 'Temukan rumah impianmu', 'Mantapkan pilihan rumahmu dan pastikan kamu telah memenuhi persyaratan. <a href="#syarat">Lihat syaratnya</a>', ph('k1', 'Pasangan suami istri melihat-lihat ruang tamu rumah baru yang masih kosong')),
        ('<b>2</b>', 'Ajukan pembiayaan', 'Siapkan dokumen yang diperlukan untuk mempermudah mengisi form pengajuan. <a href="#dokumen">Lihat dokumennya</a>', ph('k2', 'Pasangan suami istri menyiapkan dokumen pengajuan di meja makan')),
        ('<b>3</b>', 'Buat akun Hijra', 'Unduh aplikasi dan daftarkan dirimu di Hijra Bank. <a href="#unduh">Unduh Hijra Bank</a>', ph('k3', 'Pasangan suami istri di sofa mendaftar di aplikasi lewat ponsel'))]),
    sec(duo(h2('Dokumen', 'yang&nbsp;disiapkan.') + '<p class="lead">Dokumen data diri berlaku untuk semua. Dokumen pekerjaan menyesuaikan profesimu.</p>', f'''<h3 class="sub">Data diri</h3><div style="margin:14px 0 48px">{checks(DD)}</div><h3 class="sub" style="margin-bottom:16px">Data pekerjaan</h3>
      <div data-tabs><div class="tabs" role="tablist" aria-label="Jenis pekerjaan">{"".join(f'<button role="tab" type="button" id="t-{i}" aria-controls="p-{i}">{t}</button>' for i, t in enumerate(["Karyawan", "Wiraswasta", "Profesional"]))}</div>
      {"".join(f'<div data-panel role="tabpanel" id="p-{i}" aria-labelledby="t-{i}" style="margin-top:20px">{checks(x)}</div>' for i, x in enumerate([K, W, PR]))}</div>''', stick=True), id='dokumen'),
    faq_sec(FAQS['pembiayaan-pemilikan-rumah'][1], more='#pembiayaan-pemilikan-rumah'),
    riplay('financing/hijra-home-financing-28-05-2024.pdf', 'Hijra Home'),
    contact('Sudah punya', 'rumah impian?', f'Isi <a href="{FORM}" target="_blank" rel="noopener" style="color:#fff;text-decoration:underline;text-underline-offset:4px">form pengajuan Hijra Home</a>, atau tanyakan simulasinya lewat telepon.'),
    download('Siapkan akunmu', 'dari sekarang.')], )

# ================================================================ Rekening Bisnis
FAQS['hijra-for-business'] = ('Rekening Bisnis', [
    ('Bagaimana cara membuka rekening bisnis?', 'Jika sudah memiliki rekening Hijra Bank, kamu hanya perlu mengisi informasi bisnis seperti nama, alamat, dan kisaran pendapatan, tanpa registrasi dari awal.'),
    ('Apakah rekening pribadi berubah menjadi rekening bisnis?', 'Tidak. Dalam satu aplikasi kamu memiliki dua akun rekening berbeda: satu untuk keuangan bisnis dan satu untuk kebutuhan pribadi. Rekening pribadi dibuat lebih dulu.'),
    ('Apakah saya perlu memasang aplikasi yang berbeda?', 'Tidak perlu. Cukup satu aplikasi Hijra Bank untuk keperluan pribadi dan bisnismu.'),
    ('Apakah membutuhkan KTP untuk membuka rekening bisnis?', 'Jika sudah mendaftar rekening pribadi Hijra Bank, kamu tidak perlu mengunggah KTP lagi.'),
    ('Apakah bisnis saya harus terdaftar legalitasnya?', 'Tidak perlu. Kamu bisa membuka rekening bisnis dengan mudah tanpa dokumen apa pun.'),
    ('Pelaku usaha seperti apa yang bisa menjadi nasabah?', 'Semua tipe usaha milik individu, baik yang terdaftar maupun tidak terdaftar secara legal, dan individu yang baru memiliki rencana bisnis.'),
    ('Apakah ada biaya membuka rekening bisnis?', 'Tidak ada biaya apa pun.'),
    ('Bagaimana ketentuan menabungnya?', '<ul><li>Tidak ada minimum deposit</li><li>Tidak ada biaya admin</li><li>Tidak ada minimum nominal tabungan</li><li>Tidak ada biaya penutupan akun</li><li>Tidak ada biaya rekening pasif</li><li>Transfer ke bank lain Rp6.500 untuk beberapa transfer pertama sesuai promo yang berlaku, selanjutnya Rp7.500</li></ul>'),
    ('Jenis akad apa yang digunakan?', 'Akad wadiah, yaitu akad titipan murni dari nasabah ke bank.'),
    ('Bagaimana cara masuk ke rekening bisnis saya?', '<ol><li>Di bagian atas Beranda, klik Hijra ID. Akan muncul pilihan Rekening Pribadi dan Rekening Bisnis.</li><li>Klik Rekening Bisnis.</li><li>Rekening otomatis berpindah.</li></ol>'),
    ('Apakah partner bisnis bisa mengakses rekening yang sama?', 'Untuk saat ini rekening bisnis hanya dapat diakses oleh satu perangkat. Demi keamanan, jangan membagi akses rekening ke pihak lain.'),
    ('Apakah rekening bisnis dan pribadi bisa dipisahkan identitasnya?', 'Untuk saat ini keduanya merupakan satu identitas yang sama, sehingga belum dapat digunakan secara terpisah.'),
    ('Apa saja fitur Rekening Bisnis?', '<ul><li>Hijra Box untuk mengatur anggaran dan dana tabungan bisnis</li><li>Grafik alur kas untuk memantau transaksi bisnis dengan cepat</li><li>Export data transaksi ke Excel untuk pembukuan</li></ul>'),
    ('Berapa lama riwayat transaksi yang bisa diunduh?', 'Maksimal 1 tahun terakhir.'),
    ('Mengapa nama pengirim yang muncul adalah Bank Danamon?', 'Sesuai regulasi, Hijra Bank bekerja sama dengan Bank Danamon sebagai bank jangkar untuk proses penyaluran uang. Transfer dari beberapa bank juga disalurkan melalui Bank Danamon.'),
    ('Bisakah transfer dari akun pribadi ke rekening bisnis?', 'Bisa, dan begitu pun sebaliknya.'),
    ('Apakah dana bisa ditarik tunai?', 'Untuk saat ini tarik tunai rekening bisnis hanya dapat dilakukan melalui kantor Hijra Bank.'),
    ('Bagaimana cara menutup rekening bisnis?', 'Silakan hubungi customer service Sahabat Hijra untuk informasi lebih lanjut.')])
B = '../halaman/assets/bisnis/'
zz = [('transaction-record', 'Layar unduh data transaksi', 'Catatan keuangan, beres sendiri', 'Tidak perlu lagi mencatat setiap transaksi secara manual. Unduh data keuanganmu dalam format Excel untuk laporan, proposal kerja sama, dan urusan bisnis lainnya.', ['Catat dengan mudah lewat handphone', 'Rapi dalam tabel', 'Unduh dan edit dengan mudah']),
      ('business-flow', 'Grafik alur kas mingguan', 'Lihat arah uangnya', 'Pantau kas masuk dan keluar untuk melihat bagaimana performa bisnismu.', ['Grafik transaksi mudah dipahami', 'Untung dan rugi terpantau setiap hari', 'Hasil strategi penjualanmu terlihat jelas']),
      ('hijra-box', 'Saldo dan Hijra Box untuk bisnis', 'Modal dan belanja, terpisah', 'Jangan sampai modal bahan baku tercampur dengan pengeluaran. Pisahkan dana sesuai setiap kebutuhan dengan Hijra Box.', ['Kelola modal dengan mudah', 'Pantau hasil penjualan', 'Mudah pasang target omzet bisnis'])]
page('hijra-for-business', 'Rekening Bisnis', 'Pisahkan uang usaha dan uang pribadi dalam satu aplikasi Hijra Bank, tanpa surat izin usaha.', [
    hero_baru('bisnis', 'Pemilik toko berhijab mengecek ponsel di samping paket siap kirim', copy('Uang usaha, <em>punya rumah sendiri.</em>', 'Catat, atur, dan analisis keuangan bisnismu, terpisah dari rekening pribadi. Semuanya di satu aplikasi Hijra Bank.',
                    btn('Buka Rekening Bisnis', '#unduh'), ('Lihat fiturnya', '#fitur')), 'transparent 35%, #000 50%'),
    facts_row([('Waktu buka rekening', '3 menit<small>Dari aplikasi, tanpa unggah dokumen</small>'), ('Surat izin usaha', 'Tidak perlu'), ('Biaya admin bulanan', 'Tidak ada'), ('Nama rekening', 'HijraBiz ID<small>Mencerminkan brand bisnismu</small>')]),
    sec(duo(h2('Baru merintis pun', 'bisa daftar.'), rows([('Siapa aja bisa daftar', 'Punya bisnis atau baru merintis, kamu bisa daftar tanpa surat izin usaha.'), ('Buka rekening cuma 3 menit', 'Buka rekening bisnis melalui aplikasi dengan cepat, tanpa unggah dokumen.'), ('Akses mudah di Hijra Bank', 'Rekening bisnis dan rekening pribadimu ada di satu aplikasi.'), ('Tunjukkan brand bisnismu', 'Namai rekeningmu dengan HijraBiz ID yang mencerminkan brand bisnismu.')]), stick=True)),
    sec(h2('Cerita sukses bisnismu', 'dimulai dari sini.') + '<div class="zz">' + ''.join(
        f'<article><div class="zz__v rv"><img src="{B}{i}.webp" alt="{a}" width="474" height="510" loading="lazy"></div><div class="rv"><h3 class="h2 h2--s">{t}</h3><p>{p}</p><ul class="ticks">{"".join(f"<li>{x}</li>" for x in l)}</ul></div></article>' for i, a, t, p, l in zz) + '</div>', 'sec--tight', 'fitur'),
    faq_sec(FAQS['hijra-for-business'][1], more='#hijra-for-business'),
    nexts([('pembiayaan-modal-kerja', 'Modal Kerja', 'Penuhi kebutuhan satu siklus usaha'), ('pembiayaan-investasi', 'Pembiayaan Investasi', 'Beli aset dan ekspansi'), ('pembiayaan-anjak-piutang', 'Anjak Piutang', 'Cairkan invoice lebih awal')], ('Dukungan lain', 'untuk usahamu.'), ''),
    download('Rintis bisnismu', 'hari ini.')], )
