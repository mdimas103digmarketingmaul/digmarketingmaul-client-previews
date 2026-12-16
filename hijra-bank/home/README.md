# Hijra Bank: Home (pilihan final)

Copy of `../home-revisi-02/` (unchanged) with the chosen hero, A Genggam, and the navbar from "Komparasi Sitemap Hijra Bank - Saat Ini vs Usulan Baru". History of the sections: see the README there.

Preview from the repo root with any static server.

- **Hero**: A Genggam only, no switcher and no `?hero=`. `hero-genggam.webp` (2752x1536) is cut again from the original photo (Magnific node "Hero A v9b"): the screen hole follows the app's own rounded shape, the fingers on the glass are masked along their real contour with a soft edge and cast a small shadow on the screen. The hole and the quad in `js/home.js` belong together: change one, re-cut the other.
- **Navbar**: Layanan, Ekosistem, Blog, Tentang Hijra, Bantuan, Mulai Hijra. Every menu item opens a redesigned page in this folder (`../halaman/README.md`).
- Reuses `../home-exploration/shared/` (core.css, core.js, brand assets) and `../home-exploration/js/nav.js`.
- **QRIS photo** (lifestyle section): `scene-qris-v5.webp` is the v4 photo with the stand text redrawn, scaled down from `../qris/assets/hero-kafe.webp`. Same framing, so the screen quad in `js/home.js` is unchanged.
- **QRIS links** (Layanan menu, "Tentang QRIS Hijra", "Tentang QRIS Soundbox", footer) go to `../qris/`.
- **Hero photo, v5 of the cut-out (16 Dec)**: full ring fingertip; the fingers and thumb are relit as if by the bright screen (the photo was shot with the screen off) and the grey shadow on the glass is gone. `.hero__screen::after` tones the app white down to the dusk room.
- **Satu rekening. Banyak tujuan.**: an endless ring of 10 cards (slot 0 is the hero phone). Drifts left at 42 px/s, stops on press, follows the drag, drifts again 2.2 s after release. Pause button, arrow keys when focused, no drift with reduced motion. Logic: `stage()` in `js/home.js`. Card photos `kartu-*-v5.webp` come from Magnific page "Revisi 03".
- **Unduh**: message is now opening an account without queueing. Sources: RIPLAY Hijra Account (no monthly admin fee, no minimum balance for digital, verification by KTP photo, selfie, e-signature) and hijra.id/mulai-hijra ("sepenuhnya online"). Photo: `hp-still-v7.webp`, user's pick "Unduh v7b" (creation XmGPgEqBfo): phone and block face the camera. Screen cut-out 1570,188 to 1915,913 in the 2752×1536 original, radius 44; same quad in `js/home.js` and `../qris/js/qris.js`.
- **Faces (16 Dec)**: the couple in the hero cards is correct and is the face reference (woman: creations 6AsHdFHiJO and LwEB2BqswO; man: tCnwRJDmZJ). The big tab photos are `tujuan-{umrah,qurban,rumah}-v5-{1400,2400,3840}.webp` (srcset), made from the 4K results of Magnific page "Revisi 03", panel 08: Umrah v5b, Qurban v5b, Rumah v5. Crops per screen: end of `css/home.css`. Up to 960 px wide the photo sits above the text so no face is covered.
- **Ring fingertip**: the photographed tip is flat on its upper right side and looked cut off; it is rounded out by about 4 px in `hero-genggam.webp` (?v=6).
- **Padlock icon**: `../home-exploration/shared/assets/icons/lock.webp` had white inside the shackle and a white rim; cleaned. It is a shared, tracked file, so commit it together with this page.
