import { test } from 'node:test';
import assert from 'node:assert/strict';
import { buildWhatsAppUrl, normalizeWhatsAppNumber } from '../src/lib/whatsapp.ts';
import { business } from '../src/config/business.ts';
import { waMessages } from '../src/config/messages.ts';
import { services } from '../src/config/services.ts';
import { areas } from '../src/config/areas.ts';
import { problems } from '../src/config/problems.ts';

test('nomor dinormalisasi ke format 62…', () => {
  assert.equal(normalizeWhatsAppNumber('0857-8213-9569'), '6285782139569');
  assert.equal(normalizeWhatsAppNumber('+62 857 8213 9569'), '6285782139569');
});

test('URL memakai nomor konfigurasi pusat & format wa.me', () => {
  const url = buildWhatsAppUrl('Halo');
  assert.equal(url, `https://wa.me/${business.whatsappNumber}?text=Halo`);
});

test('encoding: spasi, ampersand, tanda baca, newline, karakter Indonesia/unicode', () => {
  const msg = 'Halo & selamat pagi! Alamat: Jl. Kenanga No. 5/6, RT 03 — "dekat musala" ?#%+\nBaris 2: bisa jam 08.00–10.00 ✓ Rp350.000 café';
  const url = buildWhatsAppUrl(msg);
  const text = url.split('?text=')[1];
  assert.ok(!/[ \n&#"]/.test(text), 'tidak ada karakter mentah yang merusak query');
  assert.equal(decodeURIComponent(text), msg);
  assert.equal(new URL(url).searchParams.get('text'), msg);
});

test('nomor tidak valid ditolak', () => {
  assert.throws(() => buildWhatsAppUrl('x', '12345'));
  assert.throws(() => buildWhatsAppUrl('x', '0812'));
});

test('semua default message kontekstual menyebut brand website baru', () => {
  const all = [
    ...Object.values(waMessages),
    ...services.map((s) => s.whatsappMessage),
    ...areas.map((a) => a.whatsappMessage),
    ...problems.map((p) => p.whatsappMessage),
  ];
  for (const m of all) assert.ok(m.includes(business.brand), m);
  assert.ok(!all.some((m) => /utm_|gclid|https?:\/\//i.test(m)), 'tanpa UTM/GCLID/URL di pesan');
});

test('pesan homepage sesuai brief', () => {
  assert.equal(waMessages.home, 'Halo, saya mendapatkan informasi dari sedotwcsanitasi.id. Saya ingin menanyakan jasa sedot WC. Mohon info estimasi biaya dan ketersediaan teknisi.');
});
