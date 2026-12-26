const CACHE = 'iron-log-v1';
const CORE = ["./", "./index.html", "./styles.css", "./app.js", "./manifest.webmanifest", "./assets/icon.svg", "./assets/icon-192.png", "./assets/icon-512.png", "./assets/exercises/bench-press.svg", "./assets/exercises/lat-pulldown.svg", "./assets/exercises/incline-dumbbell-press.svg", "./assets/exercises/seated-cable-row.svg", "./assets/exercises/lateral-raises.svg", "./assets/exercises/triceps-pushdown.svg", "./assets/exercises/leg-press.svg", "./assets/exercises/bulgarian-split-squat.svg", "./assets/exercises/seated-leg-curl.svg", "./assets/exercises/leg-extension.svg", "./assets/exercises/standing-calf-raises.svg", "./assets/exercises/cable-crunch.svg", "./assets/exercises/incline-bench-press.svg", "./assets/exercises/chest-supported-row.svg", "./assets/exercises/shoulder-press.svg", "./assets/exercises/hack-squat.svg", "./assets/exercises/dumbbell-biceps-curl.svg", "./assets/exercises/triceps-overhead-extension.svg"];
self.addEventListener('install', event => event.waitUntil(caches.open(CACHE).then(c => c.addAll(CORE)).then(() => self.skipWaiting())));
self.addEventListener('activate', event => event.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim())));
self.addEventListener('fetch', event => {
  if (event.request.method !== 'GET') return;
  event.respondWith(caches.match(event.request).then(cached => cached || fetch(event.request).then(response => {
    const copy = response.clone(); caches.open(CACHE).then(c => c.put(event.request, copy)); return response;
  }).catch(() => caches.match('./index.html'))));
});
