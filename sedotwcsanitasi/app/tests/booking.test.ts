import { test } from 'node:test';
import assert from 'node:assert/strict';
import {
  buildBookingMessage, validateStep, validateAll, sanitizeBooking, todayWIB, formatDateID, addDays, summaryRows,
  type BookingData,
} from '../src/lib/booking.ts';
import { safeParams } from '../src/lib/analytics.ts';

// 11 Des 2026 18:00 UTC = 12 Des 2026 01:00 WIB
const NOW = new Date('2026-12-11T18:00:00Z');

const full: Partial<BookingData> = {
  service: 'sedot-wc', property: 'rumah', complaint: 'Air tidak turun, bau tidak sedap',
  location: 'Jatiasih, Bekasi', address: 'https://maps.app.goo.gl/abc123',
  vehicleAccess: 'gang', hoseDistance: '10-30', tankAccess: 'belum-tahu',
  name: '  Budi   Santoso ', timing: 'terjadwal', date: '2026-12-14',
};

test('todayWIB memakai zona Asia/Jakarta', () => {
  assert.equal(todayWIB(NOW), '2026-12-12');
  assert.equal(addDays('2026-12-30', 5), '2027-01-04');
});

test('format tanggal Indonesia', () => {
  assert.equal(formatDateID('2026-12-14'), 'Senin, 14 Desember 2026');
});

test('field wajib per langkah', () => {
  assert.deepEqual(Object.keys(validateStep(1, {}, NOW)).sort(), ['property', 'service']);
  assert.deepEqual(Object.keys(validateStep(2, {}, NOW)), ['location']);
  assert.deepEqual(Object.keys(validateStep(3, {}, NOW)).sort(), ['name', 'timing']);
  assert.deepEqual(validateAll(full, NOW), {});
});

test('tanggal: wajib bila terjadwal, tidak boleh lampau (WIB), batas 60 hari, harus valid', () => {
  const base = { ...full };
  assert.ok(validateStep(3, { ...base, date: '' }, NOW).date);
  assert.ok(validateStep(3, { ...base, date: '2026-12-11' }, NOW).date, 'kemarin menurut WIB ditolak');
  assert.equal(validateStep(3, { ...base, date: '2026-12-12' }, NOW).date, undefined, 'hari ini WIB diterima');
  assert.ok(validateStep(3, { ...base, date: '2027-03-01' }, NOW).date, '> 60 hari ditolak');
  assert.ok(validateStep(3, { ...base, date: '2026-02-30' }, NOW).date, 'tanggal tidak nyata ditolak');
  assert.equal(validateStep(3, { ...base, timing: 'secepatnya', date: '' }, NOW).date, undefined);
});

test('URL berbahaya ditolak, HTML dibersihkan', () => {
  assert.ok(validateStep(2, { location: 'Bekasi', address: 'javascript:alert(1)' }, NOW).address);
  assert.ok(validateStep(2, { location: 'Bekasi', address: 'data:text/html,x' }, NOW).address);
  assert.equal(validateStep(2, { location: 'Bekasi', address: 'https://maps.google.com/?q=1' }, NOW).address, undefined);
  const d = sanitizeBooking({ name: '<script>alert(1)</script>Ani', complaint: '<b>bau</b>' });
  assert.ok(!/[<>]/.test(d.name + d.complaint));
  assert.equal(d.complaint, 'bau');
  assert.equal(d.name, 'alert(1)Ani');
  assert.equal(sanitizeBooking({ complaint: 'jarak < 10 m' }).complaint, 'jarak 10 m');
});

test('nilai opsi di luar allowlist dibuang; panjang dibatasi; whitespace dirapikan', () => {
  const d = sanitizeBooking({ service: 'hack', name: 'x'.repeat(200), location: '  Bekasi   Timur ' });
  assert.equal(d.service, '');
  assert.equal(d.name.length, 60);
  assert.equal(d.location, 'Bekasi Timur');
});

test('field septic tidak relevan untuk WC mampet & tanggal hilang jika tidak terjadwal', () => {
  const msg = buildBookingMessage({ ...full, service: 'wc-mampet', timing: 'hari-ini' });
  assert.ok(!msg.includes('Jarak parkir'));
  assert.ok(!msg.includes('Akses septic tank'));
  assert.ok(msg.includes('Waktu yang diinginkan: Hari ini'));
});

test('field kosong tidak dimasukkan', () => {
  const msg = buildBookingMessage({ service: 'saluran-mampet', property: 'kos', location: 'Bekasi', name: 'Ani', timing: 'secepatnya' });
  assert.ok(!msg.includes('Alamat / Maps'));
  assert.ok(!msg.includes('Keluhan'));
  assert.ok(!msg.includes('Akses kendaraan'));
});

test('format pesan booking sesuai brief', () => {
  const expected = [
    'Halo sedotwcsanitasi.id, saya ingin memesan / konsultasi layanan.',
    '',
    'Nama: Budi Santoso',
    'Layanan: Sedot WC / Septic Tank',
    'Jenis properti: Rumah',
    'Kota / kecamatan: Jatiasih, Bekasi',
    'Alamat / Maps: https://maps.app.goo.gl/abc123',
    'Akses kendaraan: Gang sempit',
    'Jarak parkir ke septic tank: 10–30 m',
    'Akses septic tank: Belum tahu',
    'Waktu yang diinginkan: Terjadwal, Senin, 14 Desember 2026',
    'Keluhan: Air tidak turun, bau tidak sedap',
    '',
    'Sumber: sedotwcsanitasi.id',
    'Mohon informasi estimasi biaya dan ketersediaan teknisi. Terima kasih.',
  ].join('\n');
  assert.equal(buildBookingMessage(full), expected);
  assert.equal(summaryRows(full).length, 10);
});

test('analytics hanya menerima parameter allowlist yang aman', () => {
  const p = safeParams({
    cta_location: 'hero', service_id: 'sedot-wc', step_number: 2,
    // @ts-expect-error — kunci di luar allowlist harus dibuang
    name: 'Budi',
    area_slug: 'Jl. Kenanga No. 5, Bekasi', // nilai berisi spasi/teks bebas ditolak
  });
  assert.deepEqual(p, { cta_location: 'hero', service_id: 'sedot-wc', step_number: 2 });
});
