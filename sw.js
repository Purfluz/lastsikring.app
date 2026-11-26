/**
 * Lastsikring Pro – Service Worker (Offline Support)
 */

const CACHE_NAME = 'lastsikring-pro-v54';
const ASSETS_TO_CACHE = [
  './',
  './index.html',
  './manifest.json',
  './icon-192.png',
  './icon-512.png',
  './apple-touch-icon.png',
  './css/styles.css?v=54',
  './js/constants.js',
  './js/tables.js',
  './js/engine.js',
  './js/report.js',
  './js/app.js',
  './js/app.bundle.js?v=54',
  './assets/en12195_2_strap_label.jpg?v=30',
  './assets/en12195_3_chain_tag.jpg?v=30',
  './assets/en12195_3_chain_table.jpg'
];

self.addEventListener('install', (e) => {
  e.waitUntil(
    caches.open(CACHE_NAME).then((cache) => {
      return cache.addAll(ASSETS_TO_CACHE);
    })
  );
  self.skipWaiting();
});

self.addEventListener('activate', (e) => {
  e.waitUntil(
    caches.keys().then((keys) => {
      return Promise.all(
        keys.map((k) => {
          if (k !== CACHE_NAME) {
            return caches.delete(k);
          }
        })
      );
    })
  );
  self.clients.claim();
});

self.addEventListener('fetch', (e) => {
  e.respondWith(
    caches.match(e.request).then((res) => {
      return res || fetch(e.request).catch(() => caches.match('./index.html'));
    })
  );
});
