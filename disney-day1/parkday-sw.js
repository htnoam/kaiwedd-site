/* ParkDay Paris service worker. Scope: ./dayplan only, so no other page in this folder is affected.
   It caches files for offline use. It never touches localStorage, so updates keep plans, settings and ticks. */
const VERSION = 'parkday-v1';
const CORE = [
  './dayplan.html',
  './magic-v2-assets/castle.svg',
  './parkday/manifest.webmanifest',
  './parkday/icon-192.png',
  './parkday/icon-512.png',
  './parkday/apple-touch-icon.png'
];
self.addEventListener('install', e => {
  e.waitUntil(caches.open(VERSION).then(c => c.addAll(CORE)).catch(() => {}));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k.startsWith('parkday-') && k !== VERSION).map(k => caches.delete(k)))).then(() => self.clients.claim()));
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
  if (req.mode === 'navigate' || url.pathname.endsWith('/dayplan.html')) {
    /* the page: network first, so updates arrive; cached copy when offline */
    e.respondWith(fetch(req).then(res => { const copy = res.clone(); caches.open(VERSION).then(c => c.put('./dayplan.html', copy)); return res; })
      .catch(() => caches.match('./dayplan.html')));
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
  e.waitUntil(self.clients.matchAll({ type: 'window' }).then(list => list.length ? list[0].focus() : self.clients.openWindow('./dayplan.html')));
});
