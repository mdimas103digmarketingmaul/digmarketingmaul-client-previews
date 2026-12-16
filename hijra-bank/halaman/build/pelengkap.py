"""Syarat & Ketentuan, Kebijakan Privasi, Ambulans: halaman yang ada di menu situs lama.
Sumber: hijra.id/terms-conditions, /ambulance (dibaca 17 Des 2026). Teks Kebijakan Privasi ada di privasi.json,
menunggu pengecekan Legal."""
import json
from layanan import *


def legal(slug, judul, desc, lead, isi, toc, catatan):
    li = ''.join(f'<li><a href="#{i}">{t}</a></li>' for i, t in toc)
    nav = f'<nav class="ar__toc" aria-label="Isi dokumen"><h2>Isi dokumen</h2><ol>{li}</ol></nav>' if toc else '<div class="lg__s" aria-hidden="true"></div>'
    page(slug, judul, desc, [
        hero_type(copy(lead[0], lead[1], '', None, '')).replace('hx--type', 'hx--type hx--lg'),
        f'    <div class="w ar lg">{nav}<div class="ar__m"{" data-article" if toc else ""}><p class="lg__n"><b>Pratinjau desain.</b> {catatan}</p>{isi}</div></div>',
        nexts([('terms-conditions', 'Syarat &amp; Ketentuan', 'Ketentuan umum layanan Hijra') if slug != 'terms-conditions' else ('privacy-policy', 'Kebijakan Privasi', 'Cara kami menjaga data pribadimu'),
               ('ringkasan-informasi', 'Ringkasan Informasi Produk', 'Manfaat, biaya, dan risiko tiap produk'), ('hubungi-kami', 'Hubungi Kami', 'Ada yang ingin ditanyakan?')], ('Baca', 'juga.'))])


legal('terms-conditions', 'Syarat & Ketentuan', 'Syarat dan ketentuan penggunaan layanan pada Platform Hijra.',
      ('Syarat dan <em>ketentuan.</em>', 'Aturan umum penggunaan layanan pada Platform Hijra.'),
      '''<p>Hijra berkomitmen untuk menjunjung transparansi terhadap informasi baik dari aturan, pedoman, panduan, pemberitahuan, dan instruksi dalam hal penggunaan layanan pada Platform Hijra.</p>
      <p>Apabila terdapat perubahan dalam syarat dan ketentuan atau perubahan dalam ketentuan Nasabah secara umum, Hijra akan dengan segera memberikan pemberitahuan melalui Surat Elektronik (e-mail) atau melalui media lainnya yang dikelola oleh Hijra.</p>
      <p>Nasabah sangat dihimbau dan dianjurkan untuk membaca apabila terjadinya perubahan dalam Syarat dan Ketentuan. Segala tindakan yang dilakukan oleh Nasabah akan selalu dianggap sebagai tindakan yang telah menyetujui serta tunduk patuh terhadap setiap dan seluruh Syarat dan Ketentuan ini.</p>''', [],
      'Teks menunggu pengecekan Legal.')
P = json.loads((Path(__file__).parent / 'privasi.json').read_text())
legal('privacy-policy', 'Kebijakan Privasi', 'Cara Hijra memperoleh, menggunakan, menyimpan, dan melindungi Data Pribadi Nasabah, termasuk penggunaan cookie.',
      ('Kebijakan <em>privasi.</em>', 'Cara Hijra memperoleh, menggunakan, dan menjaga Data Pribadi Nasabah, termasuk penggunaan <i>cookie</i>.'),
      P['body'], P['toc'], 'Teks menunggu pengecekan Legal.')

# ================================================================ Ambulans
WA = 'https://wa.me/628111617101'
page('ambulance', 'Ambulans', 'Layanan ambulans gratis dari Hijra Bank dan ALAMI bersama Dompet Dhuafa, dilengkapi tabung oksigen, stretcher, dan kursi roda.', [
    hero_split(copy('Ambulans gratis <em>untuk sesama.</em>', 'Ikhtiar kecil Hijra Bank dan ALAMI, bersama Dompet Dhuafa, untuk menolong yang membutuhkan.', btn('Hubungi lewat WhatsApp', WA, ext=True), None, 'WhatsApp 0811-1617-101'),
               '<img class="amb" src="../halaman/assets/ambulans/mobil.webp" alt="Mobil ambulans Hijra Bank berwarna toska dengan logo Hijra dan Dompet Dhuafa" fetchpriority="high">', 'hx--sky'),
    facts_row([('Di dalam mobil', 'Tabung oksigen'), ('Untuk pasien', 'Stretcher dan kursi roda'), ('Saat dibutuhkan', 'Respons cepat'), ('Biaya', 'Gratis')]),
    sec(duo(h2('Langkah kecil', 'untuk menolong.'), '''<div class="prose rv"><p>Mobil ambulans ini adalah ikhtiar kecil kami untuk menolong sesama, sebagai simbol untuk terus bergerak maju, meski situasi tampak sulit.</p>
      <p>Hijra Bank dan ALAMI berkomitmen menerapkan prinsip syariah dan terdorong untuk membawa manfaat bagi semua, karena kami percaya:</p>
      <p class="amb__q">“Sebaik-baik manusia adalah yang paling bermanfaat bagi manusia lain.”</p></div>''') + '<img class="amb__f rv" src="../halaman/assets/ambulans/senyum.webp" alt="Seorang anak perempuan tersenyum saat maskernya dibantu dipasang" width="1410" height="636" loading="lazy">'),
    sec(h2('Berjalan', 'bersama.') + '''<div class="mtr">
      <article class="rv"><img src="../halaman/assets/ambulans/alami.webp" alt="ALAMI" loading="lazy"><h3>Induk perusahaan</h3><p>ALAMI dan Hijra Bank, perusahaan teknologi yang berprinsip syariah, terdorong untuk bertindak.</p><a class="more" href="https://alamisharia.co.id/" target="_blank" rel="noopener">Buka situs ALAMI <span aria-hidden="true">→</span></a></article>
      <article class="rv"><img src="../halaman/assets/ambulans/dompet-dhuafa.webp" alt="Dompet Dhuafa" loading="lazy"><h3>Mitra kami</h3><p>Lembaga Islam yang berkhidmat dalam pemberdayaan kaum dhuafa dengan pendekatan budaya, melalui kegiatan filantropis dan wirausaha sosial profetik.</p><a class="more" href="https://dompetdhuafa.org/" target="_blank" rel="noopener">Buka situs Dompet Dhuafa <span aria-hidden="true">→</span></a></article></div>''', 'sec--sky'),
    nexts([('visi-misi', 'Visi &amp; Misi', 'Arah dan perjalanan Hijra Bank'), ('ekosistem', 'Ekosistem', 'Yang tumbuh bersama Hijra')], ('Kenali', 'kami lebih dekat.'), ''),
    ])
