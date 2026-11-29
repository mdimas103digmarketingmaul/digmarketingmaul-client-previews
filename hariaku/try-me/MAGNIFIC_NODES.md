# Try Me POC — Magnific Nodes

- Space: https://www.magnific.com/app/spaces/a355a79c-eea5-42e2-a89a-8c0116f1c722
- Halaman: **HARIAKU — Try Me POC** (page id `b2ce705c-d42b-4e5f-a604-3e77f003f3ec`), panel root dengan nama yang sama.
- Node lama di "Page 1" ("Assistant #1") tidak disentuh.
- Dibuat 28 Nov 2026 lewat MCP: **hanya create/patch/connect, tanpa run**. Saldo kredit sebelum dan sesudah sama (480.147).
- Semua generator: **Google Nano Banana Pro** (`imagen-nano-banana-2`) · resolusi **2K** · rasio **2:3** · 1 generate.
- Tidak ada node 01_STUDIO_BACKGROUND: latar diambil dari master itu sendiri (latar polos konsisten lebih aman untuk tes pertama).

## Node

| Panel | Node | ID | Tipe | Input (reference) |
| --- | --- | --- | --- | --- |
| A | SRC · Identitas · AV Sedang Sawo (pilot Lite) | `559d2d44-7b1a-440c-acf5-43272c2edc47` | creation `vQAXBVxa47` | — |
| A | SRC · TOP-01 · Velvet Bludru Teal (foto asli Shopee) | `512003da-6754-4558-980b-381f47258b60` | creation `fHzoNExCDY` | — |
| A | SRC · TOP-02 · Eyelet Cotton Shirt Dusty Pink (foto asli Shopee) | `c945cdd4-4d72-4f94-85b7-05cec53d89b1` | creation `rgXFWrdxtc` | — |
| B | 00_BASE_MODEL v3 · text-to-image (tanpa referensi) · NB Pro 2K 2:3 | `f3933986-6202-41cb-8e71-ab4d4a746bdf` | image-generator | — (prompt saja) |
| C | 02_HIJAB_01 · Pashmina Sand (eksperimen) | `03ffc833-0b8a-4fd7-8598-31a0004aa47f` | image-generator | BASE v3 + SRC Identitas (gaya lilitan) |
| C | 03_HIJAB_02 · Pashmina Dusty Mauve (eksperimen) | `6f7a7fa3-cde8-4d50-861f-af870e93f263` | image-generator | BASE v3 + SRC Identitas (gaya lilitan) |
| C | 03_HIJAB_02 v2 · Pashmina Dusty Mauve · master saja (pengganti 03, 29 Nov) | `25af0b67-b3c5-4662-8b92-b07dcb8f5a05` | image-generator | BASE v3 saja |
| C | 02_HIJAB_01 v2 · Pashmina Sand · drape di depan dada (ramah layer) | `8cf4b4ab-921c-44c7-9749-7d664229929d` | image-generator | BASE v3 saja |
| C | 03_HIJAB_02 v3 · Pashmina Dusty Mauve · drape di depan dada (ramah layer) | `52241299-7abd-4886-8ac7-541467d9e2d9` | image-generator | BASE v3 saja |
| C | 04_TOP_01 · Velvet Bludru Teal | `fa6c9f0c-421e-4d69-be9a-14d1150851af` | image-generator | BASE v3 + SRC TOP-01 |
| C | 05_TOP_02 · Eyelet Cotton Shirt Dusty Pink | `7df6097e-5d13-44f5-b4e0-151737c60198` | image-generator | BASE v3 + SRC TOP-02 |
| C | 06_BOTTOM_01 · Wide-leg Ecru (eksperimen) | `1fd644ba-bfc4-46d6-a9f0-9ae327a4ee7f` | image-generator | BASE v3 |
| C | 07_BOTTOM_02 · A-line Maxi Skirt Taupe (eksperimen) | `32c9fd24-9e94-49db-9a11-9ced5a239c1b` | image-generator | BASE v3 |
| — | Workflow — HARIAKU Try Me POC | `c622fbdd-9085-4984-b1c9-734f57ac2051` | text (deskripsi) | — |
| — | CARA PAKAI · Try Me POC | `056e4295-c916-45b1-bcfb-d256e82111f3` | sticky note | — |

13 koneksi, semuanya `output → reference`. Garmen 02–07 adalah **sibling**: semuanya membaca output 00_BASE_MODEL v3 secara langsung, dan tidak ada garmen yang membaca output garmen lain.

**Riwayat base (28 Nov 2026):**
- v1 (`s7hcuJEl8e`, text-to-image + referensi identitas): bagus, tapi tangan menempel di paha, framing longgar, dan ada bercak bayangan di kiri.
- v2 (`yiHXLE1PW9`, edit dari v1): hampir identik dengan v1, jadi koreksi pose gagal karena model edit menyalin pose referensi. Ditolak.
- **v3 (aktif):** text-to-image dari nol tanpa referensi, atas persetujuan user. Wajah memang berbeda dari model pilot Lite, tapi konsistensi antar-garmen tetap terjaga karena semua garmen membaca master v3.
Node v1/v2 dan slot APPROVED sudah dihapus. Garmen memakai hasil v3 yang **sedang terpilih** di node, jadi jangan generate ulang v3 setelah garmen mulai dibuat.

## Prompt

Prompt garmen = **bagian khusus** + **reference lock** (brief §8.2). Teks lengkap ada di node; ringkasannya di bawah.

### 00_BASE_MODEL v3 (aktif)
Paragraf deskriptif (bukan daftar aturan): perempuan Indonesia pertengahan 20-an, tubuh sedang, kulit sawo matang; ciput ninja sand; atasan ivory ramping dimasukkan ke celana greige high-rise slim; flat shoes tan. **Pose A fitting-model**: lengan lurus dibuka ±15° sehingga ada celah latar antara lengan dan pinggang, tangan selebar satu telapak dari paha. Framing: kepala ±5%, sol ±4% dari tepi, telefoto 85–105 mm. Backdrop kertas off-white tanpa bayangan jendela/daun.

### 02/03 HIJAB
Template brief §8.5 dengan penyesuaian "tidak ada foto produk, ikuti deskripsi": pashmina jersey matte ±180×70 cm dililit di atas ciput dan di bawah dagu, ujung kiri ke dada atas, ujung kanan ke tengah dada. Warna: **warm sand** (02) / **dusty mauve** (03). Node 03 menegaskan lilitan identik dengan 02, hanya beda warna.

### 04/05 TOP
Template brief §8.6 apa adanya + catatan produk dari brand (velvet bludru, kerah shanghai / katun eyelet, bordir bunga, hem scallop), dipakai tidak dimasukkan, dikancing, kerah terlihat utuh.

### 06/07 BOTTOM
Template brief §8.7 + deskripsi: celana wide-leg ecru linen-blend high-rise, hem hampir menyentuh lantai (06) / rok A-line maxi taupe crepe, lipit lembut, hem di mata kaki (07). Atasan dasar tetap dimasukkan supaya pinggang terlihat.

### Reference lock
- Untuk **atasan** (ada foto produk): teks §8.2 apa adanya.
- Untuk **kerudung & bawahan** (eksperimen, tanpa foto produk): kalimat "Match the supplied real product reference faithfully…" diganti dengan "This item has no product photo: follow the written description faithfully for color, fabric texture, construction, silhouette, length and drape."

## Urutan generate manual (Phase B)
1. 00_BASE_MODEL v3 saja, lalu Claude me-review.
2. Setelah v3 disetujui, generate 02–07 satu per satu. Tolak hasil yang pose/framing/wajahnya bergeser atau detail produknya salah; jangan auto-retry.

## Aturan revisi (dari user, 29 Nov 2026)
Setiap revisi prompt dibuat sebagai **node baru** (misalnya `03_HIJAB_02 v2`). Prompt node lama tidak ditimpa, supaya hasil lama tetap bisa dibandingkan.

## Kerudung ramah layer (29 Nov 2026)
Drape 02 dan 03 v2 bersentuhan dengan lengan: lengan terselip di depan drape (Sand), atau drape menjuntai melewati tangan (Mauve). Karena itu layer kerudung harus dilubangi mengikuti lengan master, dan lubang itu tidak cocok dengan lengan atasan lain sehingga terlihat terpotong. Rekonstruksi kain di balik lengan secara lokal sudah dicoba (Telea dan FSR), hasilnya bernoda.
Node baru `02_HIJAB_01 v2` dan `03_HIJAB_02 v3` meminta kedua ujung pashmina jatuh lurus di depan dada dan perut, berhenti di atas pinggang, dan tidak menyentuh lengan atau tangan. Dengan begitu kerudung bisa menjadi layer paling atas tanpa lubang.

## Panel D · Kerudung yang tidak menutupi baju (29 Nov 2026)
| Node | ID | Hasil |
| --- | --- | --- |
| 08_HIJAB_03 · Pashmina lilit leher · Hitam | `cc92a27d-4bdf-4cc1-be28-7f50ad0c8b4e` | dipakai (`jUtVRvRLD0`) |
| 09_HIJAB_04 · Segi empat ikat belakang · Sage | `37eeddd5-3933-40d8-a819-0a0b19fd1dfa` | ditolak: ujung segitiga menutupi dada dan bahu (`CqciSV4EEy`) |
| 09_HIJAB_04 v2 · Segi empat ikat belakang · Sage · tanpa ujung di dada | `23c1a84e-64d4-406b-9beb-b8809ca209c6` | **menunggu generate** |
| 10_HIJAB_05 · Hijab instan pendek · Espresso | `ff3aa3e7-c628-4e44-b97d-f5bfd734d5a8` | dipakai (`nVS5h73YQD`) |
| 11_HIJAB_06 · Turban + penutup leher · Terakota | `bb63412a-e28a-49f8-abab-416c1c17d5d7` | dipakai (`gOaeGu2SXO`) |

Kerudung drape-depan yang dipakai sekarang: `02_HIJAB_01 v2` (`LwmM6aSswO`) dan `03_HIJAB_02 v3` (`If2O5YQtvE`).

## Panel E · Semua produk HARIAKU (29 Nov 2026)

Sumber: `~/!Maul on Macbook/!Project Freelance Website Hariaku/Project Hariaku Web Development/hariaku-shopee` (9 produk, 42 foto, semuanya atasan).
Satu node per warna. Teal (Velvet) dan Dusty Pink (Eyelet) tidak dibuat ulang karena sudah ada di `04_TOP_01` dan `05_TOP_02`.
Foto Sailor (02–05) di-crop untuk membuang teks dan lingkaran detail di kanan. Foto Daisy dan Tunik di-crop untuk membuang properti.
22 foto diunggah ke Magnific tanpa kredit. Node hanya dibuat dan disambungkan, belum ada yang di-run. Saldo tetap 480.147.

Prompt memakai template yang sama dengan `04_TOP_01`, ditambah catatan per produk. Tiap generator membaca 00_BASE_MODEL v3 dan foto SRC-nya sendiri.

| Panel | Node generator | SRC (creation) | Status |
| --- | --- | --- | --- |
| E1 Velvet Bludru | 12_TOP_03 Navy | `huz9ieWvqL` | menunggu generate |
| E1 | 13_TOP_04 Dusty Pink | `aFY6RXlfSh` | **dipakai** (`LwmDIYBswO`). Sempat dinilai kilaunya terlalu kuat, tetapi setelah dibandingkan dengan v2, user memilih versi ini |
| E1 | 13_TOP_04 v2 Dusty Pink · warna lebih pekat, kilau rendah | `aFY6RXlfSh` | sudah di-generate (`If2y2A2tvE`), **tidak dipakai**: user menilai versi pertama lebih baik. Node disimpan untuk perbandingan |
| E1 | 14_TOP_05 Charcoal | `s7hpXqQl8e` | sudah di-generate (`jUtMtCqLD0`), ditolak: dada atas jauh lebih terang (#696163) daripada badan bawah (#3E383A); di foto produk rata (#4A4548 / #413D3E) |
| E1 | 14_TOP_05 v2 Charcoal · warna rata atas-bawah, pantulan minimal | `s7hpXqQl8e` | sudah di-generate (`Cqc3M0fEEy`), **lebih baik menurut user**. Pendekatan ini dipakai untuk node 15–33 |
| E2 Love Button Cardigan | 15_TOP_06 Misty Blue | `LwmDdQHswO` | menunggu generate |
| E2 | 16_TOP_07 Cream | `9Z5aEshNYZ` | menunggu generate |
| E2 | 17_TOP_08 Latte | `lJveBHfgv9` | menunggu generate |
| E3 Eyelet Cotton Shirt | 18_TOP_09 Cream | `MBPsSR0DCm` | menunggu generate |
| E4 Babydoll Evening | 19_TOP_10 Hitam | `6AkCQsQiJO` | menunggu generate |
| E5 Sailor Korea Bordir | 20_TOP_11 Putih-Navy | `MBPsS2VDCm` | menunggu generate |
| E5 | 21_TOP_12 Pink | `nVSKr9JYQD` | menunggu generate |
| E5 | 22_TOP_13 Biru Muda | `Eb0RABNuuO` | menunggu generate |
| E5 | 23_TOP_14 Beige | `jUtMeQOLD0` | menunggu generate |
| E5 | 24_TOP_15 Sage | `iG1EFw03uK` | menunggu generate |
| E6 Gold Button Cardigan | 25_TOP_16 Hitam | `79u8mkNJAL` | menunggu generate |
| E6 | 26_TOP_17 Pink | `Cqc32dlEEy` | menunggu generate |
| E7 Denim Soft Jeans Bordir | 27_TOP_18 Light Wash | `xSIVpCfjfW` | menunggu generate |
| E8 Daisy Kancing Pita | 28_TOP_19 Putih | `gOadoHJSXO` | menunggu generate |
| E8 | 29_TOP_20 Biru Muda | `lJveBQvgv9` | menunggu generate |
| E8 | 30_TOP_21 Pink | `ksBcVhF16B` | menunggu generate |
| E8 | 31_TOP_22 Sage | `p89gw2fehw` | menunggu generate |
| E9 Tunik Bunga MaeBae | 32_TOP_23 Champagne | `3zruH7oREY` | menunggu generate |
| E9 | 33_TOP_24 Sky | `cp7rL3U0eP` | menunggu generate |

Catatan:
- Nama warna Sailor, Gold Button (Pink), dan Daisy belum resmi. Nama ini diambil dari foto, jadi perlu dikonfirmasi ke klien.
- Foto pertama di folder Tunik MaeBae menampilkan kemeja kerah dengan lengan plisket (4 warna). Bentuknya berbeda dari tunik, jadi **belum dibuatkan node**. Perlu ditanyakan apakah itu produk terpisah.
- Cardigan dipakai dengan semua kancing terpasang sebagai atasan, supaya bisa menjadi satu layer z 40. Tunik dibiarkan sepanjang aslinya (di atas lutut), sehingga menutup bagian atas bawahan.
- Pelajaran velvet (29 Nov): prompt "matte, kilau rendah, tanpa sorotan" untuk Dusty Pink hasilnya lebih buruk daripada prompt awal. Prompt velvet tetap memakai template awal ("soft natural sheen"). Jangan menerapkan aturan kilau rendah ke Navy atau Charcoal kecuali user minta.
- Masukan user (29 Nov): untuk preview, pantulan cahaya di baju harus seminimal mungkin dan warna harus rata dari atas sampai bawah. Masalah utama velvet adalah bahu dan dada atas yang lebih terang atau keperakan. v2 Charcoal menguji prompt "warna rata, cahaya difus". Kalau berhasil, pendekatan yang sama bisa dipakai untuk produk lain (lewat node baru).
- **Paragraf "Even colour" (29 Nov):** setelah 14_TOP_05 v2 disetujui, paragraf "Even colour from top to bottom" ditambahkan ke prompt 19 node yang **belum pernah di-generate** (15_TOP_06 s.d. 33_TOP_24), atas permintaan user. Node ini di-patch langsung, bukan dibuat node baru, karena belum ada hasil yang perlu dibandingkan. Prompt lama = prompt sekarang tanpa paragraf itu.
  - Target hex per produk adalah median warna kain di foto produk (cahaya studio Shopee yang hangat): Misty Blue #A8A4A0, Cream #EBDAC9, Latte #C5B2A2, Eyelet Cream #E4D6C4, Babydoll #2F2B2B, Sailor Putih #EEEBE4, Pink #F4B5B1, Biru Muda #D0D0D2, Beige #E2D1C1, Sage #C9C4AC, Gold Hitam #121011, Gold Pink #E4B5A6, Denim #7D9CC2, Daisy Putih #EBE1D8, Biru Muda #CCCDD1, Pink #E5CCC6, Sage #BCB498, Tunik Champagne #F0DDCE, Sky #DBE3E3.
  - Tambahan per jenis: rajut (tekstur rib tetap terlihat, kancing tetap berwarna sendiri), bordir/print (kontras bordir/print tetap, hanya kain dasar yang diratakan), warna putih/terang (tidak boleh ada area putih menyala).
  - Node yang sudah di-generate (04, 05, 12, 13, 14, dan v2-nya) tidak diubah.

## Page "HARIAKU — Product Only (katalog)" (29 Nov 2026)

Page baru di Space yang sama (page id `a882b5bc-fbf5-42ba-997c-6399e71e176f`). Tujuannya: semua 24 warna produk digambar ulang dengan posisi, skala, latar, dan cahaya yang sama untuk kartu produk/thumbnail. Gaya yang dipilih user: **product only** (ghost mannequin, menghadap depan, tanpa hanger/model/props).

- Setting: Nano Banana Pro · 2K · **3:4** · 1 generate.
- Latar abu muda hangat polos `#EFEDE9`, tanpa bayangan, supaya nanti mudah dipotong jadi PNG transparan.
- `PO_00 · STYLE MASTER · Velvet Bludru Teal` (panel 0) dibuat dari foto Teal saja dan menetapkan framing: kerah atas ±8% dari atas, bahu ±56% lebar gambar, hem kemeja sepanggul ±70%.
- `PO_01` s.d. `PO_23` membaca style master (presentasi saja) + foto SRC masing-masing (bentuk, warna, detail). Panjang disesuaikan pada skala yang sama: Daisy hem ±76%, Tunik ±92%.
- Semua prompt sudah memakai paragraf "Even colour from top to bottom" dengan target hex per produk (lihat daftar di atas; Teal #133E5C, Navy #1F2746, Dusty Pink #BC8181, Charcoal #464142, Eyelet Dusty Pink #D6A99B).
- Urutan: generate style master dulu, review, baru produk lain. Jangan generate ulang style master setelah produk lain dibuat.
- Node SRC di page ini memakai creation yang sama dengan page Try Me (tidak ada upload baru). Semua node belum di-run; saldo tetap 480.147.
- **Revisi PO_00 (29 Nov, atas izin user prompt ditimpa di node yang sama):** hasil pertama (`jUtM1YNLD0`) menyalin dua tiang rak emas dan lantai krem dari foto sumber (latar bawah #D0BC9F vs atas #EAE7E0), baju terlalu besar (13%–86% tinggi), dan dada atas sedikit lebih terang (#204F6E vs #163A4F). Prompt baru: rak/tiang/lantai dilarang tegas, latar satu warna #EFEDE9 dari atas sampai bawah, baju lebih kecil (kerah ±10%, bahu ±50% lebar, hem ±68%, sepertiga bawah kosong), dan warna rata. Prompt PO_01–23 masih menyebut kerah "±8%"; karena mereka mengikuti gambar style master, selisih ini kecil, tapi bisa disamakan kalau hasilnya meleset.
- **PO_00 hasil kedua (`UPCBSofwny`) gagal:** rak emas tetap muncul, lengan dan hem jadi dobel. Penyebab: referensi berupa foto ruangan dengan rak membuat NB Pro mengedit foto itu, dan menyebut "rak/tiang/lantai" di prompt justru memancing objek tersebut. User minta revisi total di node baru tanpa disambung ke node lain.
- **PO_00 v2 (uji, belum disambung ke PO_01–23):** referensi baru `SRC v2` (`WDwrTndcXe`) = baju Teal yang dipotong lokal (rembg u2net, hanger dibuang, lubang label di-inpaint), lalu ditaruh di kanvas 1536×2048 berlatar #EFEDE9: kerah 10%, hem ±60%, lebar 60%. Prompt pendek dan hanya mendeskripsikan hasil (ghost mannequin, komposisi sama dengan referensi), tanpa menyebut objek yang dilarang. Kalau berhasil, cara yang sama (cutout lokal → kanvas → NB Pro) dipakai untuk produk lain.
- **PO_00 v2 hasil (`Lwmp7nJswO`):** latar rata (#EDECE7–#EEEDE8), tanpa rak, tidak dobel, framing pas (10%–60% tinggi, 59% lebar). Masalah: bahu dan dada atas lebih terang (#235575 vs #163F56), dan ada kotak kecil abu-krem di bawah kerah (sisa label leher di cutout saya).
- **PO_00 v3 (uji, belum disambung):** referensi `SRC v3` (`0eJjBpvTfW`) = cutout v2 dengan label leher di-inpaint. Gradasi di referensi sendiri kecil (#154363 → #11354D), jadi masalah terang di bahu datang dari pencahayaan model. Prompt menjelaskan cahaya secara positif (satu softbox besar dari depan setinggi dada, nada sama dari bahu sampai hem), tanpa kata "matte" (pelajaran Dusty Pink v2), dan kilau alami velvet tetap dipertahankan.
- **PO_00 v3 hasil (`MBPlIyCDCm`):** velvet lebih bagus dan kerah bersih, tetapi komposisi rusak (baju 8–92% lebar, 10–87% tinggi) dan bahu masih lebih terang (#235E7E vs #11394D). Tidak disambung.
- **Arah baru (disetujui user):** tidak ada lagi style master yang disalin. Tiap produk dibuatkan kanvas 3:4 sendiri secara lokal dengan framing yang dihitung script, lalu satu node per produk yang hanya membaca kanvasnya. PO_01–23 lama (membaca PO_00) menjadi versi lama dan tidak dihapus.
- **PO_00 v4 (uji):** SRC v3, prompt v2, ditambah kalimat kunci kamera/komposisi ("camera does not move or zoom…same empty space below the hem") dan satu kalimat pendek soal nada bahu.
- **PO_00 v4 hasil (`6AkEcTIiJO`, 1792×2400) — disetujui:** komposisi persis sama dengan referensi (20–80% lebar, 10–60% tinggi), latar rata (#EDECE7–#EEEDE8), kerah bersih, warna atas-bawah hampir rata (#1B4764 → #14374D). Atas saran user, bajunya diperbesar lewat crop lokal tanpa kredit: 1414×1885 px, lebar baju 76%, kerah 8%, hem ±71%. Framing ini menjadi patokan untuk produk lain.
- **Panel B · Product only v4 (29 Nov):** 23 kanvas bersih dibuat lokal (rembg u2net + isnet, GrabCut, inpaint untuk tangan maneken/hanger di depan kain, buang tiang/teks/bunga) lalu diunggah (0 kredit). Framing: lebar baju 76% (Tunik dibatasi tinggi, hem 90%), kerah 8% dari atas, latar #EFEDE9, 1536×2048. Satu node `PO4_xx` per produk, prompt gaya v4, hanya membaca `KANVAS xx` miliknya sendiri. Tidak ada style master. Semua belum di-run.
- Catatan kualitas kanvas: Gold Hitam (bekas pita di atas kerah agak buram), Daisy ×4 (ujung manset/hem kurang rapi bekas tangan kayu), Tunik ×2 (bekas tangan di-inpaint), Eyelet ×2 (sudut kiri bawah terpotong bekas buket bunga). Prompt meminta model melengkapi kain secara natural; tetap perlu dicek setelah generate.
- Script lokal ada di scratchpad sesi (`tools/po_build.py`, `po/params.json`); belum dipindahkan ke repo.
- **Pembersihan page Product Only (29 Nov, atas permintaan user):** dihapus panel 1–9 lama (23 SRC + 23 PO_xx yang membaca style master), PO_00 (hasil gagal), SRC v2, PO_00 v2, PO_00 v3, dan SRC Teal asli. Gambar hasil generate tetap ada di library Magnific (creation tidak ikut terhapus). Yang tersisa: panel A (SRC v3 + `PO_00 v4 · Velvet Bludru Teal · SUDAH JADI`), panel B (23 KANVAS + 23 `PO4_xx`), dan sticky "CARA PAKAI" yang sudah diperbarui. Page Try Me tidak disentuh.
