/* Offline cache for the app pages only (registered with scope ./app). */
const CACHE='app-cache-v1';
const ASSETS=['./app.html','./app-dlp.html','./app-daw.html','./magic-v2-assets/castle.svg'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(CACHE).then(c=>c.addAll(ASSETS)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n.startsWith('app-cache-')&&n!==CACHE).map(n=>caches.delete(n)))).then(()=>self.clients.claim()))});
const base=new URL('./',self.location).pathname;
function ours(u){if(u.origin!==self.location.origin||!u.pathname.startsWith(base))return false;const p=u.pathname.slice(base.length);return p.startsWith('app')||p.startsWith('magic-v2-assets/')}
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!=='GET')return;const u=new URL(r.url);if(!ours(u))return;
 if(r.mode==='navigate'||u.pathname.endsWith('.html')){
  e.respondWith(new Promise(resolve=>{let done=false;const fromCache=()=>caches.match(r,{ignoreSearch:true});
   const t=setTimeout(()=>fromCache().then(c=>{if(c&&!done){done=true;resolve(c)}}),4000);
   fetch(r,{cache:'no-store'}).then(res=>{if(res.ok){const cp=res.clone();caches.open(CACHE).then(c=>c.put(u.pathname,cp))}if(!done){done=true;clearTimeout(t);resolve(res)}}).catch(()=>fromCache().then(c=>{if(!done){done=true;clearTimeout(t);resolve(c||Response.error())}}))}));
  return}
 e.respondWith(caches.match(r,{ignoreSearch:true}).then(c=>c||fetch(r).then(res=>{if(res.ok){const cp=res.clone();caches.open(CACHE).then(cc=>cc.put(r,cp))}return res})))});
