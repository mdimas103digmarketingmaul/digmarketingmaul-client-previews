/**
 * Event analytics yang aman. Hanya parameter allowlist (tanpa PII, tanpa isi pesan/href WA).
 * Jika GTM tidak terpasang (window.dataLayer tidak ada), fungsi tidak melakukan apa pun.
 */
export type TrackEvent =
  | 'click_whatsapp'
  | 'click_phone'
  | 'booking_prefill'
  | 'booking_start'
  | 'booking_step_complete'
  | 'booking_whatsapp_click';

const ALLOWED_PARAMS = ['cta_location', 'service_id', 'area_slug', 'page_path', 'step_number'] as const;
type Param = (typeof ALLOWED_PARAMS)[number];
export type TrackParams = Partial<Record<Param, string | number | undefined>>;

const SAFE_VALUE = /^[a-z0-9/_\-.]{0,80}$/i;

export function safeParams(params: TrackParams): Record<string, string | number> {
  const out: Record<string, string | number> = {};
  for (const key of ALLOWED_PARAMS) {
    const v = params[key];
    if (typeof v === 'number' && Number.isFinite(v)) out[key] = v;
    else if (typeof v === 'string' && v && SAFE_VALUE.test(v)) out[key] = v;
  }
  return out;
}

export function track(event: TrackEvent, params: TrackParams = {}): void {
  if (typeof window === 'undefined') return;
  const w = window as unknown as { dataLayer?: unknown[] };
  if (!Array.isArray(w.dataLayer)) return; // GTM belum dipasang → no-op
  w.dataLayer.push({ event, ...safeParams({ page_path: location.pathname, ...params }) });
}
