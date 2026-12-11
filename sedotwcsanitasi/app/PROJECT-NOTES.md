# PROJECT NOTES — sedotwcsanitasi.id

Terakhir diperbarui: 11 Desember 2026 · Sumber requirement: `MASTER-BRIEF-SEDOTWCSANITASI.md`

## 1. Production blockers (wajib sebelum live)

| # | Item | Status saat ini | Lokasi config |
|---|---|---|---|
| 1 | **Nomor WhatsApp tujuan** | **Selesai:** owner (11 Des 2026) — hanya satu nomor, +62 813-2192-575, untuk WhatsApp & telepon. Nomor provisional 0857 dihapus. | `business.ts` |
| 2 | **Nomor telepon** | **Selesai:** sama dengan nomor WhatsApp; ditampilkan sekali (`isSingleNumber`). | `business.ts` |
| 3 | **Harga** | Owner: harga yang tersedia hanya **sedot WC rumah tinggal** → Rp450.000 / mobil (rit), angka dari referensi yang dikirim owner (mohon dicek sebelum live). Lainnya "Tanya harga". Selang standar 20 m, kelebihan dikenakan biaya per meter. Halaman `/harga/` Preview 1 belum diubah (masih tanpa angka). | `pricing.ts › priceCards` |
| 4 | **Area layanan** | Owner: cukup Jabodetabek, cakupan per kecamatan tidak diperlukan. | `areas.ts` |
| 5 | **Jam layanan, alamat, email** | Alamat dari owner (hanya Jln. Poris Raya No.27 … Pondok Melati, Bekasi 17414) ditampilkan + link Google Maps. Owner (11 Des 2026): "Silahkan contact 24 jam" → `serviceHours: 'Kontak 24 jam'` (kontak, bukan klaim pengerjaan 24 jam). Email belum ada. | `business.ts` |
| 6 | **Legalitas & pembuangan limbah** | Tidak ada klaim PT/izin. Garansi 30 hari dikonfirmasi owner (11 Des 2026); syarat rinci (layanan apa, sejak kapan, cakupan) belum ada — sebaiknya dilengkapi sebelum live. | — |
| 7 | **Layanan tambahan** | Owner menunjukkan daftar layanan website existing (lemak & STP, lumpur/proyek, perbaikan septic). Preview 2 menampilkannya sebagai "Layanan lainnya" dengan deskripsi ditulis ulang. Detail lingkup tetap perlu konfirmasi. | `services.ts › extraServices` |
| 8 | **Metode/alat kerja** | Copy netral ("dikonfirmasi setelah pengecekan"). Konfirmasi alat/armada & batas selang. | `services.ts › reviewNotes` |
| 9 | **Foto & review asli** | Belum ada. Slot dokumentasi hanya tampil di preview; testimoni tidak dibuat. | `index.astro` |
| 10 | **Logo final** | Wordmark sementara + mark sederhana (pipa siku). | `Wordmark.astro`, `public/favicon.svg` |
| 11 | **Sosial media** | `@sedotwcsanitasi.id` direncanakan; link disembunyikan sampai aktif. | `business.ts › social` |
| 12 | **GTM/GA4/GSC/Ads** | Belum ada ID. GTM tidak dimuat selama `PUBLIC_GTM_ID` kosong. | env |
| 13 | **Kebijakan privasi** | Draf sesuai implementasi aktual; perlu identitas pengelola & review hukum. | `kebijakan-privasi.astro` |
| 14 | **Domain/DNS/hosting** | Belum dikonfigurasi. Tidak ada deploy production yang dilakukan. | — |

| 15 | **Garansi & 24 jam (Preview 2)** | Dikonfirmasi owner (11 Des 2026): garansi 30 hari, profesional melayani, utamakan tanpa bongkar (pekerjaan rapi), kontak 24 jam → tampil di strip keunggulan, caption cerita, kontak & footer v2. Sisa: syarat garansi tertulis. | `config/v2.ts`, `business.ts` |
| 16 | **Kartu harga (Preview 2)** | Tampil di preview & production karena 1 harga sudah ada. Kartu tanpa harga → "Tanya harga" (link WA). | `pricing.ts › priceCards` |

**Production gate:** semua item di atas di-resolve atau disetujui untuk disembunyikan, lalu build dengan `npm run build` (tanpa `PUBLIC_PREVIEW`).

## 1b. Preview 2 — one-page (`/v2/`)

- Satu halaman: header anchor, hero (H1 "Sedot WC dan Perbaikan Sanitasi Jabodetabek", alamat singkat → Maps, 4 masalah utama → WA, foto armada asli), strip keunggulan, cerita 4 adegan, layanan (kartu foto/ilustrasi + "Pesan layanan"), "Kapan harus panggil", 02 Cek masalah, harga, peta area, FAQ, form booking (06) di bawah. Tidak menautkan halaman lain.
- Tombol "Pesan layanan" / masalah / area mengisi form booking in-page (`data-book-*`, allowlist, tanpa menulis ke URL; event `booking_prefill` tanpa PII).
- **Foto armada:** cutout Magnific dari foto asli owner. Plat nomor **tidak** disensor (arahan owner). Latar hero: panel studio hijau + jalan, tanpa peta (peta di belakang truk dinilai tidak profesional).
- **Peta Jabodetabek:** batas wilayah geoBoundaries IDN ADM2 (CC BY 3.0 IGO, atribusi wajib di figcaption), disederhanakan. GADM tidak dipakai (lisensi non-komersial). Posisi pin kantor perkiraan.
- **Ikon 3D & ilustrasi cerita:** dari Space Magnific (node 10–13, 20–23 v2), di-generate oleh owner. Background ikon dihapus lewat skrip. Label "Ilustrasi, bukan dokumentasi pekerjaan" dan badge "Ilustrasi" di kartu layanan dihapus atas arahan owner (11 Des 2026). Scene 3: logo merek kendaraan di gril ditutup; tulisan brand di tangki adalah teks SVG (bukan bagian gambar). Scene 1: gumpalan/genangan cokelat diubah abu-abu kebiruan (feedback: jangan menjijikkan).
- Revisi 11 Des 2026 (lanjutan): strip keunggulan 6 item (Garansi 30 hari, Utamakan tanpa bongkar, Biaya transparan, Kontak 24 jam, Profesional melayani, Area Jabodetabek) dengan ikon kode baru; truk di kartu layanan diperkecil supaya roda tidak terpotong; spacing antar section dirapatkan (padding section, head, subjudul; kartu layanan lebih pendek di mobile).
- Link preview (WhatsApp/sosmed): v2 memakai `public/og-v2.jpg` (foto armada + H1 + 3 klaim). Pada build preview, og:url/og:image/canonical memakai host preview (`PUBLIC_PREVIEW_ORIGIN`) supaya gambar bisa dimuat; build production tetap memakai sedotwcsanitasi.id.
- Ikon layanan/masalah memakai ilustrasi kode (SVG) supaya konsisten (arahan owner); ikon 3D Magnific disimpan tapi tidak dipakai. Ikon pipa 3D v1 ditarik karena gumpalan cokelat terlihat jorok.
- Kartu layanan: satu CTA "Pesan layanan" + tombol ikon WhatsApp. Header & hero tidak menampilkan nomor telepon. Footer tanpa link kebijakan privasi.
- Strip keunggulan: "Biaya transparan" (ikon struk + centang, tanpa simbol dolar).
- Form booking: panel "Preview pesan WhatsApp" di samping form, ikut berubah setiap input (hanya DOM, tidak disimpan; isi = pesan yang dikirim, diuji E2E).
- Model cerita: laki-laki (feedback owner: v1 perempuan berkerudung berlengan pendek tidak sesuai).
- Production build `/v2/` tetap `noindex` dan tidak masuk sitemap.

## 2. Keputusan teknis

- **Astro 5 + TypeScript, static-first.** Repo `digmarketingmaul-client-previews` adalah workspace statis tanpa build; source diletakkan di `sedotwcsanitasi/app/`, hasil build preview di `sedotwcsanitasi/preview/` agar bisa dilayani Cloudflare Pages repo tersebut. Folder `app/` siap dipindah ke repo production.
- **Tanpa framework UI / tanpa hydration.** Interaksi = vanilla TS kecil (booking ±13 KB, analytics <1 KB). Problem selector beranda murni CSS (`:has()` + radio), bekerja tanpa JS.
- **Mode preview vs production** via `PUBLIC_PREVIEW`. Preview: `noindex`, robots Disallow, sitemap kosong, penanda kuning "Perlu konfirmasi", panel "Catatan review" (bisa disembunyikan). Production: semua penanda tidak dirender sama sekali (diverifikasi: 0 file HTML production mengandung penanda).
- **Canonical selalu absolut ke `https://sedotwcsanitasi.id`** (tanpa base path preview). Tidak ada canonical/redirect lintas domain ke website lama.
- **Sitemap & robots** dibuat sendiri (`sitemap.xml.ts`, `robots.txt.ts`) dari registry `pages.ts` — bukan `@astrojs/sitemap` — agar hanya halaman published yang masuk.
- **JSON-LD:** `WebSite` + `Organization` (beranda), `Service` (layanan & area), `BreadcrumbList`. `LocalBusiness`, `areaServed`, `contactPoint`, `priceRange`, rating, alamat, geo, jam **tidak** ditambahkan sampai terverifikasi (otomatis muncul untuk `areaServed`/`contactPoint` saat flag verified diaktifkan). FAQPage schema tidak dipakai.
- **Font:** Plus Jakarta Sans Variable, self-host via `@fontsource-variable` (OFL), `font-display: swap`, subset via `unicode-range`.
- **Security headers:** `public/_headers` (CSP kompatibel GTM, HSTS, nosniff, frame-ancestors none, Permissions-Policy menolak geolocation/camera/mic). GTM dimuat lewat file eksternal `js/gtm-loader.js` (ID divalidasi `^GTM-[A-Z0-9]+$`).
- **`@astrojs/check` di-pin ke 0.9.4 + override `@astrojs/language-server@2.15.4`**: versi terbaru language-server tidak kompatibel dengan compiler Astro 5 (error `convertToTsx is not a function`). Hapus override saat upgrade ke Astro 6.

## 3. Yang telah dibuat

### Halaman (12 + 404)
`/`, `/layanan/`, `/layanan/sedot-wc/`, `/layanan/wc-mampet/`, `/layanan/saluran-mampet/`, `/area-layanan/`, `/sedot-wc-bekasi/`, `/harga/`, `/booking/`, `/tentang-kami/`, `/kontak/`, `/kebijakan-privasi/`, `404`.
Belum dibuat (sesuai brief, menunggu aset/validasi): `/dokumentasi/`, `/blog/`, `/layanan/komersial/`, landing area selain Bekasi.

### Identitas visual
- Konsep **"gambar potongan teknik"**: ilustrasi cross-section rumah (kloset A, pipa B, septic tank C, saluran D, armada) dengan label anotasi monospace, kertas grid, title block "Gbr. 01 · Ilustrasi". Diberi label jelas sebagai **ilustrasi**, bukan dokumentasi.
- Hijau terang (`#22C55E`) untuk aksen/ilustrasi/pipa; tombol `#15803D` + teks putih (kontras ±5:1, AA); lime `#A3E635` hanya dengan teks gelap; section kontras deep forest.
- Motif pipa sebagai penghubung (langkah "cara kerja", CTA band, OG image).

### Contextual WhatsApp
- Semua CTA → `buildWhatsAppUrl()` (`lib/whatsapp.ts`) dengan nomor dari `business.ts`, `encodeURIComponent`, link native `<a target="_blank" rel="noopener noreferrer">` (berfungsi tanpa JS).
- Pesan per konteks: beranda, layanan (3), area (5), harga, kontak, booking-langsung, tentang, problem selector (5). Semua menyebut `sedotwcsanitasi.id`; tanpa UTM/GCLID/URL.
- Fallback: halaman kontak (salin nomor), booking (salin pesan + teks pesan lengkap + nomor).

### Smart Booking Form (`/booking/`)
- 3 langkah dengan progress indicator, tombol kembali, validasi inline (`aria-invalid`, `aria-describedby`, fokus ke error pertama), heading difokus saat pindah langkah, live region status.
- Conditional: jarak parkir & akses septic tank hanya untuk *Sedot WC* / *Belum tahu*; date picker hanya untuk *Terjadwal* (min = hari ini WIB, maks 60 hari, validasi tanggal nyata).
- Prefill dari link internal (`?layanan=`, `?area=`, `?masalah=` — hanya ID allowlist), query lalu dihapus dari address bar.
- Ringkasan + tombol "Ubah" per baris + "Lihat isi pesan WhatsApp".
- Keamanan input: trim, batas panjang, buang tag HTML & `<>`, tolak skema `javascript:/data:/vbscript:/file:`, render via `textContent`, URL tidak dijadikan link aktif.
- Data hanya di DOM selama sesi; tidak ada localStorage/sessionStorage/cookie/server.
- Setelah klik: WhatsApp dibuka oleh klik user; panel instruksi "tekan Kirim" + "Pesanan belum terkonfirmasi"; tidak ada status "booking berhasil".

### Measurement
`lib/analytics.ts` → `dataLayer.push` hanya jika GTM ada; parameter allowlist (`cta_location`, `service_id`, `area_slug`, `page_path`, `step_number`) dengan validasi nilai (tanpa spasi/teks bebas).

| Event | Trigger |
|---|---|
| `click_whatsapp` | klik CTA WA biasa (`[data-wa-cta]`) |
| `click_phone` | klik tel (aktif setelah telepon diverifikasi) |
| `booking_start` | interaksi pertama di form |
| `booking_step_complete` | langkah valid selesai |
| `booking_whatsapp_click` | klik "Lanjutkan ke WhatsApp" setelah valid (tidak memicu `click_whatsapp` → tidak double count) |

**Saat memasang GA4:** nonaktifkan/atur *Enhanced measurement › Outbound clicks* agar `link_url` (berisi `?text=` pesan) tidak terkirim, atau pakai filter/redaksi. Gunakan `booking_whatsapp_click` **atau** `click_whatsapp` sebagai primary conversion di Google Ads, jangan keduanya. Klik = proxy, bukan lead pasti.

## 4. Pengujian yang telah dijalankan (11 Des 2026)

- `npm run check` → 0 error, 0 warning, 0 hint.
- `npm test` → 16/16 lulus (encoding wa.me: spasi, `&`, `#`, `?`, `%`, `+`, newline, em dash, ✓, karakter non-ASCII; format pesan sesuai brief; validasi WIB; conditional; sanitasi; allowlist analytics).
- `npm run build` & `npm run build:preview` → sukses (13 halaman).
- Headless Chrome (CDP) di preview lokal:
  - 13 halaman × 320/375/390/768/1024/1440 px: tanpa horizontal overflow, tepat 1 H1 per halaman, tanpa error JS.
  - E2E booking (41 cek) lulus: prefill, required, fokus error, back/next mempertahankan input, conditional fields, tanggal lampau ditolak, edit dari ringkasan, `window.open` di-stub (**tidak ada pesan nyata terkirim**), URL tujuan & isi pesan = preview, fallback, tanpa storage, dataLayer tanpa PII, tanpa double count, semua CTA WA memakai nomor yang sama.
  - Verifikasi output: production tanpa penanda review & `index, follow`; preview seluruhnya `noindex`.

**Belum diverifikasi:** perilaku di perangkat iOS/Android nyata (pembukaan app WhatsApp), Lighthouse/CWV lapangan, screen reader nyata (NVDA/VoiceOver), GTM/GA4 (belum ada ID), deploy Cloudflare.

## 5. Keyword-to-page mapping (seed, tanpa data volume)

| Halaman | Keyword utama (seed) | Catatan |
|---|---|---|
| `/` | jasa sedot wc, sedot wc | Hub semua intent |
| `/layanan/sedot-wc/` | sedot septic tank, jasa sedot wc | Satu halaman untuk sedot WC & septic tank (intent sangat mirip) |
| `/layanan/wc-mampet/` | jasa wc mampet | |
| `/layanan/saluran-mampet/` | jasa saluran mampet | wastafel, floor drain |
| `/sedot-wc-bekasi/` | sedot wc bekasi | Tambah dokumentasi lokal asli |
| `/harga/` | harga sedot wc | Angka setelah disetujui |
| `/area-layanan/` | sedot wc terdekat | |

Keyword "24 jam" hanya dalam arti kontak 24 jam (dikonfirmasi owner); jangan dijanjikan pengerjaan 24 jam. **Task terpisah:** riset Keyword Planner (lokasi target), SERP review, GSC setelah launch — tidak ada volume/CPC/ranking yang dikarang.

## 6. Koordinasi dengan website lama

- pakarsedotwc.id tetap berjalan (developer lain). Tidak ada kode, copy, foto, atau desain yang disalin; tidak ada redirect/canonical lintas domain.
- Google Business Profile: gunakan profil existing, jangan buat duplikat untuk brand marketing baru.
- Google Ads: koordinasikan agar tidak terjadi penayangan ganda yang tidak wajar untuk bisnis yang sama.

## 7. Rekomendasi tahap berikutnya

1. Konfirmasi blocker #1–#5 dengan client → update `business.ts`, `pricing.ts`, `areas.ts`.
2. Uji klik WhatsApp di HP Android & iPhone nyata (tanpa mengirim, atau dengan persetujuan ke nomor uji).
3. Foto asli armada/teknisi/hasil kerja (berizin) → ganti/lengkapi ilustrasi hero, aktifkan `/dokumentasi/`.
4. Pasang GTM + GA4 (DebugView/Tag Assistant), verifikasi GSC, atur outbound-click capture.
5. Landing area berikutnya hanya setelah cakupan & konten lokal unik siap.
6. Tahap lanjut (jika dibutuhkan): kode referensi booking + Google Sheets/Cloudflare D1 untuk rekonsiliasi lead & offline conversion.
