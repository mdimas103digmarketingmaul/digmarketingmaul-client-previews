/**
 * Production blockers yang ditampilkan pada panel "Catatan review" (HANYA mode preview).
 * Sinkron dengan PROJECT-NOTES.md.
 */
export const reviewBlockers: { title: string; detail: string }[] = [
  { title: 'Harga belum disetujui', detail: 'Tidak ada angka harga yang ditampilkan. Isi pricing.ts setelah tarif, satuan & syarat disetujui.' },
  { title: 'Area layanan', detail: 'Owner: cukup level Jabodetabek, cakupan per kecamatan tidak diperlukan.' },
  { title: 'Jam layanan & legalitas', detail: 'Kontak 24 jam & garansi 30 hari dikonfirmasi owner (11 Des 2026); syarat garansi rinci belum ada. Tidak ada klaim izin atau badan usaha sampai terverifikasi. Alamat Jln. Poris Raya diberikan owner (11 Des 2026).' },
  { title: 'Foto & testimoni asli', detail: 'Belum ada aset. Ilustrasi digunakan sebagai visual, bukan dokumentasi. Bagian testimoni disembunyikan.' },
  { title: 'Logo final & media sosial', detail: 'Wordmark sementara. Link Instagram/TikTok disembunyikan sampai akun aktif.' },
  { title: 'GTM / GA4 / GSC', detail: 'ID belum ada. Script tracking tidak dimuat selama PUBLIC_GTM_ID kosong.' },
];
