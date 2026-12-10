/* ParkDay Paris service worker. Version 2 (new design). Scope: ./parkday-v2/ only; the original page's worker and cache are separate.
   It caches files for offline use. It never touches localStorage, so updates keep plans, settings and ticks. */
const VERSION = 'pdv2-1';
const CORE = [
  './dayplan-v2.html',
  '../magic-v2-assets/castle.svg',
  './manifest.webmanifest',
  '../parkday/icon-192.png',
  '../parkday/icon-512.png',
  '../parkday/apple-touch-icon.png'
];
self.addEventListener('install', e => {
  e.waitUntil(caches.open(VERSION).then(c => c.addAll(CORE)).catch(() => {}));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k.startsWith('pdv2-') && k !== VERSION).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('message', e => { if (e.data === 'skipWaiting') self.skipWaiting(); });
self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  /* live data, sign-in and saving always go to the network */
  if (/themeparks\.wiki|supabase\.co/.test(url.hostname)) return;
  const sameOrigin = url.origin === self.location.origin;
  const isLib = url.hostname === 'cdn.jsdelivr.net';
  if (!sameOrigin && !isLib) return;
  if (req.mode === 'navigate' || url.pathname.endsWith('/dayplan-v2.html')) {
    /* the page: network first, so updates arrive; cached copy when offline */
    e.respondWith(fetch(req).then(res => { const copy = res.clone(); caches.open(VERSION).then(c => c.put('./dayplan-v2.html', copy)); return res; })
      .catch(() => caches.match('./dayplan-v2.html')));
    return;
  }
  /* icons, images and the sign-in library: cache first, refresh in the background */
  e.respondWith(caches.match(req).then(hit => {
    const net = fetch(req).then(res => { if (res && (res.ok || res.type === 'opaque')) { const copy = res.clone(); caches.open(VERSION).then(c => c.put(req, copy)); } return res; }).catch(() => hit);
    return hit || net;
  }));
});
self.addEventListener('notificationclick', e => {
  e.notification.close();
  e.waitUntil(self.clients.matchAll({ type: 'window' }).then(list => list.length ? list[0].focus() : self.clients.openWindow('./dayplan-v2.html')));
});
