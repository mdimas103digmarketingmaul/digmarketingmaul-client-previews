# Try Me POC — Asset Manifest

Status per 29 Nov 2026: **Phase C selesai.** 7 gambar Magnific (master + 6 garmen) sudah diunduh dengan izin user, lalu diekstrak menjadi layer secara lokal tanpa kredit. Kedelapan kombinasi bisa dipilih di halaman.

## 1. Audit aset yang sudah ada (read-only, tidak diubah)

| Aset | Lokasi | Jenis | Bisa dipakai untuk POC? |
| --- | --- | --- | --- |
| 9 SKU Shopee terverifikasi | `../shared/js/data.js`, `~/Downloads/HARIAKUstudio-downloader/verified-products.json` | **Semuanya atasan** (kemeja, blouse, tunik, cardigan) | Hanya kategori Atasan. **Tidak ada SKU kerudung atau bawahan.** |
| Foto produk Shopee | `../shared/img/products/*/` (WebP 541–1024 px) | Hanger/flat, maneken, dan model AI setengah badan (crop sampai paha) | Referensi produk (thumbnail + input Magnific). Tidak bisa langsung dilayer: pose, crop, perspektif, cahaya berbeda-beda. |
| Foto studio "Model Baju" | `../shared/img/products/_studio/` (17 JPG) | Hanger dan maneken | Referensi saja. |
| Foto lifestyle | `../shared/img/lifestyle/` | Editorial, latar ramai, pose bebas | Tidak cocok untuk layering. |
| Model dasar pilot Lite | `../try-on/img/avatars/av_sedang-sawo-pashmina.jpg` (896×1200, 3:4) | Foto AI (Magnific), crop sampai bawah lutut, sudah memakai pashmina | **Tidak valid sebagai master** (kaki tidak terlihat, sudah berkerudung, tubuh agak berputar 10°). Awalnya dipakai sebagai referensi identitas; sejak base v3 hanya dipakai sebagai contoh lilitan pashmina. Wajah model POC jadi berbeda dari Try Me Option 04. |
| 72 look pilot Lite | `../try-on/img/looks/` | Satu foto utuh per kombinasi | Tidak dipakai: POC ini justru menguji layer terpisah, bukan swap foto utuh. |

Kesimpulan: tidak ada foto asli yang memenuhi syarat master (full body, menghadap lurus, ciput saja, latar polos). Master harus digenerate (00_BASE_MODEL), lalu semua garmen diedit dari master yang sama.

## 2. Item yang dipilih

| ID | Item | Asal | Referensi | Tautan |
| --- | --- | --- | --- | --- |
| hijab-01 | Pashmina Jersey · Sand | **Eksperimen** (bukan SKU) | Gaya lilitan: avatar pilot Lite | — |
| hijab-02 | Pashmina Jersey · Dusty Mauve | **Eksperimen**, potongan sama dengan hijab-01 | idem | — |
| top-01 | Atasan Kemeja Velvet Bludru Premium · Teal | SKU asli | `../shared/img/products/velvet-bludru/05.webp` (creation Magnific `fHzoNExCDY`) | [Shopee](https://shopee.co.id/Atasan-Kemeja-Velvet-Bludru-Premium-i.1266545926.26341335796) |
| top-02 | Eyelet Cotton Shirt · Dusty Pink | SKU asli | `../shared/img/products/eyelet-cotton-shirt/04.webp` (creation `rgXFWrdxtc`) | [Shopee](https://shopee.co.id/Eyelet-Cotton-Shirt-i.1266545926.48516988683) |
| bottom-01 | Celana Wide-leg · Ecru | **Eksperimen** (bukan SKU) | Deskripsi teks saja | — |
| bottom-02 | Rok A-line Maxi · Taupe | **Eksperimen** (bukan SKU) | Deskripsi teks saja | — |

Catatan cakupan tes:
- **Kerudung hanya menguji variasi warna** (satu potongan, satu lilitan). Belum menguji siluet kerudung yang berbeda.
- Atasan: dua SKU asli dengan panjang hem serupa (sepanggul, tidak dimasukkan), bahan sangat berbeda (velvet vs katun eyelet).
- Bawahan: siluet berbeda (celana lebar vs rok A-line), pinggang sama-sama high-rise.
- Alasan memilih Velvet Teal dan Eyelet Pink: dua-duanya punya foto produk asli yang jelas, tautan Shopee terverifikasi, dan sudah ada di Magnific (dipakai ulang, tanpa upload baru).

## 3. Kanvas dan urutan layer

- Kanvas target: **1360 × 2040 px (2:3)**. Output Magnific (Nano Banana Pro 2K, 2:3) dinormalisasi ke ukuran ini secara lokal. Angka final dicatat setelah master disetujui.
- Semua layer garmen diekspor dalam kanvas penuh yang sama (WebP lossless dengan alpha), tidak di-crop per item.

| z | Layer | File rencana | Sumber |
| --- | --- | --- | --- |
| 0 | Studio | `assets/stage/studio.webp` | Latar master yang disetujui |
| 20 | Model dasar | `assets/stage/base-model.webp` | 00_BASE_MODEL (ciput, atasan dasar dimasukkan, celana dasar ramping, sepatu) |
| 30 | Bawahan | `assets/layers/bottoms/bottom-0X.webp` | 06/07, dari pinggang ke hem |
| 40 | Atasan | `assets/layers/tops/top-0X.webp` | 04/05, tidak dimasukkan, menutup pinggang bawahan |
| 50 | Kerudung depan | `assets/layers/hijabs/hijab-0X-front.webp` | 02/03, lilitan kepala + drape bahu/dada |
| 25 / 45 / 55 | Opsional | — | Drape belakang, koreksi tangan, override per pasangan. Hanya dibuat bila hasil nyata membutuhkannya, dan dicatat di `catalog.json → overrides`. |

Keputusan desain master (supaya layer bisa saling menutup dengan benar):
- Atasan dasar **dimasukkan** ke celana dasar high-rise: hasil edit bawahan menampilkan pinggang lengkap, dan setiap atasan sepanggul menutupnya.
- Celana dasar **ramping**: celana lebar dan rok selalu menutupnya, jadi tidak ada kaki celana dasar yang bocor.
- **Ciput saja** di master: edit atasan menampilkan kerah utuh, lalu kerudung (z 50) menutup bagian yang memang tertutup.
- Lengan dasar ramping sampai pergelangan; kedua atasan berlengan panjang.

Risiko yang sudah diperkirakan (dicek di Phase C):
- Bayangan kerudung pada atasan ikut terbuang saat ekstraksi, jadi mungkin perlu layer bayangan lembut (multiply) di z 45.
- Sisi hem atasan di atas pinggul rok A-line bisa terlihat terlalu sempit atau terlalu lebar.
- Hem rok menutup sebagian sepatu dari layer dasar (tidak masalah selama tidak ada celah).

## 4. QA master v1 (28 Nov 2026), diganti v3 (v2 = edit dari v1, hasil hampir identik, ditolak)

Lolos: full body dari kepala sampai sepatu, menghadap lurus, ciput menutup rambut/telinga/leher, atasan ivory dimasukkan (pinggang terlihat), celana greige ramping, flat shoes tan, latar polos, cahaya lembut.

Catatan (alasan revisi ke v2, atas permintaan user):
- Tangan menempel di sisi paha, tidak berjarak ±8 cm. Akibatnya layer bawahan (z 30) yang lebih lebar akan menutup tangan, jadi tangan harus dikeluarkan dari mask bawahan supaya tangan dari base (z 20) terlihat. Kalau tidak bersih, opsi koreksi tangan di z 45.
- Margin lebih lebar dari spesifikasi (kepala ±14% dari atas, sol ±10% dari bawah). Tidak masalah selama semua edit mengikuti framing yang sama.
- Ada bayangan samar di tepi kiri bawah latar. Bisa dibersihkan lokal di layer studio bila mengganggu.
- 1696×2528 = 0,671 (2:3 = 0,667). Kanvas final tetap 1360×2040 lewat crop horizontal tipis.

## 4b. QA master v3 (29 Nov 2026), DISETUJUI

Lolos:
- Framing penuh: kepala ±6% dari atas, sepatu ±6% dari bawah, posisi di tengah. Figur jauh lebih besar dari v1.
- Pose A: ada celah latar antara lengan dan pinggang, tangan tidak menyentuh paha, kedua tangan terlihat utuh.
- Menghadap lurus dan simetris; kaki selebar pinggul; flat shoes terlihat utuh.
- Atasan ivory dimasukkan ke celana greige high-rise (pinggang jelas); celana ramping sampai mata kaki.
- Latar kertas off-white bersih, tanpa bercak bayangan.

Catatan:
- Ciput berbentuk "ninja" dengan panel leher yang menutup garis leher atasan sampai dada atas. Panel ini milik layer base (z 20). Prompt atasan (04/05) sudah diminta mempertahankan panel itu persis di tempatnya. Prompt kerudung (02/03) diminta menutup panel itu sepenuhnya. Karena kedua kerudung di POC ini sama-sama pashmina, panel ciput tidak terlihat di kedelapan kombinasi.
- Wajah berbeda dari model pilot Lite (memang disengaja, base v3 tanpa referensi).

## 4c. QA garmen putaran 1 (29 Nov 2026)

- 5 dari 6 lolos secara visual pada ukuran 1024 px: wajah, pose A, tangan, sepatu, framing, dan latar terlihat sama dengan master v3. Cek per piksel (selisih terhadap master) dilakukan di Phase C setelah diunduh.
- 03_HIJAB_02 ditolak: model membuat orang dan crop baru. Kemungkinan penyebabnya referensi kedua (foto pilot) ikut dibaca sebagai subjek. Node baru **03_HIJAB_02 v2** hanya memakai master sebagai referensi, dengan lilitan yang dideskripsikan persis seperti hasil 02 (drape diagonal ke bahu kiri model, sisi kanan terbuka). Node lama tetap disimpan.
- Hijab-01 drape-nya satu sisi sampai bawah pinggang. Layer kerudung (z 50) akan menutup sebagian atasan dan lengan kiri; ini wajar secara fisik.
- Panel leher ciput di 04/05 sekarang berada di dalam kerah, tidak lagi menutupi dada seperti di master. Karena kedua kerudung menutup area leher, perbedaan ini tidak terlihat di 8 kombinasi.

## 4d. QA 03_HIJAB_02 v2 (29 Nov 2026), DITERIMA

- Wajah, pose, tangan, celana, sepatu, dan framing sama dengan master.
- Menyimpang dari prompt: drape jatuh di bahu **kanan** model (kiri gambar), bukan kiri, dan menjuntai sampai paha atas. Akibatnya hijab-01 dan hijab-02 **beda warna sekaligus beda arah drape**. Untuk tes layering ini justru menambah variasi siluet, dan secara visual tetap natural.
- Masking: tangan kanan berada di depan ujung drape, jadi tangan harus dikeluarkan dari mask kerudung (tangan base z 20 tetap terlihat).

## 5. Log asal file

Semua sumber 1696×2528 dari Magnific (Nano Banana Pro 2K). Pergeseran terhadap master < 1 px (phase correlation), jadi tidak ada warp. Kanvas: crop x 5..1690 (2:3 persis), resize ke 1360×2040, alpha premultiplied saat resize. Layer disimpan sebagai WebP lossless; base sebagai WebP q92. Pipeline: `tools/extract_layers.py`.

| Layer | File | Sumber (creation) | Isi / mask | QA |
| --- | --- | --- | --- | --- |
| base (z 20) | `assets/stage/base-model.webp` | master v3 `s7hckn2l8e` | Studio + kepala (wajah, ciput) + tangan + sepatu & lantai. Baju dan celana dasar **dihapus** (diganti plate studio) supaya tidak bisa bocor di tepi garmen. | lolos |
| hijab-01 (z 50) | `assets/layers/hijabs/hijab-01-front.webp` | `cp7qzYf0eP` | Kepala + leher dari foto kerudung (tanpa wajah), drape lewat ΔE + hysteresis yang dibatasi warna pashmina dan harus tersambung ke kepala; tangan dilubangi; bayangan drape lembut | lolos |
| hijab-02 (z 50) | `…/hijab-02-front.webp` | `1loG15br4r` | idem; tangan kanan di depan ujung drape dilubangi | lolos |
| top-01 (z 40) | `assets/layers/tops/top-01.webp` | `w4EDlxh7EI` | Seluruh badan leher–pinggang + hem di bawah pinggang yang cocok dengan palet kain (k-means dada); lidah sempit < 45 px dibuang; bayangan hem generik lembut | lolos |
| top-02 (z 40) | `…/top-02.webp` | `xSInKqrjfW` | idem; bordir putih & scallop utuh | lolos |
| bottom-01 (z 30) | `assets/layers/bottoms/bottom-01.webp` | `UPCMl6Zwny` | Seluruh orang di bawah pinggang kecuali tangan, lengan, sepatu yang terlihat; kain di balik lengan di-inpaint di dalam hull garmen | lolos |
| bottom-02 (z 30) | `…/bottom-02.webp` | `xSInkONjfW` | idem + bayangan rok di lantai | lolos |

Thumbnail item eksperimen (`assets/thumbnails/*.webp`) di-crop dari foto garmen yang disetujui; atasan memakai foto produk asli Shopee.
Bukti QA: `qa/contact-sheet.jpg` dan `qa/zoom-{head-neck,shoulders,waist,hands,feet}.jpg` (8 kombinasi per lembar). `tools/layer_tools.py validate` lolos (ukuran, alpha, tepi kanvas, tanpa bintik alpha).
Sumber PNG asli tidak disimpan di repo (±40 MB); bisa diunduh ulang dari Magnific lewat creation ID di atas.

## 5b. Varian warna kerudung (recolor lokal, 29 Nov 2026)

Pemotongan layer kerudung sudah dirapikan user dengan Codex. File `assets/layers/hijabs/hijab-0{1,3,5,6}-front.webp` adalah sumber dan **tidak diubah**. Jangan jalankan ulang `extract_layers.py` di atasnya.

- 4 model kerudung × 13 warna polos. Per model: 1 foto asli (warna sumber) + 12 recolor = 48 file baru di `assets/layers/hijabs/colors/` (±1,4 MB, dimuat hanya saat model itu dipilih), thumbnail di `assets/thumbnails/colors/`.
- Generator: `python -I tools/recolor_hijab.py [--only hijab-01] [--colors navy,sage] [--qa DIR]`. Palet dan model ada di `data/recolor.json`. Tanpa generate, tanpa kredit.
- Metode:
  - **Masker kain.** Layer hasil Codex ikut membawa wajah dan potongan latar, jadi kain dipisahkan dulu.
    - Kulit wajah diambil dari foto base. Bibitnya berasal dari kerudung hitam, lalu batas kulit ke ciput dicari dengan GrabCut.
    - Per layer, tepi wajah disempurnakan dengan GrabCut, dan latar terang dibuang. Ciput ikut diwarnai, sehingga ciput selalu senada dengan kerudung.
  - **Warna.** Bayangan dan lipatan diambil dari luminans foto (linear light ÷ median kain), lalu dikalikan warna target.
    - Warna gelap mendapat sedikit kilau aditif.
    - Warna terang dari sumber gelap mendapat kontras lipatan yang dilunakkan.
    - Highlight memakai roll-off, bukan clipping.
  - **Tepi.** Di perbatasan kain dengan wajah atau latar, hanya porsi kain dari tiap piksel yang diganti warnanya. Ini mencegah garis terang atau gelap ketika sumber hitam menjadi warna terang.
- Kalibrasi: Sand, Dusty Mauve, Hitam, Espresso, dan Terakota diukur dari foto asli warna tersebut (median kain). Warna lain masih perkiraan sampai klien mengirim swatch kain asli.
- Uji akurasi: recolor Sand → Dusty Mauve dibandingkan dengan foto Mauve asli (`qa/recolor-vs-photo-mauve.jpg`, `hijab-02-front.webp` dipertahankan untuk perbandingan ini). Warna target tercapai dalam ±1 nilai RGB, contohnya target #B48E98 menghasilkan #B48E99.
- hijab-02 dihapus dari katalog karena model yang sama (Pashmina Drape Depan) kini punya semua warna dari satu foto, jadi lipatannya identik antar warna.
- Bukti QA: `qa/recolor-hijab-{01,03,05,06}.jpg`. `layer_tools.py validate` memeriksa juga semua file warna (57 file lolos).
- Keterbatasan:
  - Warna terang dari sumber hitam/espresso (hijab-03, hijab-05) terlihat sedikit lebih berkilau daripada kain terang sungguhan.
  - Kalau warna terang untuk model itu penting, 1 foto sumber berwarna terang per model akan memperbaikinya (perlu generate, atas persetujuan user).
  - Hanya kain polos; motif atau print butuh foto sendiri.

## 6. Keterbatasan yang diketahui (tidak disembunyikan)

Revisi 29 Nov 2026 (masukan user setelah zoom):
- Latar di sekitar tangan dan lengan sekarang memakai foto asli master. Hanya pakaian dasar yang diganti plate (inpaint Telea di 1/4 resolusi), jadi halo terang di sekitar tangan hilang.
- Masker tangan tidak lagi di-closing, sehingga sela jari bukan bagian tangan dan menampilkan apa pun yang ada di belakangnya.
- Tepi semua layer: kontur dihaluskan, lalu alpha disesuaikan ke tepi warna foto lewat guided filter (r = 4, eps = 1e-3).
- Kerudung diganti dengan versi ramah layer (drape tidak menyentuh lengan), sehingga lubang berbentuk lengan hilang.
- Ditambah 3 kerudung yang tidak menutupi baju (hijab-03 Hitam, hijab-05 Espresso, hijab-06 Terakota). Total 5 kerudung × 2 atasan × 2 bawahan = 20 kombinasi.
- Masker kerudung: klasifikasi material per piksel (Gaussian Lab per material, dilatih dari foto itu sendiri), lalu GrabCut untuk mengikuti tepi. Bibit "bukan kerudung": wajah, tangan, latar, piksel yang krominya tidak bergeser dari master (ΔC < 3,2, yaitu atasan atau celana yang hanya terkena bayangan), dan semua yang berada di bawah garis hem. Bayangan dalam di antara ujung drape disimpan sebagai bayangan, bukan kain.
- Masker atasan: di bawah pinggang, kain harus cocok dengan palet kain sendiri, dan dipotong oleh garis hem per kolom. Pantulan warna pink pada celana tidak lagi ikut terambil.
- Kerudung: tahap penajaman tepi kedua dengan GrabCut di resolusi penuh, pada pita ±35 px di sekitar garis potong. Pengunci "pasti bukan kerudung" hanya wajah, tangan, latar, bayangan dalam, dan area di bawah hem; aturan warna di dekat tepi diserahkan ke GrabCut. Kontur dihaluskan (σ = 2,5) karena tepi kain adalah kurva mulus. Hasilnya, tepi drape dan lipatan leher menempel ke tepi asli dengan selisih ±1–2 px.
- Semua layer: warna tepi semi-transparan didekontaminasi (diganti warna kain dari bagian dalam), dan transisi alpha dipersempit menjadi sekitar 1 px.


- **Oklusi lengan × drape** hanya didekati. Kalau lengan ada di depan drape, layer kerudung dilubangi mengikuti bentuk lengan master, bukan bentuk lengan atasan yang sedang dipakai. Di beberapa kombinasi terlihat celah/sudut kecil di samping drape.
- **Bayangan** hanya perkiraan: bayangan drape diambil dari foto kerudung; bayangan hem atasan berupa pita lembut generik (16%); bayangan rok di lantai dari foto rok. Tidak ada relight.
- Posisi lengan di foto atasan sedikit berbeda dari master; kain bawahan di balik lengan di pinggul adalah hasil inpaint lokal, bukan foto.
- hijab-01 dan hijab-02 berbeda arah drape (lihat 4d); tes kerudung bukan murni variasi warna.
- Detail produk atasan adalah interpretasi Nano Banana Pro dari foto produk; dekat dengan aslinya tapi bukan foto produk sebenarnya. Kerudung dan bawahan bukan produk HARIAKU.
