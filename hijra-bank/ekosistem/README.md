# Hijra Bank: Ekosistem (halaman turunan kedua)

Redesign of `../bersama-hijra/` in the style of `../home/` and `../qris/`. The old page stays online and unchanged.

Preview from the repo root with any static server.

- **Content**: `../bersama-hijra/js/data.js` and its `assets/` (16 items, 11 partners). `js/ekosistem.js` prefixes the paths, so this page needs that folder. Edit content there; both pages follow.
- **Headlines** per category: `HEAD` in `js/ekosistem.js`. `WIDE` lists the items shown as large event photos; the other partnerships are posters on tinted panels.
- **No photo hero** (user, 16 Dec): the page opens on the heading and the partner logos, laid out as on the old page.
- **Logos missing**: Kemenparekraf, Moria Fund, Artajasa. They show as a monogram with the name until `logo` is set in the data file.
- **Styles**: core.css, then `../home/css/home.css`, then `css/ekosistem.css`. Navbar, download section and footer are copies of the ones in `../qris/index.html`.
- URL keeps the view: `?kategori=`, `?mitra=`, `?detail=`.
