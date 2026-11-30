/* Organizatones: se instala y funciona sin internet. Primero intenta la red (para recibir mejoras) y si no hay, usa la copia guardada.
   El nombre de la caché lo renueva fuente/construir.py cada vez que cambian las páginas. */
const C='organizatones-3499c1c55a',A=['./','./index.html','./por-colores.html','./manifest-grado.webmanifest','./manifest-colores.webmanifest','./icono-grado-192.png','./icono-grado-512.png','./icono-colores-192.png','./icono-colores-512.png'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(A)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==C).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{if(e.request.method!=='GET'||new URL(e.request.url).origin!==location.origin)return;
 e.respondWith(fetch(e.request).then(r=>{if(r.ok){const cp=r.clone();caches.open(C).then(c=>c.put(e.request,cp))}return r}).catch(()=>caches.match(e.request,{ignoreSearch:true}).then(r=>r||caches.match(/por-colores/.test(e.request.url)?'./por-colores.html':'./index.html'))))});
