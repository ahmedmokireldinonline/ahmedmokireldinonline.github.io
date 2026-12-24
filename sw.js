const CACHE = 'ahmed-site-v3-9f2c7d10';
const SHELL = ['/', '/ar.html', '/tokens.3fb52941.css', '/styles.535b8948.css', '/app.59089f30.js', '/manifest.json', '/assets/logo.svg', '/assets/portrait-860.webp', '/assets/portrait.jpg', '/assets/icon-192.png', '/assets/icon-512.png', '/assets/programs.json', '/assets/fonts/readex-pro-arabic.woff2', '/assets/fonts/readex-pro-latin.woff2'];

self.addEventListener('install', (e) => {
  e.waitUntil(
    caches.open(CACHE)
      .then((c) => Promise.all(SHELL.map((u) => c.add(u).catch(() => {}))))
      .then(() => self.skipWaiting())
  );
});

self.addEventListener('activate', (e) => {
  e.waitUntil(
    caches.keys()
      .then((keys) => Promise.all(keys.filter((k) => k !== CACHE).map((k) => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', (e) => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.origin !== location.origin) return;

  // Pages: network first, so a new build is visible immediately.
  if (req.mode === 'navigate' || (req.headers.get('accept') || '').includes('text/html')) {
    e.respondWith(
      fetch(req, { cache: 'no-store' })
        .then((res) => {
          const copy = res.clone();
          caches.open(CACHE).then((c) => c.put(req, copy)).catch(() => {});
          return res;
        })
        .catch(() => caches.match(req).then((hit) => hit || caches.match('/')))
    );
    return;
  }

  // Media and range requests go straight to the network: caching a partial
  // response stalls playback, and the browser handles seeking itself.
  if (req.headers.has('range') || /\.(mp4|webm|m4a|mp3|wav)$/i.test(url.pathname)) return;

  // Assets: serve the cached copy, refresh it in the background.
  e.respondWith(
    caches.match(req).then((hit) => {
      const net = fetch(req)
        .then((res) => {
          const copy = res.clone();
          caches.open(CACHE).then((c) => c.put(req, copy)).catch(() => {});
          return res;
        })
        .catch(() => hit);
      return hit || net;
    })
  );
});
