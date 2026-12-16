# Hijra Bank: QRIS (halaman turunan, sample pertama)

Redesign of <https://hijra.id/qris/> in the style of `../home/`.

Preview from the repo root with any static server.

- **Styles**: `../home-exploration/shared/core.css` (tokens, navbar), `../home/css/home.css` (type, photo scene, download, footer), then `css/qris.css` (only what is new here). Navbar and footer are copies of the ones in `../home/index.html`: change both.
- **Copy and assets** come from the live page: feature icons, step icons, four app mockups, RIPLAY PDF link. The icons only exist at 160 px there; replace with the original renders when available.
- **Hero**: `assets/hero-kafe.webp`, the homepage café photo at full size (2528 x 1696, Magnific creation SyuMvTlUb8) with the phone screen cut out. The text on the QRIS stand was garbled in the render and has been redrawn (QRIS tagline, GPN, NETZME OFFICIAL, NMID, three captions); the QR pattern is decorative. The phone loops scan, processing, receipt; a click on the photo replays it; with reduced motion it stays on the receipt. `--sx` in `css/qris.css` sets where the stand starts.
- **New here**: the Hijra Box picker (sample balances) and the steps that play once and can be clicked.
- `js/qris.js` copies `pin()` and the receipt from `../home/js/home.js`.
- `../home/` links its QRIS items to this page.
