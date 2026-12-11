/**
 * Smart Booking Form — client-side saja.
 * - Data hanya ada di DOM selama sesi halaman (tidak ke localStorage/URL/analytics).
 * - Pesan dibangun dari input → wa.me link; WhatsApp dibuka HANYA oleh klik user.
 */
import {
  bookingOptions, buildBookingMessage, emptyBooking, needsSepticQuestions, sanitizeBooking,
  summaryRows, todayWIB, addDays, validateStep, MAX_SCHEDULE_DAYS, LIMITS,
  type BookingData, type Errors,
} from '../lib/booking.ts';
import { buildWhatsAppUrl } from '../lib/whatsapp.ts';
import { getArea } from '../config/areas.ts';
import { problems } from '../config/problems.ts';
import { extraServices } from '../config/services.ts';
import { track } from '../lib/analytics.ts';

type Step = 1 | 2 | 3;
const form = document.querySelector<HTMLFormElement>('[data-booking]');

if (form) {
  form.hidden = false;
  const $ = <T extends Element = HTMLElement>(sel: string) => form.querySelector<T>(sel);
  const $$ = <T extends Element = HTMLElement>(sel: string) => Array.from(form.querySelectorAll<T>(sel));

  const stepEls = $$<HTMLElement>('[data-step]');
  const indicators = $$<HTMLElement>('[data-step-indicator]');
  const backBtn = $<HTMLButtonElement>('[data-back]')!;
  const nextBtn = $<HTMLButtonElement>('[data-next]')!;
  const nextLabel = $<HTMLElement>('[data-next-label]')!;
  const navEl = $<HTMLElement>('[data-nav]')!;
  const doneEl = $<HTMLElement>('[data-done]')!;
  const stepStatus = $<HTMLElement>('[data-step-status]')!;
  const septicEl = $<HTMLElement>('[data-septic]')!;
  const dateWrap = $<HTMLElement>('[data-date-wrap]')!;
  const dateInput = $<HTMLInputElement>('#bk-date')!;
  const complaint = $<HTMLTextAreaElement>('#bk-complaint')!;
  const counter = $<HTMLElement>('[data-count-for="complaint"]')!;
  const summaryEl = $<HTMLElement>('[data-summary]')!;
  const previewEl = $<HTMLElement>('[data-preview]')!;
  // Preview pesan live di luar form (opsional, mis. panel chat di Preview 2). Hanya DOM, tidak disimpan.
  const livePreview = document.querySelector<HTMLElement>('[data-live-preview]');
  const renderLive = () => { if (livePreview) livePreview.textContent = buildBookingMessage(sanitizeBooking(read())); };

  let step: Step = 1;
  let started = false;
  let areaSlug: string | undefined;
  let lastMessage = '';

  // ---------- data ----------
  const read = (): BookingData => {
    const fd = new FormData(form);
    const d = emptyBooking();
    (Object.keys(d) as (keyof BookingData)[]).forEach((k) => { d[k] = String(fd.get(k) ?? ''); });
    return d;
  };

  const setRadio = (name: string, value: string) => {
    const el = form.querySelector<HTMLInputElement>(`input[name="${name}"][value="${CSS.escape(value)}"]`);
    if (el) el.checked = true;
  };

  // ---------- prefill (hanya ID allowlist dari link internal) ----------
  const params = new URLSearchParams(location.search);
  const svc = params.get('layanan') ?? '';
  if (bookingOptions.service.some((o) => o.value === svc)) setRadio('service', svc);
  const area = getArea(params.get('area') ?? '');
  if (area) {
    areaSlug = area.slug;
    $<HTMLInputElement>('#bk-location')!.value = area.name;
  }
  const problem = problems.find((p) => p.id === params.get('masalah'));
  if (problem?.complaint) complaint.value = problem.complaint;
  // Hapus query dari address bar agar tidak terbawa saat dibagikan (tetap tanpa data user).
  if (location.search) history.replaceState(null, '', location.pathname);

  // ---------- errors ----------
  const showErrors = (errors: Errors, scope: Step | 'all') => {
    const keys = scope === 'all' ? null : fieldsOfStep(scope);
    $$<HTMLElement>('[data-error-for]').forEach((el) => {
      const key = el.dataset.errorFor as keyof BookingData;
      if (keys && !keys.includes(key)) return;
      const msg = errors[key];
      el.hidden = !msg;
      el.textContent = msg ?? '';
      const field = form.querySelector<HTMLElement>(`[data-field="${key}"]`);
      field?.classList.toggle('has-error', Boolean(msg));
      field?.querySelectorAll('input, textarea').forEach((i) => {
        if (msg) i.setAttribute('aria-invalid', 'true'); else i.removeAttribute('aria-invalid');
      });
    });
  };

  const fieldsOfStep = (s: Step): (keyof BookingData)[] =>
    s === 1 ? ['service', 'property', 'complaint'] : s === 2 ? ['location', 'address'] : ['name', 'timing', 'date'];

  const focusFirstError = (errors: Errors) => {
    const first = (Object.keys(errors) as (keyof BookingData)[])[0];
    if (!first) return;
    const field = form.querySelector<HTMLElement>(`[data-field="${first}"]`);
    const input = field?.querySelector<HTMLInputElement>('input:checked, input, textarea');
    input?.focus();
    field?.scrollIntoView({ block: 'center', behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
  };

  // ---------- conditional UI ----------
  const syncConditional = () => {
    const d = read();
    septicEl.hidden = !needsSepticQuestions(d.service);
    dateWrap.hidden = d.timing !== 'terjadwal';
    dateInput.required = d.timing === 'terjadwal';
    const len = complaint.value.length;
    counter.textContent = `${len}/${LIMITS.complaint}`;
  };

  const today = todayWIB();
  dateInput.min = today;
  dateInput.max = addDays(today, MAX_SCHEDULE_DAYS);

  // ---------- summary ----------
  const renderSummary = () => {
    const d = sanitizeBooking(read());
    summaryEl.replaceChildren();
    for (const row of summaryRows(d)) {
      const wrap = document.createElement('div');
      const dt = document.createElement('dt');
      dt.textContent = row.label;
      const dd = document.createElement('dd');
      const val = document.createElement('span');
      val.textContent = row.value; // textContent → aman dari HTML injection; URL tidak dijadikan link aktif
      const edit = document.createElement('button');
      edit.type = 'button';
      edit.className = 'bk-edit';
      edit.textContent = 'Ubah';
      edit.setAttribute('aria-label', `Ubah ${row.label.toLowerCase()}`);
      edit.addEventListener('click', () => goTo(row.step, row.key));
      dd.append(val, edit);
      wrap.append(dt, dd);
      summaryEl.append(wrap);
    }
    lastMessage = buildBookingMessage(d);
    previewEl.textContent = lastMessage;
  };

  // ---------- navigation ----------
  const goTo = (s: Step, focusKey?: keyof BookingData, initial = false) => {
    step = s;
    doneEl.hidden = true;
    navEl.hidden = false;
    stepEls.forEach((el) => { el.hidden = Number(el.dataset.step) !== s; });
    indicators.forEach((li) => {
      const n = Number(li.dataset.stepIndicator);
      li.classList.toggle('is-done', n < s);
      li.classList.toggle('is-active', n === s);
      if (n === s) li.setAttribute('aria-current', 'step'); else li.removeAttribute('aria-current');
    });
    backBtn.hidden = s === 1;
    nextLabel.textContent = s === 3 ? 'Lanjutkan ke WhatsApp' : 'Lanjut';
    nextBtn.classList.toggle('bk-next--wa', s === 3);
    stepStatus.textContent = `Langkah ${s} dari 3`;
    if (s === 3) renderSummary();
    syncConditional();
    if (initial) return;
    form.scrollIntoView({ block: 'start', behavior: 'auto' });
    if (focusKey) {
      form.querySelector<HTMLElement>(`[data-field="${focusKey}"] input:checked, [data-field="${focusKey}"] input, [data-field="${focusKey}"] textarea`)?.focus();
    } else {
      form.querySelector<HTMLElement>(`#bk-h${s}`)?.focus({ preventScroll: true });
    }
  };

  const openWhatsApp = () => {
    const d = sanitizeBooking(read());
    const message = buildBookingMessage(d);
    const url = buildWhatsAppUrl(message);
    track('booking_whatsapp_click', { service_id: d.service, area_slug: areaSlug });
    // Dipanggil langsung di handler klik user → tidak diblokir popup blocker.
    const win = window.open(url, '_blank');
    if (win) win.opener = null; else location.href = url;
    // Tampilkan instruksi (bukan status "booking berhasil").
    $<HTMLAnchorElement>('[data-done-link]')!.href = url;
    $<HTMLElement>('[data-done-message]')!.textContent = message;
    lastMessage = message;
    stepEls.forEach((el) => { el.hidden = true; });
    navEl.hidden = true;
    doneEl.hidden = false;
    indicators.forEach((li) => { li.classList.add('is-done'); li.classList.remove('is-active'); });
    $<HTMLElement>('#bk-done-h')?.focus();
  };

  form.addEventListener('submit', (e) => {
    e.preventDefault();
    const data = read();
    const errors = validateStep(step, data);
    showErrors(errors, step);
    if (Object.keys(errors).length) { focusFirstError(errors); return; }
    const service = sanitizeBooking(data).service;
    track('booking_step_complete', { step_number: step, service_id: service });
    if (step < 3) goTo((step + 1) as Step);
    else {
      // Validasi ulang semua langkah (mis. setelah edit) sebelum membuka WhatsApp.
      for (const s of [1, 2] as Step[]) {
        const errs = validateStep(s, data);
        if (Object.keys(errs).length) { goTo(s); showErrors(errs, s); focusFirstError(errs); return; }
      }
      openWhatsApp();
    }
  });

  backBtn.addEventListener('click', () => { if (step > 1) goTo((step - 1) as Step); });
  $('[data-edit-again]')?.addEventListener('click', () => goTo(3));

  // ---------- live updates ----------
  const onChange = (e: Event) => {
    if (!started) {
      started = true;
      track('booking_start', { service_id: sanitizeBooking(read()).service });
    }
    const target = e.target as HTMLInputElement;
    const key = target.name as keyof BookingData;
    syncConditional();
    // Hilangkan pesan error field ini begitu valid.
    const field = form.querySelector<HTMLElement>(`[data-field="${key}"]`);
    if (field?.classList.contains('has-error')) {
      const errs = validateStep(step, read());
      if (!errs[key]) showErrors({ ...errs, [key]: undefined }, step);
    }
    if (step === 3) renderSummary();
    renderLive();
  };
  form.addEventListener('input', onChange);
  form.addEventListener('change', onChange);

  // Isi cepat keluhan
  $$<HTMLButtonElement>('[data-chip]').forEach((btn) => {
    btn.addEventListener('click', () => {
      const chip = btn.dataset.chip ?? '';
      const cur = complaint.value.trim();
      if (cur.toLowerCase().includes(chip.toLowerCase())) return;
      complaint.value = (cur ? `${cur.replace(/[.,]$/, '')}, ${chip.toLowerCase()}` : chip).slice(0, LIMITS.complaint);
      complaint.dispatchEvent(new Event('input', { bubbles: true }));
    });
  });

  // Salin pesan (fallback bila WhatsApp tidak terbuka)
  $('[data-copy-message]')?.addEventListener('click', async (e) => {
    const btn = e.currentTarget as HTMLButtonElement;
    const label = btn.querySelector('span')!;
    const status = $<HTMLElement>('[data-copy-status]')!;
    try {
      await navigator.clipboard.writeText(lastMessage);
      label.textContent = 'Pesan disalin';
      status.textContent = 'Pesan disalin ke clipboard.';
    } catch {
      // Clipboard API tidak tersedia → pilih teks agar bisa disalin manual.
      const pre = $<HTMLElement>('[data-done-message]')!;
      const range = document.createRange();
      range.selectNodeContents(pre);
      const sel = getSelection();
      sel?.removeAllRanges();
      sel?.addRange(range);
      label.textContent = 'Teks dipilih, salin manual';
      status.textContent = 'Teks pesan sudah dipilih. Gunakan menu salin perangkat Anda.';
    }
    setTimeout(() => { label.textContent = 'Salin pesan'; }, 2500);
  });

  // Prefill dari tombol di halaman yang sama (one-page): [data-book-service], [data-book-problem], [data-book-area], [data-book-extra].
  // Hanya nilai allowlist yang dipakai; tidak ada data user yang ditulis ke URL.
  document.addEventListener('click', (e) => {
    const trigger = (e.target as Element).closest<HTMLElement>('[data-book-service], [data-book-problem], [data-book-area], [data-book-extra]');
    if (!trigger || form.contains(trigger)) return;
    e.preventDefault();
    const { bookProblem = '', bookArea = '', bookExtra = '' } = trigger.dataset;
    const extra = extraServices.find((x) => x.id === bookExtra);
    const bookService = extra ? 'lainnya' : (trigger.dataset.bookService ?? '');
    if (extra) complaint.value = extra.complaint;
    if (bookingOptions.service.some((o) => o.value === bookService)) setRadio('service', bookService);
    const pr = problems.find((p) => p.id === bookProblem);
    if (pr?.complaint) complaint.value = pr.complaint;
    const ar = getArea(bookArea);
    if (ar) { areaSlug = ar.slug; $<HTMLInputElement>('#bk-location')!.value = ar.name; }
    renderLive();
    track('booking_prefill', { service_id: bookingOptions.service.some((o) => o.value === bookService) ? bookService : undefined, cta_location: trigger.dataset.ctaLocation });
    goTo(1);
  });

  goTo(1, undefined, true);
  renderLive();
}
