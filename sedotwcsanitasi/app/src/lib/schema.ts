import { business } from '../config/business.ts';
import { verifiedAreas } from '../config/areas.ts';
import { canonicalFor } from './site.ts';

const orgRef = { '@type': 'Organization', '@id': `${business.siteUrl}/#organization`, name: business.brand, url: canonicalFor('/') };

/** Schema Service — areaServed hanya diisi area terverifikasi; tanpa harga/rating/jam yang belum dikonfirmasi. */
export function serviceSchema(opts: { name: string; description: string; path: string; serviceType?: string }) {
  const areas = verifiedAreas();
  return {
    '@context': 'https://schema.org',
    '@type': 'Service',
    name: opts.name,
    serviceType: opts.serviceType ?? opts.name,
    description: opts.description,
    url: canonicalFor(opts.path),
    provider: orgRef,
    ...(areas.length ? { areaServed: areas.map((a) => ({ '@type': 'City', name: a.name })) } : {}),
  };
}
