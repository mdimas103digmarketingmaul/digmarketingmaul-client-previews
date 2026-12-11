/**
 * Konten khusus Preview 2 (one-page). Data bisnis tetap diambil dari business.ts / services.ts / areas.ts.
 * Prinsip: copy minimal; visual (ikon, ilustrasi, peta) yang menjelaskan.
 */
import { business } from './business.ts';
import type { ServiceId } from './services.ts';

const b = business.brand;

export type ColorIconName = 'bolt' | 'cash' | 'receipt' | 'shield' | 'clock' | 'sparkle' | 'medal' | 'truck' | 'pin' | 'toilet' | 'tank' | 'drain' | 'smell' | 'grease' | 'mud' | 'wrench' | 'warning' | 'ban';

/** Masalah utama di hero → link WhatsApp kontekstual (berfungsi tanpa JS). */
export const heroProblems: { id: string; label: string; hint: string; icon: ColorIconName; message: string }[] = [
  { id: 'wc-mampet', label: 'WC mampet', hint: 'Air tidak turun', icon: 'toilet', message: `Halo, saya dari ${b}. WC saya mampet, air tidak turun. Apakah bisa dibantu?` },
  { id: 'septic-penuh', label: 'Septic tank penuh', hint: 'Lama tidak dikuras', icon: 'tank', message: `Halo, saya dari ${b}. Septic tank di tempat saya sepertinya penuh. Mohon informasi estimasi biaya dan jadwal sedot WC.` },
  { id: 'saluran-macet', label: 'Saluran macet', hint: 'Wastafel & floor drain', icon: 'drain', message: `Halo, saya dari ${b}. Saluran/wastafel di tempat saya macet. Apakah bisa dibantu?` },
  { id: 'bau', label: 'Bau tidak sedap', hint: 'Dari kloset / saluran', icon: 'smell', message: `Halo, saya dari ${b}. Ada bau tidak sedap dari kloset/saluran di tempat saya. Apakah bisa dibantu?` },
];

/**
 * Strip ikon di bawah hero. Dikonfirmasi owner (11 Des 2026): garansi 30 hari, profesional melayani,
 * mengutamakan tanpa bongkar (pekerjaan rapi), bisa dihubungi 24 jam. Syarat garansi rinci belum diterima.
 */
export const perks: { icon: ColorIconName; label: string }[] = [
  { icon: 'shield', label: 'Garansi 30 hari' },
  { icon: 'sparkle', label: 'Utamakan tanpa bongkar' },
  { icon: 'receipt', label: 'Biaya transparan' },
  { icon: 'clock', label: 'Kontak 24 jam' },
  { icon: 'medal', label: 'Profesional melayani' },
  { icon: 'pin', label: 'Area Jabodetabek' },
];

/** Cerita visual 4 langkah. */
export const storySteps: { scene: 1 | 2 | 3 | 4; title: string; caption: string }[] = [
  { scene: 1, title: 'Saluran mampet', caption: 'Air menggenang, tidak turun.' },
  { scene: 2, title: 'Bau tidak sedap', caption: 'Bau naik ke seluruh rumah.' },
  { scene: 3, title: `${b} datang`, caption: 'Dicek & dilancarkan, utamakan tanpa bongkar.' },
  { scene: 4, title: 'Lancar & lega', caption: 'Lancar, rapi, bergaransi 30 hari.' },
];

/** Kartu layanan utama (booking langsung ke jenis layanan form). */
export const mainServiceCards: { id: ServiceId; title: string; line: string; icon: ColorIconName }[] = [
  { id: 'sedot-wc', title: 'Sedot / kuras septic tank', line: 'Septic tank penuh atau lama tidak dikuras.', icon: 'truck' },
  { id: 'wc-mampet', title: 'WC mampet', line: 'Air naik, flush lambat, atau tidak turun.', icon: 'toilet' },
  { id: 'saluran-mampet', title: 'Saluran & wastafel mampet', line: 'Wastafel, got, dan pipa air kotor tersumbat.', icon: 'drain' },
];
export const extraServiceIcons: Record<string, ColorIconName> = {
  'lemak-stp': 'grease',
  'lumpur-proyek': 'mud',
  'perbaikan-septic': 'wrench',
};

/** "Kapan harus panggil?" — edukasi umum, bukan diagnosis. */
export const whenToCall = {
  signs: {
    title: 'Tanda septic tank penuh',
    items: ['Air kloset turun lambat', 'Bau tak sedap di kamar mandi', 'Air naik saat di-flush', 'Genangan di sekitar septic tank'],
  },
  causes: {
    title: 'Penyebab WC & saluran mampet',
    items: ['Tisu, pembalut, atau benda asing', 'Lemak menumpuk di pipa', 'Kemiringan pipa kurang', 'Septic tank jarang dikuras'],
  },
};

/**
 * Aset gambar opsional dari Magnific (ikon 3D & ilustrasi cerita). null → pakai ilustrasi SVG bawaan.
 * Isi path setelah node di Space Magnific di-generate & diunduh ke public/img/v2/.
 */
export const v2Images: { icons: Partial<Record<ColorIconName, string>>; story: Partial<Record<1 | 2 | 3 | 4, string>> } = {
  // Owner (11 Des 2026): ikon layanan/masalah memakai ilustrasi kode (SVG) supaya konsisten.
  // Ikon 3D Magnific (node 10–13) tetap tersimpan di public/img/v2/ bila nanti ingin dipakai lagi.
  icons: {},
  // Ilustrasi cerita dari Space Magnific (node 20–23 v2, model laki-laki). Di-trim & di-pad 4:3 lewat skrip;
  // scene 1: gumpalan & genangan cokelat diubah jadi abu-abu kebiruan lewat skrip (supaya tidak jorok);
  // scene 3: logo merek di gril ditutup. Tulisan brand di tangki ditambahkan sebagai teks SVG (StoryScene).
  story: { 1: '/img/v2/story-1.webp', 2: '/img/v2/story-2.webp', 3: '/img/v2/story-3.webp', 4: '/img/v2/story-4.webp' },
};

/** Catatan review khusus Preview 2 (panel hanya tampil di mode preview). */
export const v2Review: { title: string; detail: string }[] = [
  { title: 'Kontak', detail: 'Satu nomor untuk WhatsApp & telepon: +62 813-2192-575. Alamat Jln. Poris Raya No.27 (arahan owner, 11 Des 2026).' },
  { title: 'Harga', detail: 'Sedot WC rumah tinggal Rp450.000 / mobil (rit) — angka dari referensi yang dikirim owner, mohon dicek. Kartu lain "Tanya harga". Selang standar 20 m.' },
  { title: 'Klaim', detail: 'Garansi 30 hari, profesional melayani, utamakan tanpa bongkar, kontak 24 jam — dikonfirmasi owner (11 Des 2026). Syarat garansi rinci (layanan apa, mulai kapan) belum ada.' },
  { title: 'Layanan tambahan', detail: 'Lemak/STP, lumpur/proyek, perbaikan septic tank dari daftar layanan website existing — deskripsi ditulis ulang.' },
  { title: 'Foto armada', detail: 'Foto asli truk; latar diganti & orang dihapus via edit AI. Plat nomor tidak disensor (arahan owner).' },
  { title: 'Ilustrasi', detail: 'Ilustrasi cerita dari Magnific; ikon layanan memakai ilustrasi kode. Label "Ilustrasi" dihapus atas arahan owner.' },
];
