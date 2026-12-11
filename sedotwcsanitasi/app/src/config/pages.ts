/**
 * Registry halaman untuk sitemap & navigasi.
 * `inSitemap: false` → halaman tetap bisa diakses tetapi tidak didaftarkan ke sitemap.
 * Halaman tahap lanjut (dokumentasi, blog, komersial, area lain) belum dibuat — lihat PROJECT-NOTES.md.
 */
import { services, servicePath } from './services.ts';
import { areas, areaPath } from './areas.ts';

export interface PageEntry { path: string; title: string; inSitemap: boolean }

export const pages: PageEntry[] = [
  { path: '/', title: 'Beranda', inSitemap: true },
  { path: '/layanan/', title: 'Layanan', inSitemap: true },
  ...services.map((s) => ({ path: servicePath(s.id), title: s.name, inSitemap: true })),
  { path: '/area-layanan/', title: 'Area Layanan', inSitemap: true },
  ...areas.filter((a) => a.hasPage).map((a) => ({ path: areaPath(a.slug), title: `Sedot WC ${a.name}`, inSitemap: true })),
  { path: '/harga/', title: 'Harga', inSitemap: true },
  { path: '/booking/', title: 'Booking', inSitemap: true },
  { path: '/tentang-kami/', title: 'Tentang Kami', inSitemap: true },
  { path: '/kontak/', title: 'Kontak', inSitemap: true },
  { path: '/kebijakan-privasi/', title: 'Kebijakan Privasi', inSitemap: true },
  // Opsi desain one-page (Preview 2). Selalu noindex sampai dipilih menjadi beranda.
  { path: '/v2/', title: 'Preview 2 — one-page', inSitemap: false },
];

export const mainNav = [
  { path: '/layanan/', label: 'Layanan' },
  { path: '/area-layanan/', label: 'Area Layanan' },
  { path: '/harga/', label: 'Harga' },
  { path: '/tentang-kami/', label: 'Tentang Kami' },
];
