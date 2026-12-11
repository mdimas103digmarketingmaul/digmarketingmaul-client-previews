import { business } from '../config/business.ts';

const WA_NUMBER_PATTERN = /^62\d{8,13}$/;

/** Ubah "0857-8213-9569" / "+62 857..." → "6285782139569". */
export function normalizeWhatsAppNumber(input: string): string {
  let digits = input.replace(/\D/g, '');
  if (digits.startsWith('0')) digits = `62${digits.slice(1)}`;
  return digits;
}

export function isValidWhatsAppNumber(number: string): boolean {
  return WA_NUMBER_PATTERN.test(number);
}

/**
 * Bangun link wa.me dengan pesan prefilled.
 * Pesan hanya draft: pelanggan tetap harus menekan "Kirim" di WhatsApp.
 */
export function buildWhatsAppUrl(message: string, number: string = business.whatsappNumber): string {
  const normalized = normalizeWhatsAppNumber(number);
  if (!isValidWhatsAppNumber(normalized)) throw new Error(`Invalid WhatsApp number: ${number}`);
  const text = message.trim();
  return text
    ? `https://wa.me/${normalized}?text=${encodeURIComponent(text)}`
    : `https://wa.me/${normalized}`;
}
