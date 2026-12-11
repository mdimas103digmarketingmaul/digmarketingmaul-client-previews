import { business } from './business.ts';

/**
 * Default message WhatsApp per konteks. Selalu menyebut brand website baru
 * agar operator dapat membedakan sumber lead dari website lama.
 * Jangan menambahkan UTM, GCLID, atau data pribadi ke pesan.
 */
const b = business.brand;

export const waMessages = {
  home: `Halo, saya mendapatkan informasi dari ${b}. Saya ingin menanyakan jasa sedot WC. Mohon info estimasi biaya dan ketersediaan teknisi.`,
  general: `Halo, saya dari ${b}. Saya ingin konsultasi layanan sanitasi. Mohon informasinya.`,
  services: `Halo, saya dari ${b}. Saya ingin menanyakan layanan yang sesuai untuk kendala sanitasi saya.`,
  harga: `Halo, saya dari ${b}. Saya ingin konsultasi estimasi biaya layanan sanitasi.`,
  area: `Halo, saya dari ${b}. Saya ingin mengecek apakah lokasi saya termasuk area layanan.`,
  kontak: `Halo, saya dari ${b}. Saya ingin bertanya tentang layanan sanitasi.`,
  booking: `Halo, saya dari ${b}. Saya ingin langsung konsultasi tanpa mengisi form. Mohon dibantu.`,
  about: `Halo, saya dari ${b}. Saya ingin bertanya tentang layanan dan cara pemesanan.`,
} as const;

export type WaContext = keyof typeof waMessages;
