import { business } from './business.ts';

export type ServiceId = 'sedot-wc' | 'wc-mampet' | 'saluran-mampet';
export type IconName =
  | 'tank' | 'toilet' | 'drain' | 'pipe' | 'grease' | 'wrench' | 'question';

export interface ServiceFaq { q: string; a: string }

export interface Service {
  id: ServiceId;
  /** Nama layanan untuk card, form, dan schema. */
  name: string;
  shortName: string;
  icon: IconName;
  /** Kalimat pendek untuk card. */
  summary: string;
  seo: { title: string; description: string };
  h1: string;
  lead: string;
  /** Tanda-tanda yang biasa dialami pelanggan (edukasi umum, bukan diagnosis). */
  signs: string[];
  /** Hal yang membantu tim saat konsultasi. */
  prepare: string[];
  /** Catatan pembeda/edukasi. */
  note: { title: string; body: string };
  faq: ServiceFaq[];
  whatsappMessage: string;
  /** Item yang wajib dicek client sebelum production (tampil hanya di mode preview). */
  reviewNotes: string[];
}

const b = business.brand;

export const services: Service[] = [
  {
    id: 'sedot-wc',
    name: 'Sedot WC & Septic Tank',
    shortName: 'Sedot WC',
    icon: 'tank',
    summary: 'Pengurasan septic tank yang penuh atau sudah lama tidak dikuras, untuk rumah, kos, hingga tempat usaha.',
    seo: {
      title: 'Jasa Sedot WC & Sedot Septic Tank',
      description:
        'Jasa sedot WC dan pengurasan septic tank. Konsultasikan kondisi septic tank, akses lokasi, dan jadwal melalui WhatsApp sebelum pengerjaan.',
    },
    h1: 'Jasa Sedot WC & Pengurasan Septic Tank',
    lead:
      'Septic tank yang penuh bisa membuat WC lambat turun, berbau, hingga meluap. Ceritakan kondisinya, tim kami bantu cek kebutuhan pengurasan, estimasi biaya, dan jadwal.',
    signs: [
      'Air di semua kloset turun lebih lambat dari biasanya',
      'Muncul bau tidak sedap di sekitar kamar mandi atau tutup septic tank',
      'Air atau kotoran naik dari lubang kontrol maupun floor drain',
      'Septic tank sudah lama tidak dikuras atau Anda tidak ingat kapan terakhir dikuras',
    ],
    prepare: [
      'Perkiraan letak tutup septic tank (jika tahu)',
      'Akses kendaraan ke lokasi: jalan lebar, gang sempit, atau belum tahu',
      'Perkiraan jarak dari tempat parkir kendaraan ke titik septic tank',
      'Foto kondisi lokasi, bisa dikirim langsung lewat chat',
    ],
    note: {
      title: 'Jarak dan akses ikut memengaruhi pengerjaan',
      body:
        'Pengurasan dilakukan dengan selang dari kendaraan ke titik septic tank. Karena itu, akses jalan dan jarak parkir membantu tim menyiapkan peralatan dan memberi estimasi yang lebih tepat. Tidak tahu detailnya? Tidak masalah, cukup pilih "Belum tahu".',
    },
    faq: [
      {
        q: 'Seberapa sering septic tank perlu dikuras?',
        a: 'Tergantung ukuran septic tank, jumlah penghuni, dan pola pemakaian. Jika muncul tanda-tanda seperti WC lambat turun di semua kloset atau bau menyengat, sebaiknya konsultasikan kondisinya.',
      },
      {
        q: 'Saya tidak tahu letak tutup septic tank. Apakah tetap bisa dibantu?',
        a: 'Bisa dikonsultasikan. Pilih "Belum tahu" di form atau ceritakan lewat chat. Tim akan menanyakan detail yang diperlukan sebelum jadwal dikonfirmasi.',
      },
    ],
    whatsappMessage: `Halo, saya dari ${b}. Saya membutuhkan layanan sedot WC / pengurasan septic tank. Mohon informasi estimasi biaya dan jadwal.`,
    reviewNotes: [
      'Konfirmasi jenis kendaraan/armada dan batas panjang selang (website lama menyebut 30 m untuk promo).',
      'Konfirmasi lokasi pembuangan limbah yang sah dan izin terkait sebelum mencantumkan klaim apa pun.',
    ],
  },
  {
    id: 'wc-mampet',
    name: 'WC Mampet',
    shortName: 'WC Mampet',
    icon: 'toilet',
    summary: 'Pelancaran kloset yang tersumbat, air naik saat di-flush, atau air yang tidak mau turun.',
    seo: {
      title: 'Jasa WC Mampet: Pelancaran WC Tersumbat',
      description:
        'WC mampet, air naik saat di-flush, atau tidak mau turun? Konsultasikan kendalanya melalui WhatsApp dan dapatkan estimasi biaya serta jadwal pengecekan.',
    },
    h1: 'Jasa Pelancaran WC Mampet',
    lead:
      'WC yang tersumbat bisa disebabkan benda asing, endapan, atau masalah pada saluran pembuangan. Ceritakan gejalanya agar tim dapat membantu menentukan penanganan yang sesuai.',
    signs: [
      'Air naik ke permukaan kloset saat di-flush',
      'Air turun sangat lambat atau tidak turun sama sekali',
      'Terdengar bunyi gemericik/berdeguk dari kloset atau floor drain',
      'Hanya satu kloset yang bermasalah, sementara kloset lain normal',
    ],
    prepare: [
      'Kloset mana yang bermasalah dan sejak kapan',
      'Apakah ada benda yang mungkin masuk (tisu basah, pembalut, mainan)',
      'Apakah kloset lain di rumah juga lambat turun',
      'Foto/video singkat kondisi kloset saat di-flush',
    ],
    note: {
      title: 'WC mampet belum tentu septic tank penuh',
      body:
        'Jika hanya satu kloset yang bermasalah, sumbatan sering berada di kloset atau pipa dekat kloset. Jika semua kloset lambat turun, bisa jadi masalah ada di saluran utama atau septic tank. Ceritakan gejalanya, tim akan membantu memastikan layanan yang tepat.',
    },
    faq: [
      {
        q: 'Apakah boleh mencoba cairan pembersih sendiri dulu?',
        a: 'Hindari mencampur bahan kimia yang berbeda dan berhenti jika air terus naik. Jika ragu, konsultasikan kondisinya terlebih dahulu.',
      },
      {
        q: 'Bagaimana jika ternyata masalahnya di septic tank?',
        a: 'Tim akan menjelaskan temuan dan opsi penanganan. Pekerjaan tambahan dikonfirmasi lebih dulu dengan Anda sebelum dikerjakan.',
      },
    ],
    whatsappMessage: `Halo, saya dari ${b}. WC saya mampet. Apakah bisa dibantu?`,
    reviewNotes: ['Konfirmasi metode/alat pelancaran yang digunakan sebelum dicantumkan di halaman.'],
  },
  {
    id: 'saluran-mampet',
    name: 'Saluran Mampet',
    shortName: 'Saluran Mampet',
    icon: 'drain',
    summary: 'Pembersihan saluran, pipa, wastafel, dan floor drain yang tersumbat atau mengalir lambat.',
    seo: {
      title: 'Jasa Saluran Mampet: Wastafel, Pipa & Floor Drain',
      description:
        'Saluran wastafel, floor drain, atau pipa dapur tersumbat? Konsultasikan kondisinya melalui WhatsApp untuk estimasi biaya dan jadwal pengecekan.',
    },
    h1: 'Jasa Saluran, Pipa & Wastafel Mampet',
    lead:
      'Saluran dapur, wastafel, dan floor drain bisa tersumbat oleh lemak, sisa makanan, rambut, atau endapan. Ceritakan titik yang bermasalah agar tim dapat membantu penanganannya.',
    signs: [
      'Air di wastafel atau bak cuci piring menggenang lama',
      'Floor drain kamar mandi mengalir lambat atau berbalik naik',
      'Muncul bau dari lubang saluran',
      'Genangan di saluran luar rumah atau bak kontrol',
    ],
    prepare: [
      'Titik mana yang tersumbat: wastafel, dapur, floor drain, atau saluran luar',
      'Sudah berapa lama alirannya terganggu',
      'Apakah ada lebih dari satu titik yang bermasalah',
      'Foto kondisi saluran atau genangan',
    ],
    note: {
      title: 'Saluran dapur dan kamar mandi berbeda penyebabnya',
      body:
        'Saluran dapur umumnya tersumbat lemak dan sisa makanan, sedangkan floor drain kamar mandi sering tersumbat rambut dan sabun. Informasi titik sumbatan membantu tim menyiapkan penanganan yang sesuai.',
    },
    faq: [
      {
        q: 'Apakah tempat usaha seperti warung atau restoran bisa dibantu?',
        a: 'Silakan konsultasikan jenis tempat usaha dan kendalanya. Kebutuhan seperti grease trap untuk usaha kuliner akan dikonfirmasi ketersediaannya oleh tim.',
      },
    ],
    whatsappMessage: `Halo, saya dari ${b}. Saluran/pipa di tempat saya mampet. Apakah bisa dibantu? Mohon info estimasi biaya dan jadwal.`,
    reviewNotes: ['Konfirmasi cakupan pekerjaan saluran (wastafel, floor drain, saluran luar, pipa dalam dinding?).'],
  },
];

/** Layanan dari referensi website lama yang BELUM divalidasi. Hanya tampil di mode preview. */
export const pendingServices: { name: string; icon: IconName; note: string }[] = [
  { name: 'Perbaikan / pembuatan septic tank', icon: 'wrench', note: 'Ada di website lama, perlu validasi kapasitas & scope.' },
  { name: 'Grease trap & STP (komersial)', icon: 'grease', note: 'Halaman /layanan/komersial/ dibuat setelah validasi layanan & izin.' },
  { name: 'Lumpur / proyek', icon: 'pipe', note: 'Perlu konfirmasi apakah dilayani di brand baru.' },
];

/**
 * Layanan tambahan (daftar layanan bisnis yang dikonfirmasi owner dari website existing, 11 Des 2026).
 * Deskripsi ditulis ulang, bukan disalin. Belum punya halaman sendiri; booking memakai jenis "lainnya".
 */
export interface ExtraService { id: string; name: string; summary: string; complaint: string; whatsappMessage: string }
export const extraServices: ExtraService[] = [
  {
    id: 'lemak-stp',
    name: 'Sedot Lemak & Limbah STP',
    summary: 'Grease trap dan limbah STP untuk restoran, usaha, dan industri.',
    complaint: 'Butuh sedot lemak / limbah STP.',
    whatsappMessage: `Halo, saya dari ${b}. Saya ingin menanyakan layanan sedot lemak / limbah STP. Mohon informasinya.`,
  },
  {
    id: 'lumpur-proyek',
    name: 'Sedot Lumpur / Proyek',
    summary: 'Lumpur dan limbah di drainase, saluran, atau lokasi proyek.',
    complaint: 'Butuh sedot lumpur / limbah proyek.',
    whatsappMessage: `Halo, saya dari ${b}. Saya ingin menanyakan layanan sedot lumpur / proyek. Mohon informasinya.`,
  },
  {
    id: 'perbaikan-septic',
    name: 'Perbaikan Septic Tank',
    summary: 'Septic tank retak, bocor, atau cepat penuh diperbaiki.',
    complaint: 'Septic tank perlu diperbaiki (retak / bocor / cepat penuh).',
    whatsappMessage: `Halo, saya dari ${b}. Saya ingin konsultasi perbaikan septic tank. Mohon informasinya.`,
  },
];

export const getService = (id: string): Service | undefined => services.find((s) => s.id === id);
export const servicePath = (id: ServiceId): string => `/layanan/${id}/`;
