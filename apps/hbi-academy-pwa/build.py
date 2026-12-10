# Builds the installable HBI Academy web app from ../biz-english (run from this folder).
import json, os, re, shutil
SRC='../biz-english'; OUT='site'
ART='https://claude.ai/artifact/SEchzkpPoqnRkV15zwkLSH'
shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT+'/icons')
shutil.copytree(SRC+'/audio', OUT+'/audio')
for f in os.listdir('icons'): shutil.copy('icons/'+f, OUT+'/icons/'+f)
s=open(SRC+'/index.html',encoding='utf-8').read()
head='''<link rel="manifest" href="manifest.webmanifest">
<meta name="theme-color" content="#006a4e">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="한백아카데미">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">
<link rel="icon" type="image/png" sizes="192x192" href="icons/icon-192.png">
'''
s=s.replace('<meta name="viewport" content="width=device-width,initial-scale=1">','<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cure">'.replace('cure','cover')+'\n'+head,1)
bar='''<div id="claudeBar" class="noprint" style="display:none;background:#0b4d39;color:#fff;padding:10px max(5vw,16px);font-size:14px;gap:10px;align-items:center;justify-content:space-between;flex-wrap:wrap">
  <span>Claude 롤플레이·평가와 캘린더·노션 연동은 Claude 화면에서 할 수 있어요.</span>
  <a href="'''+ART+'''" target="_blank" rel="noopener" style="color:#fff;font-weight:800;background:#d7263d;padding:8px 14px;border-radius:99px;text-decoration:none">Claude와 연습하기 →</a></div>
'''
s=s.replace('<div class="secs" id="secs">',bar+'<div class="secs" id="secs">',1)
tail='''<script>
if(!window.claude){const b=document.getElementById('claudeBar');if(b)b.style.display='flex'}
if('serviceWorker' in navigator)addEventListener('load',()=>navigator.serviceWorker.register('sw.js').catch(()=>{}));
header_pad();function header_pad(){if(matchMedia('(display-mode: standalone)').matches)document.querySelector('header').style.paddingTop='max(env(safe-area-inset-top),22px)'}
</script>
</body>'''
s=s.replace('</body>',tail,1)
open(OUT+'/index.html','w',encoding='utf-8').write(s)
man={"name":"한백투자아카데미","short_name":"한백아카데미","description":"HBI Academy · 방글라데시 법인 실무 과정","lang":"ko","start_url":"./#home","scope":"./","display":"standalone","orientation":"portrait","background_color":"#006a4e","theme_color":"#006a4e",
 "icons":[{"src":"icons/icon-192.png","sizes":"192x192","type":"image/png"},{"src":"icons/icon-512.png","sizes":"512x512","type":"image/png"},{"src":"icons/maskable-512.png","sizes":"512x512","type":"image/png","purpose":"maskable"}]}
json.dump(man,open(OUT+'/manifest.webmanifest','w',encoding='utf-8'),ensure_ascii=False,indent=1)
aud=sorted('audio/'+f for f in os.listdir(OUT+'/audio'))
core=['./','index.html','manifest.webmanifest','icons/icon-192.png','icons/icon-512.png','icons/apple-touch-icon.png']
import hashlib
ver=hashlib.sha1(s.encode()).hexdigest()[:10]
sw='''const V='hbi-%s',CORE=%s,AUD=%s;
async function audioResp(r){const c=await caches.open(V);let res=await c.match(r.url,{ignoreSearch:true});
 if(!res){try{const f=await fetch(r.url);if(f.ok&&f.status===200){await c.put(r.url,f.clone())}res=f}catch(_){return new Response('',{status:504})}}
 const rg=r.headers.get('range');if(!rg||res.status!==200)return res;
 const buf=await res.clone().arrayBuffer(),m=/bytes=(\\d*)-(\\d*)/.exec(rg),n=buf.byteLength;let a=m&&m[1]?+m[1]:0,b=m&&m[2]?+m[2]:n-1;if(!m||!m[1]&&m[2]){a=Math.max(0,n-(+m?.[2]||n));b=n-1}b=Math.min(b,n-1);
 return new Response(buf.slice(a,b+1),{status:206,headers:{'Content-Type':'audio/mpeg','Content-Range':`bytes ${a}-${b}/${n}`,'Content-Length':String(b-a+1),'Accept-Ranges':'bytes'}})}
self.addEventListener('install',e=>{self.skipWaiting();e.waitUntil(caches.open(V).then(c=>c.addAll(CORE)).then(()=>caches.open(V)).then(async c=>{for(const u of AUD){try{if(!(await c.match(u)))await c.add(u)}catch(_){}}}))});
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==V).map(k=>caches.delete(k)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!=='GET')return;const u=new URL(r.url);if(u.origin!==location.origin)return;
 if(r.mode==='navigate'){e.respondWith(fetch(r).then(res=>{const cp=res.clone();caches.open(V).then(c=>c.put('index.html',cp));return res}).catch(()=>caches.match('index.html')));return}
 if(u.pathname.includes('/audio/')){e.respondWith(audioResp(r));return}
 e.respondWith(caches.match(r,{ignoreSearch:true}).then(h=>h||fetch(r).then(res=>{if(res.ok&&res.status===200){const cp=res.clone();caches.open(V).then(c=>c.put(r,cp))}return res})))});
'''%(ver,json.dumps(core),json.dumps(aud))
open(OUT+'/sw.js','w').write(sw)
shutil.copy('netlify.toml',OUT+'/netlify.toml');open(OUT+'/_headers','w').write('/sw.js\n  Cache-Control: no-cache\n/index.html\n  Cache-Control: no-cache\n/manifest.webmanifest\n  Content-Type: application/manifest+json\n')
print('built',len(aud),'audio, version',ver)
