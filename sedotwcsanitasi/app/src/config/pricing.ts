/**
 * Konfigurasi harga. Harga numerik HANYA tampil jika `showNumbers` true dan item sudah disetujui client
 * (dengan satuan & syarat jelas). Website lama menyebut "mulai Rp350.000" (Bekasi) dan "mulai Rp400.000"
 * (homepage) — keduanya BELUM disetujui untuk website baru.
 */
export interface PriceItem { label: string; price: string; unit: string; terms: string }

export const pricing: { showNumbers: boolean; items: PriceItem[]; neutralCopy: string } = {
  showNumbers: false,
  items: [],
  neutralCopy: 'Konsultasikan estimasi biaya sesuai kondisi lokasi.',
};

export const priceFactors: { icon: string; title: string; body: string }[] = [
  { icon: 'tank', title: 'Volume & kondisi', body: 'Ukuran septic tank, seberapa penuh, dan kapan terakhir dikuras.' },
  { icon: 'truck', title: 'Akses kendaraan', body: 'Apakah kendaraan bisa masuk ke depan lokasi atau terhalang gang sempit.' },
  { icon: 'ruler', title: 'Jarak selang', body: 'Jarak dari titik parkir kendaraan ke tutup septic tank atau titik pengerjaan.' },
  { icon: 'toilet', title: 'Jenis kendala', body: 'Pengurasan, WC mampet, atau saluran tersumbat membutuhkan penanganan berbeda.' },
  { icon: 'pin', title: 'Area lokasi', body: 'Lokasi Anda membantu tim memperkirakan jadwal dan ketersediaan teknisi.' },
];

/**
 * Kartu harga (Preview 2, gaya "transparansi harga"). `price: null` → kartu menampilkan "Tanya harga".
 * Kartu tampil (preview & production) bila minimal satu harga sudah disetujui owner.
 */
export interface PriceCard {
  title: string; badge?: string;
  /** Angka yang disetujui owner. null → kartu menampilkan "Tanya harga". */
  price: string | null;
  /** Angka besar alternatif (mis. "20 m") untuk kartu yang bukan harga. */
  highlight?: string;
  unit: string; note: string;
  service: 'sedot-wc' | 'wc-mampet' | 'saluran-mampet' | 'lainnya';
}
export const priceCards: PriceCard[] = [
  // Owner (11 Des 2026): harga yang tersedia hanya sedot WC rumah tinggal. Angka mengikuti referensi yang dikirim owner.
  { title: 'Sedot WC rumah tinggal', price: 'Rp450.000', unit: 'per mobil / rit', note: 'Septic tank rumah dengan kondisi dan akses normal.', service: 'sedot-wc' },
  { title: 'Sedot WC tempat usaha', price: null, unit: 'per mobil / rit', note: 'Kos, kontrakan, ruko, restoran, dan kantor kecil.', service: 'sedot-wc' },
  { title: 'WC atau saluran mampet', price: null, unit: 'per titik', note: 'Penanganan kondisi normal. Sedot septic tank dihitung terpisah.', service: 'wc-mampet' },
  { title: 'Panjang selang', price: null, highlight: '20 m', unit: 'panjang selang standar', note: 'Jarak parkir mobil ke septic tank lebih dari 20 meter dikenakan biaya tambahan per meter.', service: 'sedot-wc' },
];
export const priceFootnote = 'Harga sudah termasuk selang hingga 20 meter. Pekerjaan di luar sedot normal (lumpur padat, pembukaan akses, pekerjaan manual) dijelaskan dan dikonfirmasi dulu sebelum dikerjakan.';
/** Kartu harga tampil (juga di production) bila minimal satu harga sudah disetujui owner. */
export const showPriceCards = (): boolean => priceCards.some((c) => Boolean(c.price));
