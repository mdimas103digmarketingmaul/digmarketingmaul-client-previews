"""QRIS Soundbox Syariah Hijra x Netzme.
Sumber: artikel Hijra "QRIS Soundbox Syariah Hijra x Netzme untuk Kemudahan Transaksi UMKM" (diperbarui 2 Okt 2026)
dan S&K paket Basic, Dynamic, Pro (hijrabank.id/SoundboxSyariah...). Dibaca 17 Des 2026."""
from lib import *
from layanan import page, FAQS

FORM = 'https://hijrabank.id/QRISHijranetzme'
SNK = 'https://hijrabank.id/SoundboxSyariah'
WA = 'https://wa.me/6285353729815'
DEV = '<img src="../halaman/assets/foto/soundbox-depan.webp" alt="{}" width="800" height="1438" loading="lazy">'

FAQS['qris-soundbox'] = ('QRIS Soundbox', [
    ('Bagaimana kalau belum punya rekening Hijra Bank?', 'Buka dulu rekeningnya lewat aplikasi Hijra Bank. Setelah itu, kamu bisa memakai salah satu Hijra Box sebagai rekening merchant, jadi uang usaha terpisah dari rekening utamamu.'),
    ('Apakah merchant di luar Jabodetabek bisa mendaftar?', '<p>Bisa. Perangkat dikirim langsung ke alamatmu lewat logistik partner. Merchant di Jabodetabek juga bisa mengambilnya di kantor Hijra Bank.</p><p>Biaya pengiriman ditanggung merchant.</p>'),
    ('Apakah yayasan atau badan usaha bisa mendaftar?', 'Belum. Saat ini QRIS Soundbox Syariah baru tersedia untuk merchant individu.'),
    ('Berapa lama sampai perangkatnya dikirim?', 'Maksimal 6–7 hari kerja setelah biaya pendaftaran diterima.'),
    ('Kapan uang penjualan masuk ke rekening?', '<p>Setiap hari sekitar pukul 14.00–15.00 WIB, otomatis, dengan minimal pencairan Rp50.000. Yang dicairkan adalah transaksi sampai pukul 23.00 WIB sehari sebelumnya.</p><p>Merchant Hijra Bank tidak dikenakan biaya tarik dana.</p>'),
    ('Di mana bisa melihat riwayat transaksi?', 'Di aplikasi Toko Netzme untuk Android dan iOS. Di sana kamu bisa memantau transaksi dan status penarikan dana.'),
    ('Apa bedanya Saldo Toko dan Saldo Agent di aplikasi Toko Netzme?', 'Saldo Toko adalah hasil transaksi QRIS yang otomatis masuk ke rekening Hijra. Saldo Agent dipakai untuk transaksi di aplikasi Netzme.'),
    ('Soundbox tidak berbunyi, harus bagaimana?', '<ol><li>Pastikan perangkat menyala dan sinyalnya stabil.</li><li>Tekan tombol M untuk menyegarkan koneksi.</li><li>Jika masih tidak berbunyi, hubungi customer service Netzme atau Hijra Bank.</li></ol>'),
    ('Bagaimana kalau perangkatnya rusak?', '<p>Garansi berlaku 1 tahun untuk 1 kali perbaikan, selama kerusakan bukan karena kelalaian pengguna. Perangkat dikembalikan dulu untuk dicek, lengkap dengan segel SIM card yang masih terpasang.</p><p>Kerusakan karena kelalaian pengguna dikenakan biaya.</p>')])

hero = f'''    <section class="sbx sbh">
      <div class="sbx__art" data-pr-art>
        <div class="sbx__scr" aria-hidden="true"><div class="rc rc--pr" data-pr-screen></div></div>
        <img class="sbx__img" src="../home/assets/photo/produk-soundbox-v5.webp" alt="QRIS Soundbox Syariah Hijra × Netzme di samping ponsel yang menampilkan bukti pembayaran QRIS" width="2400" height="1340" fetchpriority="high">
        <div class="sbx__bubble" data-sb aria-hidden="true"><i></i><span>Pembayaran diterima</span><b data-sb-amt>Rp25.000</b></div>
      </div>
      <div class="w sbx__grid">
        <div class="sbh__copy">
          <p class="sbx__by"><img src="../home-exploration/shared/assets/brand/hijra-logo.png" alt="Hijra Bank" width="74" height="35"><span aria-hidden="true">×</span><img class="sbx__nzl" src="../home/assets/photo/netzme-logo.webp" alt="Netzme" width="480" height="138"></p>
          <h1 class="hero__t">Pembayaran masuk, <em>kasir langsung dengar.</em></h1>
          <p class="hero__lead">QRIS Soundbox Syariah menyebutkan setiap pembayaran QRIS yang berhasil, lalu dananya masuk otomatis ke rekening Hijra usahamu.</p>
          <div class="hero__cta">{btn('Daftar Sekarang', FORM, ext=True)}<a class="hero__more" href="#paket">Lihat paket</a></div>
        </div>
      </div>
    </section>'''

fitur = sec(f'''<div class="duo duo--mid"><figure class="sbf rv"><img src="../halaman/assets/foto/soundbox-kafe.webp" alt="Pemilik kafe berhijab menyerahkan kopi kepada pelanggan, QRIS Soundbox Syariah berdiri di meja kasir" width="1500" height="1500" loading="lazy"></figure><div>'''
    + h2('Kasir fokus', 'melayani.') + rows([
        ('Tidak perlu memotret bukti bayar', 'Pembayaran yang berhasil langsung terdengar, jadi kasir tidak perlu mengecek ponsel pelanggan.'),
        ('Punya rekening sendiri', 'Pilih salah satu Hijra Box sebagai rekening merchant. Uang usaha terpisah dari uang pribadi.'),
        ('Terpantau dari ponsel', 'Transaksi dan status penarikan dana bisa dilihat di aplikasi Toko Netzme.'),
        ('Tetap bunyi saat listrik padam', 'Baterai penuh bertahan sampai sekitar 4 hari. Isi ulangnya pakai kabel USB-C.')]) + '</div></div>')

cair = sec(h2('Jualan hari ini,', 'cair besok siang.') + '''<figure class="sbw rv"><img src="../halaman/assets/foto/soundbox-warung-2560.webp" srcset="../halaman/assets/foto/soundbox-warung-1200.webp 1200w, ../halaman/assets/foto/soundbox-warung-2560.webp 2560w" sizes="(max-width: 860px) 130vw, 1300px" alt="Pemilik warung kelontong membungkus belanjaan pelanggan, QRIS Soundbox Syariah ada di meja kasir" width="2560" height="1429" loading="lazy"></figure><ol class="cr rv">
      <li><b>Hari ini</b><h3>Sampai 23.00 WIB</h3><p>Semua pembayaran QRIS terkumpul di Saldo Toko.</p></li>
      <li><b>Besok</b><h3>14.00–15.00 WIB</h3><p>Dananya masuk otomatis ke rekening Hijra, tanpa biaya tarik dana.</p></li>
      <li><b>Setelah itu</b><h3>Siap diputar lagi</h3><p>Bayar supplier, belanja stok, atau bagi ke Hijra Box dari aplikasi Hijra Bank.</p></li>
    </ol><p class="cr__n">Minimal pencairan Rp50.000 per hari. Transaksi setelah pukul 23.00 WIB ikut pencairan berikutnya.</p>''', 'sec--tight')

sk = lambda p: f'<a class="more" style="margin:0" href="{SNK}{p}" target="_blank" rel="noopener" aria-label="Syarat dan ketentuan paket {p}">Baca S&amp;K <span aria-hidden="true">→</span></a>'
paket = sec(h2('Tiga paket,', 'pilih sesuai usahamu.') + '<div class="pk">' + table(
    ['Paket', 'Biaya pendaftaran', 'Paket data per bulan', 'Biaya pendaftaran kembali jika', 'Ketentuan'],
    [('Basic', 'Rp100.000', 'Rp15.000', 'Transaksi mencapai Rp150 juta dalam 3 bulan', sk('Basic')), ('Dynamic', 'Rp180.000', 'Rp20.000', 'Transaksi mencapai Rp150 juta dalam 3 bulan', sk('Dynamic')),
     ('Pro', 'Rp350.000', 'Rp30.000', 'Transaksi mencapai Rp300 juta dalam 3 bulan', sk('Pro'))], hi=9, cap='Perbandingan paket QRIS Soundbox Syariah') + '</div>'
    + '''<div class="pk__n rv"><p><b>MDR 0% untuk transaksi sampai Rp100.000.</b> Di atas itu berlaku tarif MDR sesuai kategori merchant. MDR adalah biaya layanan QRIS yang ditetapkan Bank Indonesia dan dapat berubah.</p>
      <p>Biaya paket data mulai dihitung 30 hari setelah aktivasi dan dipotong dari saldo di aplikasi Toko Netzme.</p></div>''', 'sec--sky', 'paket')

# Preview 1 (22 Dec 2026): real photos instead of 3D art, from the Magnific page "Revisi 05 — Foto langkah non-3D".
# Step 4 is "Langkah 4 v5" (box only, edited from step 3); step 5 is the existing cashier photo.
F = '../halaman/assets/foto/'
cara = steps_foto('5 langkah', 'sampai siap di kasir.', [
    ('Siapkan rekening Hijra', 'Unduh aplikasi Hijra Bank, buka rekening, lalu buat Hijra Box khusus untuk usahamu.', F + 'langkah-sb-1.webp', 'Pemilik kafe berhijab duduk di ujung meja kasir sebelum kafe buka, tersenyum melihat ponselnya', '50% 40%'),
    ('Isi formulir', f'Lengkapi data diri dan data usaha di <a href="{FORM}" target="_blank" rel="noopener">formulir pendaftaran</a>, lalu bayar biaya pendaftaran dari invoice yang dikirim ke emailmu.', F + 'langkah-sb-2.webp', 'Pemilik kafe berhijab mengisi formulir pendaftaran di laptop, di meja dekat jendela', '50% 40%'),
    ('Tunggu verifikasi', 'Datamu diperiksa dan dikonfirmasi bila perlu. Prosesnya maksimal 7 hari kerja.', F + 'langkah-sb-3.webp', 'Pemilik kafe berhijab menuang susu ke kopi sambil melirik ponsel di meja kasir', '50% 40%'),
    ('Terima perangkatnya', 'Soundbox yang sudah aktif dikirim ke alamatmu, atau diambil di kantor Hijra Bank untuk area Jabodetabek.', F + 'langkah-sb-4.webp', 'Pemilik kafe berhijab membuka kardus berisi perangkat yang baru tiba di meja kasir', '50% 40%'),
    ('Pakai di kasir', 'Nyalakan, taruh di meja kasir, dan mulai terima pembayaran QRIS.', F + 'soundbox-kafe.webp', 'Pemilik kafe melayani pelanggan, QRIS Soundbox Syariah di meja kasir', '62% 50%')], 'sb-st')

siap = sec(duo(h2('Yang perlu', 'disiapkan.') + checks(['KTP dan foto selfie dengan KTP', 'Foto usaha atau produk yang sesuai dengan nama toko', 'Nomor HP aktif untuk menerima OTP lewat SMS', 'Alamat email, karena invoice dikirim ke sana', 'Nomor rekening Hijra Bank', 'NPWP, jika di atas Rp50 juta']).replace('class="ls', 'style="margin-top:36px" class="ls'),
    h2('Sebelum', 'mendaftar.') + rows([('Untuk merchant individu', 'Yayasan dan badan usaha belum bisa mendaftar.'), ('Bayar dalam 24 jam', 'QRIS pada invoice berlaku 1×24 jam. Lewat dari itu, permohonan batal otomatis.'),
        ('Perangkat dipinjamkan', 'Soundbox milik Netzme, dipinjamkan dengan akad ‘ariyah, dan dikembalikan utuh jika sudah tidak dipakai.'), ('Jaga segelnya', 'Jangan melepas segel atau SIM card di dalam perangkat.')]).replace('class="rw', 'style="margin-top:36px" class="rw')).replace('class="duo"', 'class="duo duo--eq"'), id='syarat')

tanya = contact('Masih ragu', 'pilih paket?', 'Ceritakan usahamu, tim kami bantu pilihkan paket dan dampingi pendaftarannya.').replace(
    '<dl class="rw rv">', f'<dl class="rw rv"><div><dt>WhatsApp</dt><dd><a href="{WA}" target="_blank" rel="noopener">0853-5372-9815</a>, tim Funding Hijra Bank</dd></div>', 1)

page('qris-soundbox', 'QRIS Soundbox Syariah', 'QRIS Soundbox Syariah Hijra × Netzme: setiap pembayaran QRIS langsung terdengar di kasir, dananya masuk otomatis ke rekening Hijra usahamu.', [
    hero,
    facts_row([('Biaya pendaftaran', 'Mulai Rp100.000'), ('MDR', '0%<small>Untuk transaksi sampai Rp100.000</small>'), ('Tarik dana', 'Otomatis, gratis<small>Ke rekening Hijra setiap hari</small>'), ('Baterai', 'Sekitar 4 hari<small>Tanpa listrik, saat terisi penuh</small>')]),
    fitur, cair, paket, cara, siap, faq_sec(FAQS['qris-soundbox'][1], more='#qris-soundbox'),
    tanya,
    nexts([('hijra-for-business', 'Rekening Bisnis', 'Pisahkan uang usaha dan pribadi'), ('pembiayaan-modal-kerja', 'Modal Kerja', 'Penuhi kebutuhan satu siklus usaha'), ('qris', 'QRIS', 'Bayar langsung dari Hijra Box')], ('Dukungan lain', 'untuk usahamu.'), ''),
    download('Buka rekeningnya', 'dulu, yuk.')], nav='nav')
