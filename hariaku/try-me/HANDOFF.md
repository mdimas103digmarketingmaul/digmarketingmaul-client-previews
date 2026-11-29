# HANDOFF — HARIAKU Try Me POC (Mix & Match pada model)

Terakhir diperbarui: 29 Nov 2026. Untuk melanjutkan di terminal atau akun lain pada repository yang sama.
Baca file ini dulu, lalu `README.md`, `ASSET_MANIFEST.md` (§5b dan §6), dan `MAGNIFIC_NODES.md`.

---

## 1. Aturan dari user (wajib dipatuhi)

1. **Tidak ada aksi yang memakai kredit tanpa izin eksplisit.**
   - Jangan generate gambar, jangan menjalankan node Magnific, dan jangan tes generate lewat MCP.
   - User generate sendiri secara manual di web Magnific. Membuat dan mengedit node (tanpa menjalankannya) boleh.
2. **Revisi prompt Magnific = node baru.** Jangan menimpa prompt node lama. Node lama hanya dihapus kalau user minta.
3. **Jangan commit, push, atau deploy otomatis.** Tunggu perintah user.
4. **Semua perubahan hanya di `hariaku/try-me/`**, kecuali user menyetujui lokasi lain.
5. **Jangan sentuh node "Assistant #1"** di Page 1 Space Magnific. Itu bukan milik kita.
6. **Potongan (cutting) layer sudah dirapikan user dengan Codex.**
   - Jangan menjalankan ulang `tools/extract_layers.py` di atas layer yang ada, karena akan menimpa hasil Codex.
   - File di `assets/layers/` adalah sumber kebenaran.
7. User menilai kualitas di zoom 170–250%. Selalu cek tepi gambar dengan crop zoom sebelum melapor.
8. User berkomunikasi dalam Bahasa Indonesia dan suka tampilan yang **bersih dan minim teks**.

## 2. Status singkat

- **Halaman Try Me berjalan:** 4 model kerudung × 13 warna × 2 atasan × 2 bawahan, plus zoom close-up.
- **Belum di-commit.** Semua isi `hariaku/try-me/` masih untracked (`git status`: `?? hariaku/try-me/`). `.DS_Store` di root juga untracked dan jangan di-commit.
- **Kredit Magnific:** 480.147 (tidak berubah sejak awal. Semua generate dilakukan manual oleh user).

## 3. Menjalankan lokal

```bash
# dari root repo
python3 -m http.server 8743
# buka http://127.0.0.1:8743/hariaku/try-me/
```

Parameter URL:
- `?k=` kerudung, `?kw=` warna kerudung, `?a=` atasan, `?b=` bawahan.
- Contoh: `?k=hijab-06&kw=maroon`.
- Nilai default tidak ditulis ke URL.

Cache-busting: setiap aset dimuat dengan `?v=<catalog.version>`. **Naikkan `version` di `data/catalog.json` setiap kali aset diganti**, kalau tidak browser menampilkan versi lama.

## 4. Struktur file

| File | Isi |
| --- | --- |
| `index.html`, `styles.css`, `app.js` | Halaman statis, tanpa build. Memakai `../shared/css/base.css` dan `../shared/js/brand.js`. |
| `data/catalog.json` | Semua item, layer, z-index, dan varian `colors` per kerudung. Satu-satunya file data untuk renderer. |
| `data/recolor.json` | Palet 13 warna (hex, grup, kalibrasi) dan model kerudung yang di-recolor. |
| `assets/stage/base-model.webp` | Base: studio + kepala dengan ciput + tangan + sepatu (z 20). |
| `assets/layers/hijabs/hijab-0{1,3,5,6}-front.webp` | Layer kerudung hasil Codex (sumber, z 50). `hijab-02-front.webp` disimpan hanya untuk perbandingan QA. |
| `assets/layers/hijabs/colors/*.webp` | 48 layer hasil recolor (4 model × 12 warna). |
| `assets/layers/tops/top-0{1,2}.webp`, `assets/layers/bottoms/bottom-0{1,2}.webp` | Atasan (z 40) dan bawahan (z 30). |
| `assets/thumbnails/colors/*.webp` | Thumbnail per model per warna (52 file). |
| `tools/recolor_hijab.py` | Membuat varian warna kerudung (lokal, tanpa kredit). |
| `tools/layer_tools.py` | `validate` (ukuran, alpha, bintik) dan `composite` (contact sheet). |
| `tools/extract_layers.py` | Pipeline potong layer lama. **Jangan dijalankan di atas layer Codex.** |
| `qa/` | Contact sheet, zoom per area, `recolor-hijab-*.jpg`, `recolor-vs-photo-mauve.jpg`. |
| `ASSET_MANIFEST.md` | Asal tiap file, metode, QA, dan keterbatasan (§5b = recolor). |
| `MAGNIFIC_NODES.md` | Node, ID, prompt, dan status di Magnific Space. |

## 5. Katalog saat ini

| ID | Nama | Warna sumber (foto asli) | Varian |
| --- | --- | --- | --- |
| hijab-01 | Pashmina Drape Depan | Sand | 13 warna |
| hijab-03 | Pashmina Lilit Leher | Hitam | 13 warna |
| hijab-05 | Hijab Instan Pendek | Espresso | 13 warna |
| hijab-06 | Turban + Penutup Leher | Terakota | 13 warna |
| top-01 | Velvet Bludru · Teal | SKU asli (link Shopee) | – |
| top-02 | Eyelet Cotton Shirt · Dusty Pink | SKU asli (link Shopee) | – |
| bottom-01 | Celana Wide-leg · Ecru | eksperimen | – |
| bottom-02 | Rok A-line Maxi · Taupe | eksperimen | – |

Palet dibagi tiga grup:
- **Netral:** Broken White, Sand, Mocca, Espresso, Hitam.
- **Pastel:** Dusty Pink, Dusty Mauve, Lilac, Sage.
- **Tegas:** Army, Navy, Maroon, Terakota.

Sand, Dusty Mauve, Hitam, Espresso, dan Terakota dikalibrasi dari foto asli. Sisanya masih perkiraan sampai klien mengirim swatch kain asli.

hijab-02 (Mauve foto asli) sudah dikeluarkan dari katalog, karena model yang sama sekarang punya semua warna dari satu foto.

## 6. Cara kerja renderer (`app.js`)

- **Layer dan state.** Tiap layer adalah gambar kanvas penuh 1360×2040 (2:3) yang ditumpuk dengan z-index. State: `{hijab, top, bottom}` + `colorOf[itemId]`.
- **Pergantian layer.** Gambar baru di-decode dulu, lalu ditukar sekaligus. Hanya layer kategori yang berubah yang diganti.
- **Pilihan warna.** Hanya muncul di tab Kerudung, tepat di bawah tab bar.
  - Tampil sebagai baris bulatan warna dengan teks "Warna \<nama\>" saja.
  - Desktop: hover = pratinjau di foto, klik = pilih.
  - Warna yang dipilih ikut terbawa saat ganti model, kalau model itu punya warna yang sama.
  - Semua warna model yang aktif di-preload saat browser idle.
- **Zoom.** Klik/ketuk = 250%; ada drag, pinch, ctrl+wheel, dan keyboard `+ − 0`. Maksimum 400%, plus mode layar penuh.

## 7. Recolor kerudung (lokal, tanpa kredit)

Perlu Python 3.12 + `numpy opencv-contrib-python-headless pillow`. Venv lama ada di scratchpad sesi sebelumnya dan bisa sudah hilang, jadi buat baru di luar repo:

```bash
python3 -m venv /tmp/hariaku-venv && /tmp/hariaku-venv/bin/pip install numpy opencv-contrib-python-headless pillow
cd hariaku/try-me
/tmp/hariaku-venv/bin/python -I tools/recolor_hijab.py                     # semua (±3–4 menit)
/tmp/hariaku-venv/bin/python -I tools/recolor_hijab.py --colors navy,sage  # hanya warna tertentu
/tmp/hariaku-venv/bin/python -I tools/recolor_hijab.py --only hijab-01 --qa /tmp/qa
/tmp/hariaku-venv/bin/python -I tools/layer_tools.py validate              # harus lolos (57 file)
```

Menambah atau mengganti warna:
1. Edit palet di `data/recolor.json` (`id`, `name`, `hex`, `group`, opsional `sheen` untuk warna gelap), lalu tambahkan id-nya ke `colors` tiap model.
2. Jalankan script.
3. Tambahkan entri warna ke `data/catalog.json` (`id, name, swatch, src, thumbnail, kind, group`) dan naikkan `version`.
4. Jalankan `validate`.

Metode singkat:
- **Masker kain.** Kulit wajah diambil dari base (bibit dari kerudung hitam + GrabCut), tepi wajah disempurnakan per layer, dan latar terang dibuang. Ciput ikut diwarnai.
- **Warna.** Warna target × luminans foto, dengan kilau aditif untuk warna gelap dan roll-off untuk highlight.
- **Tepi.** Piksel campuran kain/kulit di tepi di-unmix.

Keterbatasan:
- Warna terang yang dibuat dari sumber hitam/espresso (hijab-03, hijab-05) tampak sedikit lebih mengkilap.
- Hanya kain polos.

## 8. Magnific

- Space `a355a79c-eea5-42e2-a89a-8c0116f1c722`, page **"HARIAKU — Try Me POC"**.
- Model: Nano Banana Pro (slug `imagen-nano-banana-2`), 2K, rasio 2:3.
- Base: `00_BASE_MODEL v3` (creation `s7hckn2l8e`), text-to-image tanpa referensi. Semua node garmen adalah edit dari base ini.
- Daftar node lengkap ada di `MAGNIFIC_NODES.md`.
- **09_HIJAB_04 v2** (Sage, segi empat ikat belakang), node `23c1a84e-64d4-406b-9beb-b8809ca209c6`, creation `cp71F2R0eP`:
  - Sudah di-generate user dan direview, tapi **belum dipasang**.
  - Masih ada bib berbentuk V sampai dada atas.
  - File lokalnya ada di scratchpad lama (kemungkinan hilang). Unduh ulang lewat creation ID kalau dibutuhkan.
  - Keputusan user belum ada: pasang apa adanya, atau buat node v3.
- **Panel E (29 Nov):** 22 node atasan baru (12_TOP_03 s.d. 33_TOP_24) untuk semua warna dari 9 produk Shopee. Semuanya **menunggu generate manual oleh user**, satu per satu. Detailnya ada di `MAGNIFIC_NODES.md` § Panel E. Setelah hasilnya ada, review dulu, lalu ekstrak layernya tanpa menimpa layer Codex.
- Pelajaran: edit Nano Banana Pro dengan referensi hasil sebelumnya menyalin pose hampir piksel per piksel. Untuk memperbaiki pose, gunakan prompt text-to-image baru.

## 9. Pekerjaan terbuka / ide berikutnya

1. **Klien:** minta daftar warna asli (foto kain di cahaya siang, atau kode warna). Lalu ganti hex di `recolor.json` dan render ulang.
2. **09_HIJAB_04 v2 (Sage):** tanyakan ke user, pasang atau buat v3 tanpa bib.
3. **Warna terang untuk hijab-03/05:** 1 foto sumber berwarna terang per model akan memperbaiki kesan mengkilap. Ini perlu generate, jadi perlu izin user.
4. **UX di HP:** pilihan warna ada di bawah foto, jadi hasilnya perlu scroll ke atas. Opsinya pratinjau kecil yang menempel. Belum dikerjakan, menunggu feedback.
5. **Ide lanjutan:**
   - Swatch berupa foto kain asli, bukan bulatan warna polos.
   - Tombol "Bandingkan" dua warna.
6. **Variasi warna kulit model:** user pernah bertanya bisa atau tidak (putih, coklat, hitam). Opsi sudah dijelaskan (recolor kulit vs base varian dari Magnific), tapi user belum memutuskan.
7. **Commit dan deploy:** hanya saat user minta. Rencana URL: `https://digmarketingmaul-preview.pages.dev/hariaku/try-me/`.

## 10. Riwayat keputusan UI warna (supaya tidak diulang)

1. **Bulatan kecil 34 px di bawah baki model.** Ditolak user: susah dipencet dan tanpa penjelasan.
2. **Daftar warna bernama di samping foto, dengan grup dan teks petunjuk.** Ditolak user: terlalu ramai.
3. **Sekarang:** bulatan 36 px (area sentuh 44 px) di tab Kerudung, di bawah tab bar, dengan teks "Warna \<nama\>" saja. Disetujui sebagai arah. Pertahankan tampilan yang bersih.

## 11. Verifikasi yang dipakai

- `tools/layer_tools.py validate`: 57 file lolos.
- Tes browser memakai playwright-core + Chrome lokal (`/Applications/Google Chrome.app`), dengan script di luar repo. Yang dicek:
  - tidak ada error console;
  - tidak ada overflow horizontal di 390 px;
  - hanya layer kerudung yang berganti saat warna dipilih;
  - URL `kw` benar;
  - baris warna tersembunyi di tab Atasan/Bawahan.
