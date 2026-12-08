# Hijra Bank: Home Revisi 02

Copy of `../home-revisi-01` (which stays unchanged) with the colour feedback of 7 Dec 2026 applied. See "Revisi 02" below. The rest of this file is the revisi 01 history.

## Revisi 02 (management feedback, 7 Dec 2026)

Option A Genggam was chosen, but its colour felt too brown and warm. Management prefers the tone of `../hero-exploration/option-01/`: ink with a cerulean glow.

| # | Change | Status |
| --- | --- | --- |
| 1 | Hero A now sits on ink (#011419) with a cerulean aurora, as in option 01. The hand is the option 01 cut-out (`hero-genggam-ink.webp`, transparent, screen punched out), placed on a 2200×1228 canvas so the scroll stage still works. White headline, "genggamanmu." in light cerulean, white CTA | Done, interim photo |
| 2 | Every other photo, the Box tiles and the four lifestyle loops are re-graded from warm to neutral-cool daylight (gains R .93 G .985 B 1.06, saturation .88). The videos use a 3D LUT made from the same function, so photo and loop match | Done |
| 3 | Warm section colours replaced: Box band fades to #e6eff8, Soundbox #d7e1ea, Unduh #afafab, tile shadows teal-grey | Done |
| 4 | Second headline lines ("Satu box.", "Hatimu tenang.", …) are cerulean instead of grey | Done, needs review |
| 5 | Nav is white over the dark hero and turns ink as the photo shrinks into the stage card | Done |
| 6 | Magnific Space panel 11 "Revisi 02 — tone cerulean": Hero A v4 (hand and phone on an ink-cerulean studio set), Soundbox still life v3 (ink-cerulean stage), Unduh v4 (cool limestone and cool daylight) | Waiting for generate |

| 7 | "Satu rekening." disappeared from the stage heading (it inherited the hero's white text) | Stage heading set to ink | Done |
| 8 | Panel 11 results: Soundbox v3 and Unduh v4 approved; Hero A v4 phone too small | Hero, cards, goals, Box tiles and lifestyle scenes all rebuilt as prompt nodes on the Space page "Revisi 02 — tone cerulean (generate ulang semua aset)", each with its old photo as composition reference; four Kling loops wired to the new scene stills | Waiting for generate |

| 9 | Hero background looked like studio smoke; the city versions were too busy | Hero A v8a: the revisi 01 hand angle at a calm lake at blue hour (`hero-danau.webp`, screen punched out, quad re-measured). The aurora is removed and a soft ink veil on the left keeps the headline readable. On phones the photo is larger | Done |
| 10 | Text on the soundbox card was garbled; the Netzme badge and Hijra wordmark on the base broke | Dark Soundbox v4 (`produk-soundbox-v4.webp`): the base logos are painted out and the three step captions are redrawn in code ("Scan QRIS", "Masukkan Nominal & PIN", "Transaksi Sukses"). The section is now ink with white text | Done |
| 11 | New cards and goals from the Space page | Kartu: Pendidikan v3 (the child draws a landscape, no living beings), Umrah v2, Rumah v3, Qurban v3. Tujuan: Umrah v2, Qurban v2, Rumah v3 (graded cool) | Done |
| 12 | Box tiles and lifestyle scenes | Tile v2 (white cool faces, background cut out and fitted to the old 566×539 canvas), Scene v4 for QRIS (screen punched out, quad re-measured), Listrik, Pulsa, Kiblat and Al-Qur'an, with the four Kling v4 loops (Al-Qur'an plays forward and back so the 5 s clip loops without a jump). Unduh v4 (cool limestone, screen re-measured) and Hero B v4 (white shirt) | Done, local preview, waiting for deploy OK |
| 13 | Hero headline lacked contrast on the lake photo | Hero A v9a: the revisi 01 room with sheer curtains in cool daylight (`hero-tirai.webp`). Copy and nav back to ink, "genggamanmu." in deep cerulean. On tablets the photo scales with the screen height so the phone clears the copy | Done, local preview, waiting for deploy OK |
| 14 | Headline too close to the phone; colours too pale | Desktop: the photo keeps its height-based size, but the phone sits at 72% of the width (the photo's left edge fades into the hero colour) and the headline is a little smaller, so there is clear space between them. Hero A is graded deeper cerulean in code (the v9a photo itself is high-key; Hero A v9c is a bolder prompt node if more is needed). The toast is sized to its content and sits above the phone | Done, local preview, waiting for deploy OK |
| 15 | One more hero option with the dark studio photo | Hero C via `?hero=3` (switcher A / B / C): Hero A v5b "h", the revisi 01 hand angle on the ink-cerulean studio, white copy, nav turns ink once the photo shrinks into the stage | Done, local preview, waiting for deploy OK |
| 16 | Hijra Box tiles looked untidy (baked grey shadow and side strips) | Tiles re-cut to a clean rounded square that follows each coloured rim; the soft lift and floor shadow are now CSS | Done, local preview, waiting for deploy OK |
| 17 | Hero A, Unduh and Kartu Qurban | Hero A is now v9b, the curtain room at blue hour (`hero-senja.webp`, white copy, screen re-measured, centred on phones). Unduh v5b: phone on a brushed aluminium block in the ink-cerulean studio, matching the Soundbox section (white copy). Kartu Qurban v4: light blue-grey koko so it matches the other cards. New hero node prompts v11a–f (realistic, minimal) in panel 01d | Done, local preview, waiting for deploy OK |
| 18 | Use v11f, v11a, v11b and v11c as hero options; check whether the reflective Box tiles need a remake | Four more heroes in the switcher (A–G): D Kaca `?hero=4` (fluted glass, white copy), E Plester `?hero=5` (blue-grey wall, ink copy), F Backdrop `?hero=6` (cerulean studio, white copy), G Beton `?hero=7` (white concrete and sky, ink copy). Screens punched with rounded corners so the app sits inside the glass; each photo is placed so its phone lands where A's does, centred on phones. Tiles v3 (panel 04b, one master shape so all five match: same angle, rim and white face) cut to `tile-<id>-v3.webp`; the copy on the face moved a little inside the rim | Done, local preview, waiting for deploy OK |
| 19 | Tile cut untidy (pale band and halo on dark); soundbox base looks bent; Hero E thumb edge jagged and UI touching the palm | Heroes D–G: screen glass re-measured; the hole now stops a bezel-width inside the phone outline, fingers on the glass stay in front with a soft edge, so the app never reaches the hand. Tiles v3 re-cut from the front face plus measured rim width, so the pale glass side is gone and the edge is clean on light and dark. Soundbox: the bent base came from an earlier logo removal; now the original Soundbox v4 (straight base) is retouched in Magnific with a mask over only the Netzme badge and hijra wordmark, saved as `produk-soundbox-v5.webp` (node "Soundbox v5" generated but rejected) | Done, local preview, waiting for deploy OK |
| 20 | Drop hero option B Langit; stop at F | Switcher now A Genggam, B Studio, C Kaca, D Plester, E Backdrop, F Beton (`?hero=1..6`) | Done, local preview, waiting for deploy OK |

## Revisi 01

Revision of the Hijra Bank homepage after the client feedback of 3 Dec 2026. Built from hero option 1 (Genggam) of `../home-exploration`, which stays unchanged. Static HTML, CSS and vanilla JS. It reuses `../home-exploration/shared/core.css`, `core.js` and `js/nav.js`.

Preview from the repo root, for example `npx http-server -p 4179 -c-1`, then open <http://127.0.0.1:4179/hijra-bank/home-revisi-02/>.

- `?hero=1` (default) Genggam: a hand holds the phone on ink with a cerulean glow (revisi 01: a bright cream room), and the live Hijra Box list runs inside the phone.
- `?hero=2` Studio: the same hand on the ink-cerulean studio, white copy.
- `?hero=3` Kaca, `?hero=4` Plester, `?hero=5` Backdrop, `?hero=6` Beton: the same hand and phone on four minimal backgrounds (v11f, v11a, v11b, v11c).
- Langit (the old option B) is retired; the switcher runs A–F.
- `?clean` hides the hero switcher.

The lifestyle loops are `assets/video/loop-<listrik|pulsa|kiblat|quran>.mp4`, listed in `LOOPS` in `js/revisi.js`. `produk-soundbox-v2.webp` has a plain black screen; the receipt is pinned onto it in code (quad in the `soundbox()` block).

## Feedback tracker

| # | Client feedback | Action in this revision | Status |
| --- | --- | --- | --- |
| 1 | Option 1 is closest, but much has to change | Rebuilt on option 1's idea (phone and Hijra Box) at a new URL | Done |
| 2 | Follow revolut.com and Revolut Pay | Big two-line headlines, full-bleed photos, rounded photo cards, glass UI chips, a dark product section, a savings section with goal chips | Done |
| 3 | Photoshoot approach: real, glossy, light reflections, exclusive | All key visuals are photoreal renders (Magnific, Nano Banana Pro 2K), with no illustration | Done |
| 4 | Main message: Hijra has a good mobile banking app | The real app UI sits on the phone in the hero and in Unduh. Every scene card shows an in-app result | Done |
| 5 | Hijra Box as reflective boxes | Chrome, cerulean, navy, pearl and glass cubes in the hero and the Hijra Box section | Done |
| 6 | Punchy copy | "Bank syariah. Di genggamanmu.", "Scan. Bayar. Beres.", "Satu rekening. Banyak tujuan.", "Setiap pembayaran. Terdengar.", "Aman itu standar. Bukan bonus." | Done, needs client review |
| 7 | Scene: QRIS payment at the QRIS Soundbox Syariah Hijra × Netzme | Café scene with the soundbox, plus a dark product section with the soundbox render | Done |
| 8 | Scenes: qibla, Quran, electricity, pulsa and data | One photo card each, with a glass chip showing the in-app result | Done |
| 9 | Managing savings with Hijra Box | Full-bleed goal photos (Umrah, Qurban, Rumah pertama) with a live Hijra Box card | Done |
| 10 | Several young models, men or women; women's aurat covered | Three recurring young models. Every woman wears a hijab covering hair, neck and chest, with long loose sleeves | Done |

## Revision round 2 (internal review, 4 Dec 2026)

| # | Feedback | Action | Status |
| --- | --- | --- | --- |
| 1 | Headline should be "Bank syariah digital. Di genggamanmu." | Done; headline size reduced so it clears the phone | Done |
| 2 | Hero lead feels stiff | "Dari kopi pagi sampai tabungan umrah, semua urusan uangmu beres dalam satu aplikasi. Tenang, karena semuanya sesuai syariah." | Done, needs review |
| 3 | Drop "Hidup syariah. Tanpa ribet." | Hero B now "Tenang bertransaksi. Sesuai syariah." | Done, needs review |
| 4 | Hero B: male model instead of the woman | Node "Hero B v3 — pria muda di langit" (panel 07) | Waiting for generate |
| 5 | Hero A: the cubes look messy | Nodes "Hero A v3a — genggam bersih" and "Hero A v3b — HP still life di travertine" | Waiting for generate |
| 6 | QRIS scene: use the app UI from the QRIS Soundbox film | The film's "QRIS Payment Successful" receipt, rebuilt in HTML and pinned onto the phone screen | Done |
| 7 | Lifestyle photos differ in tone; match the Al-Qur'an photo | Panel 07 scene v3 nodes for listrik, pulsa, kiblat and Al-Qur'an, each using the Al-Qur'an v1 photo as a colour reference | Waiting for generate |
| 8 | Al-Qur'an scene: a man, in a place of worship | Node "Scene v3 — Baca Al-Qur'an di masjid (pria)" | Waiting for generate |
| 9 | Hijra Box 3D cubes unattractive | Cubes removed; replaced by a fan of the app's real Hijra Box cards that fill up on scroll | Done |
| 10 | Alternative to "Aman itu standar. Bukan bonus." | "Uangmu terjaga. Hatimu tenang." | Done, needs review |

## Revision round 3 (internal review, 4 Dec 2026)

| # | Feedback | Action | Status |
| --- | --- | --- | --- |
| 1 | The fanned Box deck works, but the boxes should look real and reflective, like Revolut | Panel 08 in the Space: a master tile (Haji & Umrah) and four tiles that copy its shape, camera and light. Names, balances and progress stay live in code on the tile face | Waiting for generate |
| 2 | New angle for "dan bisa langsung dipakai bayar" | "Pisahkan uangmu per niat, biar tabungan umrah tidak tercampur uang jajan. Setiap box punya target dan progresnya sendiri." | Done, needs review |
| 3 | The Box card on the goal photos should be a real reflective asset too | Will use the same panel 08 tiles | Waiting for generate |
| 4 | The Unduh mock-up looks off | Replaced with the travertine still life: thin black bezel kept, status bar and Dynamic Island added, messy bottom of the screenshot covered by the tab bar, soft glass glare, no mismatched floor reflection | Done |
| 5 | Round 2 images generated | Hero A (clean hand), hero B (man), listrik, pulsa, kiblat and Al-Qur'an (man in a mosque) are in the page | Done |

## Revision round 4 (internal review, 4 Dec 2026)

| # | Feedback | Action | Status |
| --- | --- | --- | --- |
| 1 | Hero to section 2 should feel continuous, like Revolut | Scroll stage: the hero photo shrinks into the middle card, four Hijra Box photo cards (Pendidikan, Umrah, Rumah, Qurban, from panel 09) slide in beside it under "Satu rekening. Banyak tujuan." | Done |
| 2 | Drop "Versi sebelumnya" from the switcher | Removed | Done |
| 3 | "Tinggal tap" copy | "Token listrik? Beres dari sofa." | Done, needs review |
| 4 | Lifestyle photos should move | Four Kling 3.0 loops (720p, 5 s, same start and end frame) in `assets/video/`, 130–210 KB each. They play muted over the photo while on screen | Done |
| 5 | "Pembayaran berhasil" icon in cerulean | #069ec6 on the QRIS chip and the hero toast | Done |
| 6 | Reflective box tiles generated | Used in the Box deck (pointer tilt, light sweep) and as the goal card, with live name, balance and progress on the face | Done |
| 7 | Soundbox headline looked untidy | "Setiap pembayaran, langsung terdengar." on two clean lines | Done, needs review |
| 8 | Unduh phone cut off when zoomed out | The photo keeps its height on wide screens and fades into the backdrop | Done |
| 9 | "Uangmu terjaga" should follow the Box section | New order: stage, Hijra Box, ring overview, Aman, Gaya hidup, Soundbox, Manifesto, Unduh | Done |
| 10 | Revolut Pro ring visual | New dark section: interactive ring of all box balances over the phone lying on a dark stage | Done |
| 11 | Revolut Pro product still life | The Soundbox section is now a light still life: phone and QRIS Soundbox on aluminium and glass blocks. The phone shows the app's QRIS receipt, and its amount changes with the soundbox's "Pembayaran diterima" bubble | Done, needs review. Ask if the previous dark version should come back |
| 12 | Shield should shine like Revolut | Coded light sweep masked to the shield's shape, plus a pointer tilt | Done |

## Revision round 5 (internal review, 4 Dec 2026)

| # | Feedback | Action | Status |
| --- | --- | --- | --- |
| 1 | New copy for hero B | "Uang tertata. Hidup lebih lapang." Lead: "Bayar, menabung, dan atur setiap tujuan dari satu aplikasi yang sesuai syariah." | Done, needs review |
| 2 | Stage subheadline in one line | "Setiap niat punya Hijra Box sendiri, semuanya dalam satu rekening." | Done |
| 3 | "Diawasi OJK dan Bank Indonesia" | Trust bar on the stage card and the hero legal line | Done |
| 4 | Tile shadows collide | Baked floor shadows trimmed from the tile cutouts; one soft CSS contact shadow under each tile | Done |
| 5 | Box subheadline too long | "Pisahkan uangmu per niat, lengkap dengan target dan progresnya." | Done |
| 6 | Take out the ring section | Hidden with `hidden` on `#ringkasan`; markup and JS kept | Done |
| 7 | Coded shield shine looks bad | Removed. Kling loop `assets/video/perisai-kilau.mp4`: the shield was cut from frame 1 with a matte and composited on the section colour (#f3f5f5), edges faded | Done |
| 8 | Al-Qur'an clip hardly moves | New Kling clip with clear lip movement, played forward then backward (10 s) so it loops without a jump | Done |
| 9 | Soundbox subheadline too long | "Setiap pembayaran QRIS diumumkan lewat suara. Kasir tak perlu cek ponsel." | Done |
| 10 | Still life lighting and blocks do not match | `produk-soundbox-v2.webp`: matching aluminium blocks and one key light; screen quad re-measured, section colour #e3e1db | Done |
| 11 | Manifesto film cropped left and right | The film is 4:1; the frame now uses 4:1, controls sit below it on mobile | Done |

## Revision round 6 (internal review, 4 Dec 2026)

| # | Feedback | Action | Status |
| --- | --- | --- | --- |
| 1 | "Uangmu bergerak dengan tujuan." broke into three lines | Two fixed lines, wider heading column | Done |
| 2 | Lifestyle chips need more highlight and interaction | Each chip replays its in-app moment while on screen: processing spinner, green check, amount counting up, a light sweep, then a detail line (token number, number and operator, QRIS ref, next prayer time, murottal with an equaliser). Hover or tap the photo to open the detail | Done, needs review |
| 3 | Assets generated | Shield video, Al-Qur'an v2 and still life v2 are in the page | Done |

## Revision round 7 (internal review, 4 Dec 2026)

| # | Feedback | Action | Status |
| --- | --- | --- | --- |
| 1 | Hijra Box cards feel static | Coded shine now actually shows (its mask path was broken, so it never rendered). The light sweeps the row in sequence, the boxes float gently, and every ~2.6 s one box gets a top-up: "+Rp…" pill, the balance counts up, the bar grows | Done |
| 2 | The receipt on the soundbox phone looked messy | New clean Indonesian receipt for that phone: big check, "Pembayaran berhasil", amount, four rows, "Selesai". No watermarks | Done |
| 3 | Soundbox copy | "1st Soundbox syariah pertama di Indonesia" pill and the paragraph removed. Netzme logo is now the long wordmark (`assets/photo/netzme-logo.webp`) | Done |
| 4 | Unduh paragraph | "tanpa ke kantor cabang" removed | Done |
| 5 | Make the café phone move | The phone loops through three screens in step with the chip: camera scan with a moving line (chip "Memindai QRIS…"), then a processing spinner ("Memproses QRIS…"), then the clean receipt. The "Pembayaran diterima" bubble pulses when it lands | Done |
| 6 | Black gaps around the soundbox phone UI | The receipt is drawn slightly larger and clipped to the exact screen shape taken from the photo (`assets/photo/produk-screen-mask-r9.png`), so it fills the screen. The mask is inset slightly so a thin black bezel shows on every side, the left included | Done |
| 7 | Number transition on that phone looked odd | Removed: the amount now just changes | Done |
| 8 | Kolaborasi line placement | Moved above the headline as the section's opening line | Done |
| 9 | Soundbox copy felt unbalanced | Rebuilt as one block: KOLABORASI label with both logos, headline, one-line lead ("QRIS Soundbox Syariah untuk warung, kafe, dan tokomu."), a hairline, the three points as icon columns, and a dark "Tentang QRIS Soundbox" button. On mobile the points stack as a list | Done, needs review |
| 10 | Black bezel too thick; "Selesai" looked tilted | Bezel halved. The screen's top and bottom edges were re-measured away from the rounded corners (the old fit read the corners and came out too flat at the bottom), so the UI now follows the phone's perspective | Done |
| 11 | Hero phone UI looked imperfect | The photo's screen cut-out was checked against the mapping (within 2 px). The app was drawn slightly oversize and ran into the rounded corners, so the tab bar and right edge were clipped. Now mapped 1:1, status bar, header and cards inset from the corners, tab bar floats inside the screen with a white fade behind it | Done |
| 12 | Hero phone: thick black at the bottom | The photo's own cut-out was ragged and its bottom bezel thick. The screen in `hero-genggam-r9.webp` is now redrawn as a clean rounded rectangle in the phone's perspective with an even thin bezel, and the app maps onto it 1:1. Original photo kept in the session scratchpad (`hero-genggam-orig.webp`) | Done |
| 13 | Phone view (393 px) felt untidy | Hero photo now grows with the screen height, so there is no empty band above the copy; A/B switcher moved under the navbar. Stage: trust strip stacks so the full OJK line fits, and the finished card row can be swiped one card at a time with dots. Box deck: three boxes with space between them. Goal: photo on top, chips, headline and box below it, each photo framed on its subject. Lifestyle chips are compact, placed clear of the people, and the detail line opens only on tap | Done |

## Page structure

| # | Section | Notes |
| --- | --- | --- |
| 1 | Hero stage | Option A or B. On scroll the photo becomes the middle card of a row of Hijra Box cards ("Satu rekening. Banyak tujuan.") |
| 2 | Hijra Box (`#box`) | Fan of reflective box tiles, then full-bleed goals with chips |
| 3 | Ringkasan (`#ringkasan`) | Hidden for now (round 5). Dark section, ring of all box balances |
| 4 | Keamanan (`#aman`) | Chrome shield video loop with a light sweep, four trust points |
| 5 | Gaya hidup (`#gaya-hidup`) | QRIS (wide card), listrik and pulsa/data, kiblat and Al-Qur'an |
| 6 | QRIS Soundbox (`#soundbox`) | Light still life of the phone and soundbox; the receipt on the phone and the voice bubble share the amount |
| 7 | Manifesto (`#tentang`) | The existing Hijra Manifesto video |
| 8 | Unduh (`#unduh`) | Phone standing on travertine with the real app home screen, QR and store badges |
| 9 | Footer | Same as home-exploration |

The nav adds "Bersama Hijra" under Tentang Hijra, linking to `../bersama-hijra/`.

## Assets

- `assets/photo/*.webp` were generated in the Magnific space "Hijra Bank — Revisi Revolut" and exported at 1000 to 2400 px.
- `hero-genggam-ink.webp` (revisi 02) and `hp-still.webp` have a transparent screen. The app UI sits behind the photo and is mapped onto the screen with a homography (`pin()` in `js/revisi.js`). The quads are measured from the photos. If a photo is replaced, its quad must be measured again.
- `../home-exploration/shared/core.js` now reads `window.HB_ROOT` for its icon and tab bar paths. The default stays empty, so home-exploration behaves as before.

## To confirm before showing the client

- The small print on the soundbox's QR card in the render is not legible text. It is fine at section size. Replace it with a real product photo or the real card artwork before launch.
- The "h" on the chrome shield is close to, but not exactly, the Hijra symbol. Ask the brand team, or swap in a 3D model of the real mark.
- The 295° qibla bearing is the approximate value for Jakarta. All nominal values are illustrative.
- "Dikunci PIN" and "Perlindungan dari penipuan QRIS" come from earlier product copy. Compliance should confirm the OJK, BI, LPS and DPS wording, as on home-exploration.
- The app home screenshot in Unduh is the demo account already used on home-exploration.
