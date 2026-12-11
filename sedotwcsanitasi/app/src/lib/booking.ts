/**
 * Logika Smart Booking Form (tanpa DOM) — dipakai oleh script browser dan unit test.
 * Form hanya menyusun pesan WhatsApp. Tidak ada penyimpanan, server, atau analytics berisi PII.
 */
import { business } from '../config/business.ts';

export interface Option { value: string; label: string }

export const bookingOptions = {
  service: [
    { value: 'sedot-wc', label: 'Sedot WC / Septic Tank' },
    { value: 'wc-mampet', label: 'WC Mampet' },
    { value: 'saluran-mampet', label: 'Saluran Mampet' },
    { value: 'lainnya', label: 'Layanan Lainnya' },
    { value: 'konsultasi', label: 'Belum Tahu / Perlu Konsultasi' },
  ],
  property: [
    { value: 'rumah', label: 'Rumah' },
    { value: 'kos', label: 'Kos / Kontrakan' },
    { value: 'ruko', label: 'Ruko / Tempat Usaha' },
    { value: 'gedung', label: 'Gedung / Kantor' },
    { value: 'lainnya', label: 'Lainnya' },
  ],
  vehicleAccess: [
    { value: 'bisa', label: 'Bisa masuk' },
    { value: 'gang', label: 'Gang sempit' },
    { value: 'belum-tahu', label: 'Belum tahu' },
  ],
  hoseDistance: [
    { value: 'lt10', label: '< 10 m' },
    { value: '10-30', label: '10–30 m' },
    { value: 'gt30', label: '> 30 m' },
    { value: 'belum-tahu', label: 'Belum tahu' },
  ],
  tankAccess: [
    { value: 'mudah', label: 'Mudah diakses' },
    { value: 'tertutup', label: 'Tertutup / perlu pengecekan' },
    { value: 'belum-tahu', label: 'Belum tahu' },
  ],
  timing: [
    { value: 'secepatnya', label: 'Secepatnya' },
    { value: 'hari-ini', label: 'Hari ini' },
    { value: 'terjadwal', label: 'Terjadwal' },
  ],
} satisfies Record<string, Option[]>;

export const complaintChips = ['Air tidak turun', 'Bau tidak sedap', 'Air meluap', 'Lama tidak disedot'];

export const LIMITS = { complaint: 300, location: 80, address: 200, name: 60 } as const;
/** Batas tanggal terjadwal ke depan (hari). */
export const MAX_SCHEDULE_DAYS = 60;

export interface BookingData {
  service: string;
  property: string;
  complaint: string;
  location: string;
  address: string;
  vehicleAccess: string;
  hoseDistance: string;
  tankAccess: string;
  name: string;
  timing: string;
  date: string; // YYYY-MM-DD
}

export const emptyBooking = (): BookingData => ({
  service: '', property: '', complaint: '', location: '', address: '',
  vehicleAccess: '', hoseDistance: '', tankAccess: '', name: '', timing: '', date: '',
});

/** Pertanyaan jarak selang & akses septic tank hanya relevan untuk layanan ini. */
export const SEPTIC_SERVICES = ['sedot-wc', 'konsultasi'];
export const needsSepticQuestions = (service: string): boolean => SEPTIC_SERVICES.includes(service);

export type Errors = Partial<Record<keyof BookingData, string>>;

/** Trim, satukan spasi, buang karakter kontrol & tanda kurung sudut. Newline dipertahankan bila multiline. */
export function cleanText(value: string, max: number, multiline = false): string {
  let v = String(value ?? '')
    // eslint-disable-next-line no-control-regex
    .replace(/[\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F]/g, '')
    .replace(/<\/?[a-z][^>]*>/gi, '') // buang tag HTML utuh
    .replace(/[<>]/g, '');
  v = multiline
    ? v.replace(/\r\n?/g, '\n').split('\n').map((l) => l.replace(/[ \t]+/g, ' ').trim()).join('\n').replace(/\n{3,}/g, '\n\n')
    : v.replace(/\s+/g, ' ');
  return v.trim().slice(0, max);
}

export function sanitizeBooking(input: Partial<BookingData>): BookingData {
  const d = { ...emptyBooking(), ...input };
  const pick = (value: string, opts: Option[]) => (opts.some((o) => o.value === value) ? value : '');
  const out: BookingData = {
    service: pick(d.service, bookingOptions.service),
    property: pick(d.property, bookingOptions.property),
    complaint: cleanText(d.complaint, LIMITS.complaint, true),
    location: cleanText(d.location, LIMITS.location),
    address: cleanText(d.address, LIMITS.address),
    vehicleAccess: pick(d.vehicleAccess, bookingOptions.vehicleAccess),
    hoseDistance: pick(d.hoseDistance, bookingOptions.hoseDistance),
    tankAccess: pick(d.tankAccess, bookingOptions.tankAccess),
    name: cleanText(d.name, LIMITS.name),
    timing: pick(d.timing, bookingOptions.timing),
    date: /^\d{4}-\d{2}-\d{2}$/.test(d.date) ? d.date : '',
  };
  if (!needsSepticQuestions(out.service)) {
    out.hoseDistance = '';
    out.tankAccess = '';
  }
  if (out.timing !== 'terjadwal') out.date = '';
  return out;
}

/** Tanggal hari ini (YYYY-MM-DD) di zona waktu WIB. */
export function todayWIB(now: Date = new Date()): string {
  return new Intl.DateTimeFormat('en-CA', {
    timeZone: 'Asia/Jakarta', year: 'numeric', month: '2-digit', day: '2-digit',
  }).format(now);
}

export function addDays(isoDate: string, days: number): string {
  const [y, m, d] = isoDate.split('-').map(Number);
  const dt = new Date(Date.UTC(y, m - 1, d + days));
  return dt.toISOString().slice(0, 10);
}

/** "2026-12-14" → "Senin, 14 Desember 2026". */
export function formatDateID(isoDate: string): string {
  const [y, m, d] = isoDate.split('-').map(Number);
  const dt = new Date(Date.UTC(y, m - 1, d, 5)); // 12.00 WIB
  return new Intl.DateTimeFormat('id-ID', {
    timeZone: 'Asia/Jakarta', weekday: 'long', day: 'numeric', month: 'long', year: 'numeric',
  }).format(dt);
}

const isRealDate = (iso: string): boolean => {
  if (!/^\d{4}-\d{2}-\d{2}$/.test(iso)) return false;
  const [y, m, d] = iso.split('-').map(Number);
  const dt = new Date(Date.UTC(y, m - 1, d));
  return dt.getUTCFullYear() === y && dt.getUTCMonth() === m - 1 && dt.getUTCDate() === d;
};

/** Teks berisi skema URL selain http(s) (mis. javascript:, data:) ditolak. */
export function hasUnsafeUrl(value: string): boolean {
  return /\b(?:javascript|data|vbscript|file)\s*:/i.test(value);
}

export function validateStep(step: 1 | 2 | 3, raw: Partial<BookingData>, now: Date = new Date()): Errors {
  const d = sanitizeBooking(raw);
  const e: Errors = {};
  if (step === 1) {
    if (!d.service) e.service = 'Pilih jenis layanan yang dibutuhkan.';
    if (!d.property) e.property = 'Pilih jenis properti.';
    if (hasUnsafeUrl(raw.complaint ?? '')) e.complaint = 'Mohon tulis keluhan tanpa tautan.';
  }
  if (step === 2) {
    if (d.location.length < 3) e.location = 'Isi kota atau kecamatan lokasi (minimal 3 huruf).';
    if (hasUnsafeUrl(raw.address ?? '')) e.address = 'Tautan tidak valid. Gunakan link Google Maps (https://…) atau tulis alamat singkat.';
  }
  if (step === 3) {
    if (d.name.length < 2) e.name = 'Isi nama Anda (minimal 2 huruf).';
    if (!d.timing) e.timing = 'Pilih waktu yang diinginkan.';
    if (d.timing === 'terjadwal') {
      const today = todayWIB(now);
      const raw_date = raw.date ?? '';
      if (!raw_date) e.date = 'Pilih tanggal yang diinginkan.';
      else if (!isRealDate(raw_date)) e.date = 'Format tanggal tidak valid.';
      else if (raw_date < today) e.date = 'Tanggal tidak boleh di masa lalu.';
      else if (raw_date > addDays(today, MAX_SCHEDULE_DAYS)) e.date = `Pilih tanggal dalam ${MAX_SCHEDULE_DAYS} hari ke depan.`;
    }
  }
  return e;
}

export const validateAll = (raw: Partial<BookingData>, now?: Date): Errors => ({
  ...validateStep(1, raw, now), ...validateStep(2, raw, now), ...validateStep(3, raw, now),
});

export const labelOf = (opts: Option[], value: string): string => opts.find((o) => o.value === value)?.label ?? '';

export function timingLabel(d: BookingData): string {
  if (d.timing === 'terjadwal' && d.date) return `Terjadwal, ${formatDateID(d.date)}`;
  return labelOf(bookingOptions.timing, d.timing);
}

/** Baris ringkasan (label, nilai) — field kosong/tidak relevan tidak dimasukkan. */
export function summaryRows(raw: Partial<BookingData>): { key: keyof BookingData; label: string; value: string; step: 1 | 2 | 3 }[] {
  const d = sanitizeBooking(raw);
  const o = bookingOptions;
  const rows: { key: keyof BookingData; label: string; value: string; step: 1 | 2 | 3 }[] = [
    { key: 'name', label: 'Nama', value: d.name, step: 3 },
    { key: 'service', label: 'Layanan', value: labelOf(o.service, d.service), step: 1 },
    { key: 'property', label: 'Jenis properti', value: labelOf(o.property, d.property), step: 1 },
    { key: 'location', label: 'Kota / kecamatan', value: d.location, step: 2 },
    { key: 'address', label: 'Alamat / Maps', value: d.address, step: 2 },
    { key: 'vehicleAccess', label: 'Akses kendaraan', value: labelOf(o.vehicleAccess, d.vehicleAccess), step: 2 },
    { key: 'hoseDistance', label: 'Jarak parkir ke septic tank', value: labelOf(o.hoseDistance, d.hoseDistance), step: 2 },
    { key: 'tankAccess', label: 'Akses septic tank', value: labelOf(o.tankAccess, d.tankAccess), step: 2 },
    { key: 'timing', label: 'Waktu yang diinginkan', value: timingLabel(d), step: 3 },
    { key: 'complaint', label: 'Keluhan', value: d.complaint, step: 1 },
  ];
  return rows.filter((r) => r.value);
}

export function buildBookingMessage(raw: Partial<BookingData>, brand: string = business.brand): string {
  const rows = summaryRows(raw);
  const lines = rows.map((r) => {
    // Keluhan multiline: indentasi baris lanjutan agar tetap terbaca di chat.
    const value = r.value.replace(/\n/g, '\n  ');
    return `${r.label}: ${value}`;
  });
  return [
    `Halo ${brand}, saya ingin memesan / konsultasi layanan.`,
    '',
    ...lines,
    '',
    `Sumber: ${brand}`,
    'Mohon informasi estimasi biaya dan ketersediaan teknisi. Terima kasih.',
  ].join('\n');
}
