import type { ServiceId } from './services.ts';
import { business } from './business.ts';

/** Problem selector homepage → arahkan ke layanan & form dengan pilihan awal terisi. */
export type Zone = 'wc' | 'pipe' | 'tank' | 'drain' | 'all';

export interface Problem {
  id: string;
  label: string;
  hint: string;
  zone: Zone;
  zoneLabel: string;
  service: ServiceId | 'konsultasi';
  explain: string;
  /** Teks keluhan awal di form booking. */
  complaint: string;
  whatsappMessage: string;
}

const b = business.brand;

export const problems: Problem[] = [
  {
    id: 'sulit-flush',
    label: 'WC sulit di-flush',
    hint: 'Air turun lambat atau tidak turun',
    zone: 'wc',
    zoneLabel: 'Kloset & leher pipa',
    service: 'wc-mampet',
    explain: 'Sering berasal dari sumbatan di kloset atau pipa dekat kloset, terutama jika hanya satu WC yang bermasalah.',
    complaint: 'WC sulit di-flush, air turun lambat.',
    whatsappMessage: `Halo, saya dari ${b}. WC saya sulit di-flush dan airnya turun lambat. Apakah bisa dibantu?`,
  },
  {
    id: 'air-naik',
    label: 'Air naik kembali',
    hint: 'Air atau kotoran naik saat di-flush',
    zone: 'pipe',
    zoneLabel: 'Pipa pembuangan',
    service: 'wc-mampet',
    explain: 'Bisa menandakan sumbatan pada pipa pembuangan. Jika terjadi di beberapa titik sekaligus, septic tank juga perlu dicek.',
    complaint: 'Air naik kembali saat di-flush.',
    whatsappMessage: `Halo, saya dari ${b}. Air di WC saya naik kembali saat di-flush. Apakah bisa dibantu?`,
  },
  {
    id: 'septic-penuh',
    label: 'Septic tank penuh',
    hint: 'Bau, meluap, lama tidak dikuras',
    zone: 'tank',
    zoneLabel: 'Septic tank',
    service: 'sedot-wc',
    explain: 'Jika semua kloset lambat turun, muncul bau, atau sudah lama tidak dikuras, kemungkinan septic tank perlu dikuras.',
    complaint: 'Septic tank sepertinya penuh.',
    whatsappMessage: `Halo, saya dari ${b}. Septic tank di tempat saya sepertinya penuh. Mohon informasi estimasi biaya dan jadwal sedot WC.`,
  },
  {
    id: 'saluran-tersumbat',
    label: 'Saluran tersumbat',
    hint: 'Wastafel, dapur, atau floor drain',
    zone: 'drain',
    zoneLabel: 'Saluran & wastafel',
    service: 'saluran-mampet',
    explain: 'Lemak, sisa makanan, rambut, dan endapan sabun adalah penyebab umum saluran mengalir lambat.',
    complaint: 'Saluran tersumbat, air menggenang.',
    whatsappMessage: `Halo, saya dari ${b}. Saluran/wastafel di tempat saya tersumbat. Apakah bisa dibantu?`,
  },
  {
    id: 'belum-tahu',
    label: 'Belum tahu',
    hint: 'Ceritakan gejalanya saja',
    zone: 'all',
    zoneLabel: 'Seluruh sistem',
    service: 'konsultasi',
    explain: 'Tidak apa-apa. Ceritakan gejala yang Anda lihat, tim akan membantu menentukan layanan yang sesuai.',
    complaint: '',
    whatsappMessage: `Halo, saya dari ${b}. Saya ada kendala sanitasi tapi belum tahu penyebabnya. Boleh saya konsultasikan?`,
  },
];
