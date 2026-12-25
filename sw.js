const CACHE='patrulha-v50';
const FILES=['./','index.html','manifest.webmanifest','icon-192.png','icon-512.png','fonts/pixelify-sans-latin-400-normal.woff2','fonts/pixelify-sans-latin-600-normal.woff2','fonts/pixelify-sans-latin-700-normal.woff2','fonts/silkscreen-latin-400-normal.woff2','fonts/silkscreen-latin-700-normal.woff2'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(CACHE).then(c=>c.addAll(FILES)));self.skipWaiting()});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==CACHE).map(k=>caches.delete(k)))));self.clients.claim()});
self.addEventListener('fetch',e=>{e.respondWith(fetch(e.request).then(r=>{const c=r.clone();caches.open(CACHE).then(ca=>ca.put(e.request,c));return r}).catch(()=>caches.match(e.request)))});
