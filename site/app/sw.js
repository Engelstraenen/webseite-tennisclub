/* Offline-Cache der Club-App (Demo) */
const C = 'tk-app-v3';
const FILES = ['./', 'index.html', 'app.css?v=3', 'app.js?v=3', 'icon.svg', 'icon-192.png', 'icon-512.png', 'manifest.webmanifest', '../assets/fonts.css?v=3'];
self.addEventListener('install', e => { e.waitUntil(caches.open(C).then(c => c.addAll(FILES)).then(() => self.skipWaiting())); });
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== C).map(k => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  e.respondWith(fetch(e.request).then(r => { const copy = r.clone(); caches.open(C).then(c => c.put(e.request, copy)); return r; }).catch(() => caches.match(e.request)));
});
