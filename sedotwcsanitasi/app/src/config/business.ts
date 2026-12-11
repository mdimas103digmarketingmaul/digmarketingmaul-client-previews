/**
 * SATU-SATUNYA sumber data kontak & identitas bisnis.
 * Komponen/halaman tidak boleh menulis nomor, alamat, atau jam layanan secara langsung.
 *
 * Nilai `null` = data belum dikonfirmasi client → bagian terkait otomatis disembunyikan.
 * Lihat PROJECT-NOTES.md › Production blockers.
 */

export interface Business {
  brand: string;
  domain: string;
  siteUrl: string;
  /** Format internasional tanpa "+", spasi, atau tanda hubung. */
  whatsappNumber: string;
  whatsappDisplay: string;
  /** true setelah client mengonfirmasi nomor WhatsApp tujuan. */
  whatsappVerified: boolean;
  /** Nomor telepon (tel:) — CTA telepon hanya aktif jika terisi DAN phoneVerified. */
  phoneNumber: string | null;
  phoneDisplay: string | null;
  phoneVerified: boolean;
  email: string | null;
  /** Alamat publik — jangan diisi sebelum client menyetujui publikasi alamat nyata. */
  address: string | null;
  /** Versi singkat untuk hero/header. */
  addressShort: string | null;
  /** Jam layanan aktual, mis. "Setiap hari, 08.00–20.00 WIB". Klaim 24 jam hanya bila dikonfirmasi owner. */
  serviceHours: string | null;
  social: {
    instagram: string | null;
    tiktok: string | null;
  };
}

export const business: Business = {
  brand: 'sedotwcsanitasi.id',
  domain: 'sedotwcsanitasi.id',
  siteUrl: 'https://sedotwcsanitasi.id',

  // Dikonfirmasi owner project (11 Des 2026): hanya SATU nomor untuk WhatsApp & telepon (akhiran 575).
  whatsappNumber: '628132192575',
  whatsappDisplay: '+62 813-2192-575',
  whatsappVerified: true,

  phoneNumber: '628132192575',
  phoneDisplay: '+62 813-2192-575',
  phoneVerified: true,

  email: null,
  // Diberikan owner project (11 Des 2026): hanya alamat Jln. Poris Raya yang dipakai.
  address: 'Jln. Poris Raya No.27 RT 006 / RW 013 Rawabacang, Jatirahayu, Pondok Melati, Bekasi 17414',
  addressShort: 'Jln. Poris Raya No.27, Pondok Melati, Bekasi',
  // Owner (11 Des 2026): "Silahkan contact 24 jam" — kontak (WA/telepon) terbuka 24 jam.
  serviceHours: 'Kontak 24 jam',

  social: {
    // Direncanakan @sedotwcsanitasi.id — isi URL lengkap setelah akun benar-benar aktif.
    instagram: null,
    tiktok: null,
  },
};

/** Link Google Maps (pencarian alamat) — tanpa API key, tanpa tracking. */
export const mapsUrl = (b: Business = business): string | null =>
  b.address ? `https://www.google.com/maps/search/?api=1&query=${encodeURIComponent(b.address)}` : null;

export const isPhoneActive = (b: Business = business): boolean =>
  Boolean(b.phoneVerified && b.phoneNumber);

/** true bila WhatsApp & telepon memakai nomor yang sama → tampilkan nomor sekali saja. */
export const isSingleNumber = (b: Business = business): boolean => isPhoneActive(b) && b.phoneNumber === b.whatsappNumber;
