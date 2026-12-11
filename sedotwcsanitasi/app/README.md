# sedotwcsanitasi.id — Website

Website conversion-first untuk layanan sedot WC & sanitasi. Astro 5 + TypeScript, **static-first**.
JavaScript client-side hanya untuk menu mobile, Smart Booking Form, tombol salin, dan event analytics.

> Status: **MVP preview**. Belum siap production. Lihat `PROJECT-NOTES.md` › *Production blockers*.

## Menjalankan

Butuh Node.js ≥ 22.18 (unit test memakai type-stripping bawaan Node).

```bash
npm install
npm run dev            # http://localhost:4321 (mode production, tanpa penanda review)
npm run dev:preview    # dev + penanda "Perlu konfirmasi" & panel catatan review
npm run check          # astro check (TypeScript + template)
npm test               # unit test: link WhatsApp, pesan booking, validasi, analytics
npm run build          # build production → dist/
npm run build:preview  # build preview → ../preview (base /sedotwcsanitasi/preview/)
```

## Deploy

### Production (Cloudflare Pages) — jangan dijalankan tanpa persetujuan pemilik project

Pindahkan folder ini ke repository production sendiri, lalu di Cloudflare Pages:

| Setting | Nilai |
|---|---|
| Build command | `npm run build` |
| Output directory | `dist` |
| Node version | `22` (env `NODE_VERSION=22`) |
| Env | `PUBLIC_GTM_ID` (opsional). **Jangan** set `PUBLIC_PREVIEW`. |

`public/_headers` berisi security headers (CSP, HSTS, dsb.) dan cache untuk `/_astro/*`.
Domain/DNS `sedotwcsanitasi.id` diatur pemilik project, bukan oleh build ini.

### Preview (repo digmarketingmaul-client-previews)

Repo preview melayani file statis apa adanya. Setelah mengubah source:

```bash
npm run build:preview   # menulis ulang ../preview/
```

Lalu commit folder `sedotwcsanitasi/preview/`. Build preview selalu `noindex`, `robots.txt` Disallow, dan sitemap kosong.

## Environment variables

| Variabel | Fungsi |
|---|---|
| `PUBLIC_GTM_ID` | ID Google Tag Manager (`GTM-XXXXXXX`). Kosong → GTM tidak dimuat sama sekali. |
| `PUBLIC_PREVIEW` | `true` → mode preview (noindex + penanda review). Diset otomatis oleh `build:preview`. |
| `PREVIEW_BASE`, `PREVIEW_OUT` | Base path & output dir untuk build preview (diset oleh script). |

Tidak ada secret. Semua env `PUBLIC_*` terlihat di browser.

## Preview 2 (`/v2/`)

One-page di `src/pages/v2/index.astro` + `src/styles/v2.css`, data di `src/config/v2.ts`. Aset gambar opsional diatur di `v2Images` (ikon 3D & ilustrasi cerita di `public/img/v2/`); kosongkan path untuk kembali ke ikon/ilustrasi SVG bawaan. Klaim garansi/24 jam diatur lewat `pendingClaims`.

## Mengubah konten

Semua konten bisnis berasal dari file konfigurasi bertipe di `src/config/`. Halaman tidak menulis ulang nomor, harga, atau area.

| File | Isi |
|---|---|
| `business.ts` | **Satu-satunya** sumber kontak: nomor WhatsApp, telepon, jam layanan, alamat, sosial media. `null` = disembunyikan otomatis. |
| `messages.ts` | Default message WhatsApp per konteks halaman. |
| `services.ts` | Layanan (nama, copy, tanda-tanda, persiapan, FAQ, pesan WA) + layanan pending. |
| `areas.ts` | Area layanan: `verified` (boleh di schema/copy lokal), `hasPage` (bangun landing page), `listed`. |
| `pricing.ts` | Harga. Angka hanya tampil bila `showNumbers: true` dan `items` terisi. |
| `problems.ts` | Pilihan problem selector beranda → layanan & prefill form. |
| `faq.ts` | FAQ umum. |
| `pages.ts` | Registry sitemap & navigasi utama. |
| `review.ts` | Daftar production blocker untuk panel review (hanya mode preview). |

### Contoh umum

- **Nomor WhatsApp dikonfirmasi** → ubah `whatsappNumber`, `whatsappDisplay`, set `whatsappVerified: true` (menambahkan `contactPoint` ke JSON-LD).
- **Telepon diverifikasi** → isi `phoneNumber` (format `62…`), `phoneDisplay`, `phoneVerified: true`. CTA telepon muncul di sticky bar, footer, dan kontak.
- **Area baru siap** → tambah/ubah entri di `areas.ts` dengan `hasPage: true`. Halaman `/sedot-wc-<slug>/` otomatis dibuat & masuk sitemap. Isi konten lokal yang benar-benar unik dulu (hindari doorway page).
- **Harga disetujui** → `pricing.showNumbers = true` + `items: [{ label, price, unit, terms }]`.
- **Instagram aktif** → isi `social.instagram` dengan URL lengkap.

## Struktur

```text
src/
  config/      data bisnis (lihat tabel di atas)
  lib/         whatsapp.ts, booking.ts (logika form, tanpa DOM), analytics.ts, site.ts, schema.ts
  components/  Header, Footer, StickyCta, WaButton, SystemDiagram (ilustrasi), PageHero, …
  layouts/     Base.astro (SEO, OG, JSON-LD, GTM kondisional)
  pages/       route (layanan/[id], sedot-wc-[area], booking, sitemap.xml.ts, robots.txt.ts, …)
  scripts/     booking-form.ts, cta-tracking.ts
  styles/      global.css (design tokens & komponen)
public/        favicon, og-image.png, _headers, js/gtm-loader.js
tests/         unit test (node:test)
```
