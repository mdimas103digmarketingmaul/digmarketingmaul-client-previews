"""Isi artikel Deposito 10% (hijra.id, dibaca 17 Des 2026). Dua tabel aslinya berupa gambar, di sini jadi tabel HTML."""
from lib import table

SIM = [('5 juta', '33.333', '200.000', '400.000'), ('50 juta', '333.333', '2.000.000', '4.000.000'), ('100 juta', '666.667', '4.000.000', '8.000.000'),
       ('150 juta', '1.000.000', '6.000.000', '12.000.000'), ('200 juta', '1.333.333', '8.000.000', '16.000.000'), ('250 juta', '1.666.667', '10.000.000', '20.000.000'),
       ('300 juta', '2.000.000', '12.000.000', '24.000.000'), ('350 juta', '2.333.333', '14.000.000', '28.000.000'), ('400 juta', '2.666.667', '16.000.000', '32.000.000'),
       ('450 juta', '3.000.000', '18.000.000', '36.000.000'), ('500 juta', '3.333.333', '20.000.000', '40.000.000')]
BAND = [('Hijra Deposito Spesial BIK 10% p.a.*', '8,00%', '+Rp8.000.000'), ('Hijra DepoBox Max 9% p.a.*', '7,563%', '+Rp7.563.000'), ('Hijra DepoBox Plus 8% p.a.*', '6,40%', '+Rp6.400.000'),
        ('ORI / Sukuk Negara', '6,12–6,30%', '+Rp6,12–6,30 juta'), ('Deposito Bank Umum', '2,20–2,40%', '+Rp2,20–2,40 juta'), ('Saham Blue Chip (LQ45)', '−3,5%', '−Rp3,50 juta')]


def tbl(*a, **k):
    return table(*a, c=False, **k).replace('class="tb rv"', 'class="tb tb--a"')


def dl(rows):
    return '<dl class="ar__dl">' + ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in rows) + '</dl>'


CTA = 'https://hijrabank.go.link/jeHJy'
TOC = [('d1', 'Sekilas program'), ('d2', 'Simulasi bagi hasil'), ('d3', 'Dibandingkan instrumen lain'), ('d4', 'Siapa yang bisa ikut'), ('d5', 'Tenor dan nisbah'), ('d6', 'Ketentuan penempatan'), ('d7', 'Cara buka deposito'), ('d8', 'Akad dan fatwa')]
BODY = f'''
<p>Menuju tahun 2027, mimpi keluarga mana yang ingin kamu wujudkan lebih dulu? Pendidikan anak, rumah impian, atau umrah bersama orang tersayang?</p>
<p>Agar tujuan keluarga lebih cepat tercapai, Deposito Spesial Hijra Bank hadir kembali dengan indikasi bagi hasil setara hingga <strong>10% p.a.*</strong> serta pilihan tenor <strong>6 atau 12 bulan</strong>. Pilih jangka waktu yang sesuai untuk dana yang sudah kamu siapkan, agar rencana keluarga semakin terarah.</p>
<p>Melalui program ini, saatnya mulai konsisten kunci dana hingga jatuh tempo agar bisa fokus pada tujuan keuangan. Mulai dari Rp5 juta, saatnya kamu tumbuhkan dana di Deposito 10% di Hijra Bank app.</p>
<h2 id="d1">Sekilas program</h2>
<p>Program Deposito Online 10% Spesial Bulan Inklusi Keuangan Oktober 2026 adalah program deposito online dengan bagi hasil setara eq. rate 10% p.a. Dana nasabah ditempatkan untuk jangka waktu tertentu dan memperoleh bagi hasil sesuai nisbah setiap bulannya melalui Hijra App.</p>
<ul class="ar__f"><li><span>Bagi hasil setara hingga</span><b>10% p.a.*</b></li><li><span>Tenor</span><b>6 atau 12 bulan</b></li><li><span>Penempatan mulai</span><b>Rp5 juta</b></li></ul>
<p class="ar__n">*Indikasi bagi hasil ini merupakan riwayat performa bisnis Hijra Bank dan bukan merupakan proyeksi ke masa yang akan datang.</p>
<h2 id="d2">Simulasi bagi hasil</h2>
<p>Simulasi penempatan Deposito 10% Spesial BIK setelah potong pajak sesuai ketentuan, dengan indikasi bagi hasil setara 10% p.a.*</p>
{tbl(['Penempatan (Rp)', 'Bersih per bulan (Rp)', 'Akumulasi 6 bulan (Rp)', 'Akumulasi 12 bulan (Rp)'], SIM, hi=3, cap='Simulasi bagi hasil bersih Deposito 10% dalam rupiah')}
<p class="ar__n">*Simulasi net setelah pajak. Syarat dan ketentuan berlaku.</p>
<h2 id="d3">Dibandingkan instrumen lain</h2>
<p>Perbandingan indikasi imbal hasil bersih setelah pajak untuk simulasi dana Rp100 juta, setara 12 bulan.</p>
{tbl(['Instrumen', 'Net setara per tahun', 'Hasil bersih'], BAND, hi=2, cap='Perbandingan hasil bersih setelah pajak untuk dana Rp100 juta')}
<div class="ar__cek"><b>Kenali cara kerja bagi hasil Deposito Hijra</b><ul><li>Dana dikelola dengan akad mudharabah dan disalurkan ke sektor produktif, termasuk UKM.</li><li>Simpanan dijamin LPS hingga Rp2 miliar per nasabah per bank, sesuai syarat dan ketentuan berlaku.</li><li>Imbal hasil menggunakan sistem nisbah/bagi hasil, sehingga berbeda dari bunga tetap bank umum.</li></ul></div>
<h2 id="d4">Siapa yang bisa ikut</h2>
<p>Nasabah yang berhak mengikuti program adalah <strong>seluruh nasabah Hijra Bank</strong>, dengan kriteria berikut.</p>
<h3>Nasabah baru</h3>
<p>Seluruh nasabah yang baru melakukan pembukaan rekening (CIF) selama periode promo berlangsung. Dana yang disetorkan dihitung sebagai <em>absolute fresh fund</em> karena memiliki nilai historis rata-rata harian bulan sebelumnya sebesar Rp0.</p>
<h3>Nasabah eksisting</h3>
<p>Seluruh nasabah lama yang melakukan top-up dana <em>fresh fund</em>, tanpa melihat batasan total saldo awal, status kepemilikan deposito aktif sebelumnya, maupun riwayat penempatan produk. Kelayakan dana dihitung dengan formula net growth:</p>
<p class="ar__r">Total saldo saat ini – SRR bulan lalu&nbsp;&gt;&nbsp;0</p>
<p class="ar__n">SRR bulan lalu adalah saldo rata-rata harian pada bulan kalender tepat sebelum bulan dilakukannya penempatan Deposito 10% Spesial Bulan Inklusi Keuangan.</p>
<h2 id="d5">Tenor dan nisbah</h2>
{tbl(['Tenor', 'Nisbah nasabah', 'Estimasi bagi hasil yang akan didistribusikan**'], [('6&nbsp;bulan', '61%', '10,20%'), ('12&nbsp;bulan', '61%', '10,20%')], hi=2, cap='Tenor, nisbah, dan estimasi bagi hasil')}
<p class="ar__n">*Merupakan estimasi bagi hasil yang akan didapatkan oleh nasabah dan dapat berubah sewaktu-waktu sesuai dengan pendapatan dan ketentuan bank (berdasarkan performa bank per September 2026).<br>**Angka nisbah, estimasi bagi hasil, serta tanazul haq merupakan perhitungan dari bank dan dapat berubah sewaktu-waktu.</p>
<h2 id="d6">Ketentuan penempatan</h2>
{dl([('Nominal', 'Rp5.000.000 sampai Rp500.000.000'),
     ('Batas per nasabah', 'Boleh memiliki lebih dari 1 Box Deposito Online 10% Spesial BIK, dengan total penempatan maksimal Rp500.000.000 per CIF'),
     ('Pembagian bagi hasil', 'Setiap ulang bulan selama periode deposito'),
     ('Saat jatuh tempo', 'Dicairkan otomatis ke rekening utama. Pokok tidak diperpanjang otomatis (Non ARO)'),
     ('Sebelum jatuh tempo', 'Tidak dapat dicairkan, dan tombol pencairan tidak tersedia di Hijra App'),
     ('Rekening', 'Sumber dana dan pencairan bagi hasil menggunakan rekening Hijra utama (Main Box/Tabungan)'),
     ('Pajak', '20% dari nilai bagi hasil untuk jumlah deposito dan tabungan lebih dari Rp7.500.000, sesuai ketentuan pajak yang berlaku')])}
<h2 id="d7">Cara buka deposito</h2>
<h3>Belum punya rekening Hijra</h3>
<ol><li>Unduh aplikasi Hijra Bank, lakukan registrasi, lalu kirim identitas untuk proses <em>Know Your Customer</em> (KYC) oleh bank.</li><li>Setelah terverifikasi, kamu bisa menempatkan dana deposito untuk menikmati Promo Deposito 10% Spesial BIK.</li></ol>
<h3>Sudah punya rekening Hijra</h3>
<ol><li>Masuk ke aplikasi dengan akun Hijra yang telah terverifikasi.</li><li>Pilih fitur <em>Deposito Online Spesial BIK 10%</em> di dashboard utama aplikasi.</li><li>Tentukan tenor (6 atau 12 bulan) dan nominal (minimal Rp5 juta, maksimal Rp500 juta).</li><li>Baca Ringkasan Informasi Produk dan Layanan (RIPLAY) yang menampilkan detail produk, tenor, nisbah bagi hasil, serta syarat dan ketentuan.</li><li>Periksa konfirmasi akhir berisi detail penempatan, estimasi imbal hasil, dan jatuh tempo.</li><li>Setujui syarat dan ketentuan secara online.</li><li>Dana dari rekening utama (Tabungan) otomatis dikunci dan dipindahkan ke rekening deposito, lalu rekening deposito online kamu aktif.</li><li>Bukti penempatan tersedia di aplikasi berupa Advis Deposito Online.</li><li>Dana dikelola bank hingga jatuh tempo, lalu dikembalikan ke rekening sumber dana (Wadiah) beserta bagi hasilnya, setelah dipotong pajak 20% dari bagi hasil.</li></ol>
<h2 id="d8">Akad dan fatwa</h2>
<p>Akad yang digunakan adalah Deposito Online Mudharabah Mutlaqah. Program ini mengacu kepada:</p>
<ul><li>Fatwa DSN-MUI No. 03/DSN-MUI/IV/2000 tentang Deposito.</li><li>Fatwa DSN-MUI No. 87/DSN-MUI/XII/2012 tentang Metode Perataan Penghasilan (Income Smoothing) Dana Pihak Ketiga.</li><li>Fatwa DSN-MUI No. 115/DSN-MUI/IX/2017 tentang Akad Mudharabah.</li></ul>
<aside class="ar__sf"><h3>Kuota promo terbatas</h3><p>Program spesial ini hanya berlaku selama periode Bulan Inklusi Keuangan dan bisa ditutup sewaktu-waktu jika kuota penempatan telah terpenuhi.</p><div><a class="btn btn--white" href="{CTA}" target="_blank" rel="noopener">Buka Deposito Sekarang</a><a class="btn btn--line" href="../deposito/">Lihat Deposito Hijra</a></div></aside>
'''
