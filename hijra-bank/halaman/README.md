# Halaman turunan Hijra Bank

Generator untuk 28 halaman yang dibuka dari navbar. `home/`, `qris/`, dan `ekosistem/` ditulis tangan; generator hanya memperbarui link menu dan footer di ketiganya.

    python3 halaman/build/build.py

- `build/lib.py`: kerangka halaman dan komponen. Navbar, footer, dan bagian unduh diambil dari `qris/index.html`. Naikkan `VER` setiap CSS/JS berubah.
- `build/layanan.py`: 12 halaman produk beserta FAQ-nya. FAQ ini juga dipakai halaman `faq/`.
- `build/soundbox.py`: halaman QRIS Soundbox Syariah. Sumber angka dan ketentuan tertulis di awal file.
- `build/lainnya.py`: visi-misi, manajemen, career, faq, whistleblowing, blog, dan artikel yang sudah di-redesign (`BARU`).
- `build/blog.json`, `build/artikel.json`: data 40 artikel terbaru dan isi artikel checklist keuangan.
- `build/laporan.py`: Laporan & Tata Kelola, Ringkasan Informasi Produk, Pengaduan Nasabah (`aduan.json`), Hubungi Kami. Laporan baru: tambah satu baris paling atas di daftarnya.
- `build/pelengkap.py`: Syarat & Ketentuan, Kebijakan Privasi (`privasi.json`, menunggu pengecekan Legal), Ambulans.
- Navbar yang menutup saat membaca hanya untuk halaman dengan kelas `nav--baca` (Blog dan artikel).
- `build/artikel_deposito.py`: isi artikel Deposito 10%, artikel utama di halaman Blog (`ART` di `lainnya.py`).
- `css/halaman.css`, `js/halaman.js`: gaya dan interaksi bersama.

Jangan edit `index.html` hasil generator langsung, perubahan akan tertimpa saat build.

Belum tersambung: formulir whistleblowing hanya pratinjau dan tidak mengirim data.
