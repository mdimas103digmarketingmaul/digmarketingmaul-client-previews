import { business } from '../config/business.ts';

/** Mode preview: noindex, robots Disallow, tanda review tampil. */
export const isPreview: boolean = import.meta.env.PUBLIC_PREVIEW === 'true';
export const gtmId: string = (import.meta.env.PUBLIC_GTM_ID ?? '').trim();

const base = import.meta.env.BASE_URL.replace(/\/$/, '');

/** Link internal: menambahkan base path (preview sub-folder) & trailing slash. */
export function url(path: string): string {
  if (/^(https?:|mailto:|tel:|#)/.test(path)) return path;
  const [p, rest = ''] = path.split(/(?=[?#])/);
  const withSlash = p.endsWith('/') ? p : `${p}/`;
  return `${base}${withSlash}${rest}`;
}

export const asset = (path: string): string => `${base}/${path.replace(/^\//, '')}`;

/** Canonical selalu absolut ke domain production (tanpa base path preview). */
export const canonicalFor = (path: string): string => new URL(path, business.siteUrl).href;

/** Origin host preview (mis. https://preview.digmarketingmaul.com). Hanya diisi saat build preview. */
const previewOrigin = (import.meta.env.PUBLIC_PREVIEW_ORIGIN ?? '').trim().replace(/\/$/, '');

/**
 * URL absolut tempat halaman benar-benar dilayani: host preview bila build preview, selain itu domain production.
 * Dipakai untuk og:url / og:image supaya preview link (WhatsApp, dll.) bisa memuat gambar.
 */
export const servedUrl = (path: string, kind: 'page' | 'asset' = 'page'): string =>
  isPreview && previewOrigin ? new URL(kind === 'page' ? url(path) : asset(path), previewOrigin).href : canonicalFor(path);
