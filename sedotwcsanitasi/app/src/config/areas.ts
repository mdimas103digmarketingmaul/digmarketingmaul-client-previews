import { business } from './business.ts';

/**
 * Area layanan.
 * - `verified`: cakupan sudah dikonfirmasi client → boleh dipakai di copy lokal & schema `areaServed`.
 * - `hasPage`: landing page lokal dibangun (hanya untuk area yang kontennya sudah siap).
 * - `listed`: ditampilkan di daftar area sebagai "tanyakan ketersediaan".
 */
export interface Area {
  slug: string;
  name: string;
  verified: boolean;
  hasPage: boolean;
  listed: boolean;
  /** Sub-wilayah sebagai saran input form (bukan klaim cakupan). */
  districts: string[];
  whatsappMessage: string;
}

const b = business.brand;

// Kecamatan administratif Kota Bekasi (data geografis umum, bukan klaim cakupan).
const kotaBekasi = [
  'Bantar Gebang', 'Bekasi Barat', 'Bekasi Selatan', 'Bekasi Timur', 'Bekasi Utara', 'Jatiasih',
  'Jatisampurna', 'Medan Satria', 'Mustika Jaya', 'Pondok Gede', 'Pondok Melati', 'Rawalumbu',
];

export const areas: Area[] = [
  {
    slug: 'bekasi',
    name: 'Bekasi',
    // Brief: "terutama Bekasi" — fokus utama, tetapi detail kecamatan/kabupaten belum dikonfirmasi.
    verified: false,
    hasPage: true,
    listed: true,
    districts: kotaBekasi,
    whatsappMessage: `Halo, saya dari ${b}. Saya membutuhkan layanan sedot WC di wilayah Bekasi. Mohon informasi biaya dan jadwal.`,
  },
  // Disebut di website lama; belum dikonfirmasi untuk brand baru → tidak ada landing page.
  ...(['Jakarta', 'Depok', 'Bogor', 'Tangerang'] as const).map((name) => ({
    slug: name.toLowerCase(),
    name,
    verified: false,
    hasPage: false,
    listed: true,
    districts: [] as string[],
    whatsappMessage: `Halo, saya dari ${b}. Saya ingin mengecek apakah lokasi saya di ${name} termasuk area layanan.`,
  })),
];

export const getArea = (slug: string): Area | undefined => areas.find((a) => a.slug === slug);
export const areaPath = (slug: string): string => `/sedot-wc-${slug}/`;
export const verifiedAreas = (): Area[] => areas.filter((a) => a.verified);

/** Saran lokasi untuk <datalist> pada form booking. */
export const locationSuggestions = (): string[] => [
  ...areas.map((a) => a.name),
  ...areas.flatMap((a) => a.districts.map((d) => `${d}, ${a.name}`)),
];
