import type { APIRoute } from 'astro';
import { pages } from '../config/pages.ts';
import { canonicalFor, isPreview } from '../lib/site.ts';

/** Sitemap hanya berisi halaman published & canonical. Kosong di mode preview. */
export const GET: APIRoute = () => {
  const entries = isPreview ? [] : pages.filter((p) => p.inSitemap);
  const body = `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
${entries.map((p) => `  <url><loc>${canonicalFor(p.path)}</loc></url>`).join('\n')}
</urlset>
`;
  return new Response(body, { headers: { 'Content-Type': 'application/xml; charset=utf-8' } });
};
