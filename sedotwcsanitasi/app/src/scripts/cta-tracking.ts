import { track } from '../lib/analytics.ts';

/** Delegasi klik CTA WhatsApp biasa & telepon. Booking CTA punya event sendiri (tidak double count). */
document.addEventListener('click', (e) => {
  const el = (e.target as HTMLElement | null)?.closest<HTMLElement>('[data-wa-cta], [data-tel-cta]');
  if (!el) return;
  const d = el.dataset;
  if (el.hasAttribute('data-wa-cta')) {
    track('click_whatsapp', { cta_location: d.ctaLocation, service_id: d.serviceId, area_slug: d.areaSlug });
  } else {
    track('click_phone', { cta_location: d.ctaLocation });
  }
});
