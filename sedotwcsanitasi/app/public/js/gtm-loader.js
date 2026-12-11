// Memuat Google Tag Manager hanya jika ID tersedia (lihat PUBLIC_GTM_ID). File eksternal agar CSP tetap ketat.
(function () {
  var s = document.currentScript;
  var id = s && s.getAttribute('data-gtm-id');
  if (!id || !/^GTM-[A-Z0-9]+$/.test(id)) return;
  window.dataLayer = window.dataLayer || [];
  window.dataLayer.push({ 'gtm.start': new Date().getTime(), event: 'gtm.js' });
  var g = document.createElement('script');
  g.async = true;
  g.src = 'https://www.googletagmanager.com/gtm.js?id=' + encodeURIComponent(id);
  document.head.appendChild(g);
})();
