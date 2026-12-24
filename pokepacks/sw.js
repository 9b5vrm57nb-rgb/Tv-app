// Packkist service worker: pushmeldingen en een slimme cache.
//  - de pagina zelf: eerst het netwerk (zodat updates meteen binnenkomen), offline uit de cache
//  - kaartdata (.json, ook van de Pokémon TCG API) en iconen: meteen uit de cache, op de achtergrond ververst
//  - de update-check (?u=), Supabase en kaartfoto's: altijd rechtstreeks
const CACHE = 'packkist-v1';

self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil((async () => {
  for (const k of await caches.keys()) if (k !== CACHE) await caches.delete(k);
  await self.clients.claim();
})()));

const isData = url => url.origin === self.location.origin && /\.(json|png)$/.test(url.pathname)
  || url.hostname === 'api.pokemontcg.io';
const isPage = (req, url) => req.mode === 'navigate' || (url.origin === self.location.origin && /\/(index\.html)?$/.test(url.pathname));

self.addEventListener('fetch', e => {
  const req = e.request; if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.searchParams.has('u') || req.cache === 'no-store') return;   // update-check: altijd vers
  if (isPage(req, url)) {
    e.respondWith((async () => {
      try {
        const res = await fetch(req);
        if (res.ok) (await caches.open(CACHE)).put(url.origin + url.pathname, res.clone());
        return res;
      } catch {
        return (await caches.match(url.origin + url.pathname)) || (await caches.match(self.registration.scope + 'index.html')) || Response.error();
      }
    })());
    return;
  }
  if (isData(url)) {
    e.respondWith((async () => {
      const c = await caches.open(CACHE), hit = await c.match(req);
      const fresh = fetch(req).then(res => { if (res.ok) c.put(req, res.clone()); return res; }).catch(() => null);
      if (hit) { e.waitUntil(fresh); return hit; }
      return (await fresh) || Response.error();
    })());
  }
});

self.addEventListener('push', e => {
  let d = {};
  try { d = e.data ? e.data.json() : {}; } catch { d = {body: e.data ? e.data.text() : ''}; }
  e.waitUntil(self.registration.showNotification(d.title || 'Packkist', {
    body: d.body || '', icon: 'icon-192.png', badge: 'icon-192.png', tag: d.tag || 'packkist', data: {url: d.url || './index.html'}
  }));
});
self.addEventListener('notificationclick', e => {
  e.notification.close();
  const url = new URL((e.notification.data && e.notification.data.url) || './index.html', self.registration.scope).href;
  e.waitUntil(clients.matchAll({type: 'window', includeUncontrolled: true}).then(cs => {
    for (const c of cs) if (c.url.startsWith(self.registration.scope)) { c.navigate(url).catch(() => {}); return c.focus(); }
    return clients.openWindow(url);
  }));
});
