import { business } from './business.ts';

export interface Faq { q: string; a: string }

export const generalFaq: Faq[] = [
  {
    q: 'Apa beda WC mampet dan septic tank penuh?',
    a: 'WC mampet biasanya terjadi di satu kloset atau pipa dekatnya: air naik atau tidak turun. Septic tank penuh cenderung memengaruhi semua kloset sekaligus, disertai bau atau air meluap dari lubang kontrol. Jika ragu, pilih "Belum tahu" dan ceritakan gejalanya.',
  },
  {
    q: 'Berapa biaya sedot WC atau pelancaran WC mampet?',
    a: 'Biaya dipengaruhi volume dan kondisi septic tank, akses kendaraan, jarak selang, jenis kendala, dan area. Estimasi dikonfirmasi oleh tim melalui WhatsApp sebelum pengerjaan.',
  },
  {
    q: 'Bagaimana cara memesan?',
    a: `Chat langsung lewat WhatsApp, atau isi form booking 3 langkah agar informasi tersusun rapi. Form akan membuka WhatsApp dengan pesan yang sudah terisi, lalu Anda tinggal menekan Kirim.`,
  },
  {
    q: 'Apakah pesanan saya langsung terkonfirmasi setelah mengisi form?',
    a: 'Belum. Form hanya menyiapkan pesan WhatsApp. Pesanan terkonfirmasi setelah tim membalas dan menyepakati estimasi biaya serta jadwal dengan Anda.',
  },
  {
    q: 'Bisakah saya memilih jadwal?',
    a: 'Bisa. Pilih "Secepatnya", "Hari ini", atau tanggal tertentu. Ketersediaan teknisi pada waktu tersebut akan dikonfirmasi oleh tim.',
  },
  {
    q: 'Saya tidak tahu letak atau ukuran septic tank. Bagaimana?',
    a: 'Tidak wajib tahu. Pilih "Belum tahu" pada pertanyaan teknis. Anda juga bisa mengirim foto kondisi lokasi langsung di chat.',
  },
  {
    q: 'Apakah website menyimpan data yang saya isi?',
    a: `Tidak. Form ${business.brand} berjalan di browser Anda dan tidak menyimpan data ke server. Isi form hanya dimasukkan ke pesan WhatsApp yang Anda kirim sendiri.`,
  },
];
