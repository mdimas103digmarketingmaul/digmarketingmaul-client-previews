"""Line icons in the navbar style (48 grid, round 2.5 stroke). They replace the 3D icons on the cards (22 Dec 2026).
The Hijra Box icons in the app mock-ups stay 3D, as the user asked."""

D = {
    # deposito
    'kalender': '<rect x="8" y="10" width="32" height="30" rx="4"/><path d="M8 18h32M16 6v8M32 6v8M16 26h2M23 26h2M30 26h2M16 32h2M23 32h2"/>',
    'rupiah': '<rect x="5" y="13" width="38" height="22" rx="3"/><circle cx="24" cy="24" r="5"/><path d="M11 24h.01M37 24h.01"/>',
    'tanpa-denda': '<path d="M14 6h20v35l-4-3-3 3-3-3-3 3-3-3-4 3z"/><path d="M19 15h10M19 21h10M19 27h6"/><path d="M8 8l32 32"/>',
    'tumpuk': '<circle cx="24" cy="24" r="17"/><path d="M17 31l14-14"/><circle cx="18" cy="18" r="2.5"/><circle cx="30" cy="30" r="2.5"/>',
    'kubah': '<path d="M7 41h34M12 41V31h24v10"/><path d="M12 31c0-7.5 5.4-12 12-15 6.6 3 12 7.5 12 15"/><path d="M24 16v-5"/><path d="M26.6 5.4A3 3 0 1 0 26.6 9.6 2.4 2.4 0 1 1 26.6 5.4z"/><path d="M21 41v-4a3 3 0 0 1 6 0v4"/>',
    'ulang': '<path d="M38 20A15 15 0 0 0 11.5 14.5"/><path d="M11 7v8h8"/><path d="M10 28a15 15 0 0 0 26.5 5.5"/><path d="M37 41v-8h-8"/>',
    # HRIA
    'uang': '<circle cx="21" cy="21" r="14"/><path d="M31 31l10 10"/><path d="M13.5 25l5-5.5 4 3.5 6.5-7.5"/><path d="M25 15.5h4v4"/>',  # see where it goes, watch it grow
    'pilih': '<path d="M9 14h5.5M21.5 14H39M9 24h17.5M33.5 24H39M9 34h9.5M25.5 34H39"/><circle cx="18" cy="14" r="3.5"/><circle cx="30" cy="24" r="3.5"/><circle cx="22" cy="34" r="3.5"/>',
    'tanaman': '<path d="M24 41V22"/><path d="M24 27c-8 0-12-5-12-12 7.5 0 12 4.5 12 12z"/><path d="M24 22c0-7.5 4.5-12 12-12 0 7.5-4.5 12-12 12z"/><path d="M14 41h20"/>',
    # pembiayaan
    'jam': '<circle cx="24" cy="27" r="14"/><path d="M24 27v-7M24 27l5 3M20 6h8M24 6v7M35.5 15.5l3-3"/>',
    'centang': '<circle cx="24" cy="24" r="17"/><path d="M16.5 24.5l5 5 10-11"/>',
    'talangan': '<path d="M7 15h30a4 4 0 0 1 4 4v17a4 4 0 0 1-4 4H11a4 4 0 0 1-4-4z"/><path d="M7 15l23-7 3 7"/><path d="M41 23h-8a4 4 0 0 0 0 8h8"/><path d="M33.5 27h.01"/>',
    'rumah-cepat': '<path d="M7 22L24 8l17 14"/><path d="M12 18v22h24V18"/><path d="M19 27h10M19 32h10"/>',
    'rumah-dp': '<path d="M7 22L24 8l17 14"/><path d="M12 18v22h24V18"/><path d="M19.5 30.5l3.5 3.5 6.5-7.5"/>',
    'rumah-syariah': '<path d="M13 5h15l9 9v29H13z"/><path d="M28 5v9h9"/><path d="M18 21h13M18 27h13"/><path d="M18 36c2-3 4-3 5 0s3 3 6-1"/>',
    # PPOB
    'pulsa': '<rect x="12" y="5" width="24" height="38" rx="4"/><path d="M21 38h6M19 26v4M24 22v8M29 17v13"/>',
    'listrik': '<path d="M27 5L11 27h12l-3 16 17-23H25z"/>',
    'ewallet': '<path d="M7 15h30a4 4 0 0 1 4 4v17a4 4 0 0 1-4 4H11a4 4 0 0 1-4-4z"/><path d="M7 15l23-7 3 7"/><path d="M41 23h-8a4 4 0 0 0 0 8h8"/><path d="M33.5 27h.01"/>',
    'internet': '<path d="M6 19a26 26 0 0 1 36 0"/><path d="M12.5 25.5a17 17 0 0 1 23 0"/><path d="M19 32a8 8 0 0 1 10 0"/><path d="M24 38.5h.01"/>',
    'sekolah': '<path d="M4 19l20-9 20 9-20 9z"/><path d="M12 23v9c0 3 5.4 6 12 6s12-3 12-6v-9M44 19v10"/>',
    'lainnya': '<rect x="8" y="8" width="13" height="13" rx="3.5"/><rect x="27" y="8" width="13" height="13" rx="3.5"/><rect x="8" y="27" width="13" height="13" rx="3.5"/><path d="M33.5 28v11M28 33.5h11"/>',
    # QRIS features and RIPLAY
    'scan': '<path d="M7 16v-6a3 3 0 0 1 3-3h6M32 7h6a3 3 0 0 1 3 3v6M41 32v6a3 3 0 0 1-3 3h-6M16 41h-6a3 3 0 0 1-3-3v-6"/><path d="M15 15h7v7h-7zM26 15h7v7h-7zM15 26h7v7h-7zM26 26h3v3M33 33h.01M26 33h.01M33 26h.01"/>',
    'atur-box': '<path d="M24 6L6 15l18 9 18-9z"/><path d="M6 24l18 9 18-9M6 33l18 9 18-9"/>',
    'riplay': '<path d="M9 11v30a3 3 0 0 0 3 3h21"/><path d="M14 5h15l8 8v26H14z"/><path d="M29 5v8h8"/><path d="M19 20h13M19 26h13M19 32h8"/>',
}


def svg(n, cls='gi', sw=2.5):
    return (f'<svg class="{cls}" viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="{sw}" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{D[n]}</svg>')
