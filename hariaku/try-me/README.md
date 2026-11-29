# HARIAKU — Try Me POC (Mix & Match pada model)

Eksperimen terpisah dari Option 04. Tujuannya menguji apakah foto asli yang dilayer (kerudung, atasan, bawahan) bisa diganti satu per satu pada **satu model tetap** dan tetap terlihat seperti satu foto. Tidak ada generate saat klik, tidak ada upload, tidak ada backend.

- Lokal: dari root repo jalankan `python3 -m http.server 8743`, lalu buka http://127.0.0.1:8743/hariaku/try-me/
- Rencana URL setelah deploy disetujui: https://digmarketingmaul-preview.pages.dev/hariaku/try-me/
- Status: **Phase C selesai (29 Nov 2026).** Base + 6 layer garmen dari Magnific sudah diekstrak lokal; 20 kombinasi aktif (5 kerudung × 2 atasan × 2 bawahan). Bukti QA di `qa/`, keterbatasan di `ASSET_MANIFEST.md` §6.

## File

| File | Isi |
| --- | --- |
| `index.html`, `styles.css`, `app.js` | Halaman statis. Memakai `../shared/css/base.css` (token warna) dan `../shared/js/brand.js` (wordmark asli). Font sama dengan Option 04. |
| `data/catalog.json` | Kanvas, layer panggung, 6 item (2 kerudung, 2 atasan, 2 bawahan), `overrides`. **Satu-satunya file yang perlu diubah saat aset siap.** |
| `assets/` | `stage/base-model.webp`, `layers/{hijabs,tops,bottoms}/` (6 layer, total ±2,3 MB), `thumbnails/` (4 item eksperimen). `source/` kosong: PNG asli tetap di Magnific. |
| `tools/extract_layers.py` | Membuat base + layer dari 7 PNG Magnific (`python -I tools/extract_layers.py SRC_DIR WORK_DIR`; butuh numpy, opencv-python-headless, pillow, rembg). |
| `qa/` | Contact sheet 8 kombinasi + lembar zoom per area. |
| `tools/recolor_hijab.py`, `data/recolor.json` | Varian warna kerudung polos dari satu foto per model (recolor lokal, tanpa kredit). Lihat ASSET_MANIFEST §5b. |
| `tools/layer_tools.py` | `validate` (ukuran kanvas, alpha, file hilang, bintik alpha) dan `composite` (8 kombinasi + contact sheet + crop zoom). Lokal, tanpa kredit. |
| `ASSET_MANIFEST.md` | Audit aset, item terpilih, urutan layer, log asal file. |
| `MAGNIFIC_NODES.md` | Node, ID, setting, koneksi, dan prompt di Magnific Space. |

## Cara kerja renderer

- State: `{ hijab, top, bottom }` + warna per item, juga tersimpan di URL (`?k=hijab-03&kw=navy&a=top-01&b=bottom-02`; nilai default tidak ditulis).
- Item boleh punya `colors` (`id`, `name`, `swatch`, `src`, `thumbnail`, `kind: photo|recolor`). Pilihan warna kerudung berupa satu baris bulatan warna di tab Kerudung, tepat di bawah tab bar (tersembunyi di tab lain). Teks hanya "Warna <nama>"; nama tiap warna muncul sebagai tooltip dan dibacakan screen reader. Target sentuh 44 px. Di desktop, kursor di atas warna = pratinjau di foto, klik = pilih.
- Panggung berupa satu kanvas 2:3. Setiap layer adalah gambar kanvas penuh (`position:absolute; inset:0`) dengan `z-index` dari katalog.
- Saat satu kategori berubah, hanya layer kategori itu (plus `overrides` yang cocok) yang diganti. Gambar baru di-decode dulu, lalu ditukar sekaligus. Tidak ada crossfade, jadi tidak ada garmen ganda. Layer kategori lain tetap elemen DOM yang sama.
- Render pertama menunggu semua layer ter-decode (base tanpa badan tidak pernah tampil sendirian). Semua layer lain di-preload saat idle. Kalau file gagal dimuat, muncul label error di panggung (tidak diam-diam diganti foto utuh).
- `overrides`: `[{ "when": { "top": "top-02", "bottom": "bottom-02" }, "layers": [{ "src": "...", "z": 45 }] }]` untuk koreksi pasangan tertentu. Setiap override wajib dicatat alasannya di ASSET_MANIFEST.
- **Zoom close-up** (satu `transform` di tumpukan layer, jadi semua layer tetap presisi): klik/ketuk foto = 250% di titik itu, klik lagi = kembali; seret untuk menggeser; pinch trackpad (ctrl+wheel) atau pinch layar sentuh; tombol − / + / Pas / layar penuh; keyboard `+` `−` `0` dan panah saat panggung fokus. Maksimum 400%. Mengganti item saat di-zoom tidak mengubah posisi zoom.
- Ukuran panggung punya batas bawah dalam piksel CSS (560 desktop, 420 mobile), sehingga zoom browser (Cmd/Ctrl +) memperbesar foto, tidak mengecilkannya. Panggung hanya sticky bila jendela cukup tinggi.
- Aksesibilitas: tab kategori dan baki produk memakai roving tabindex (panah, Home, End), `aria-checked`, live region untuk perubahan, label panggung yang diperbarui, dan `prefers-reduced-motion`.

## Membangun ulang layer

1. Unduh 7 PNG dari Magnific (creation ID ada di `ASSET_MANIFEST.md` §5) ke satu folder: `master.png`, `hijab-01.png`, `hijab-02.png`, `top-01.png`, `top-02.png`, `bottom-01.png`, `bottom-02.png`.
2. `cd hariaku/try-me && python -I tools/extract_layers.py SRC_DIR WORK_DIR` (WORK_DIR berisi overlay review dan cache matte).
3. `python -I tools/layer_tools.py validate`, lalu `composite OUT_DIR` dan salin contact sheet ke `qa/`.

Mengganti satu garmen: generate node revisi baru di Magnific (selalu node baru), unduh dengan nama yang sama, lalu jalankan ulang langkah 2–3. Landmark (tangan, wajah, pinggang, sepatu) di bagian atas `extract_layers.py` berlaku untuk master v3; kalau master diganti, landmark harus diukur ulang.

Tes otomatis yang dipakai di Phase A (Playwright + Chrome lokal, fixture sintetis di luar repo): pergantian satu kategori tidak menyentuh node layer lain, 8 kombinasi menghasilkan 8 tumpukan berbeda, keyboard, URL, reset, tidak ada overflow di 390 px, tidak ada request eksternal selain Google Fonts, dan error file hilang tampil.
