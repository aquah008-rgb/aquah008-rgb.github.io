/* Kage Run service worker: works offline after the first visit */
const V='kage-run-v6.3';
const CORE=["./", "index.html", "manifest.json", "privacy.html", "icon-192.png", "icon-512.png", "bg_b0.webp", "bg_b1.webp", "bg_b2.webp", "bg_b3.webp", "bg_b4.webp", "bg_b5.webp", "bg_b6.webp", "bg_b7.webp", "bg_b8.webp", "bg_b9.webp", "f2_foeR.webp", "f2_foeT.webp", "f3_crow.webp", "f3_oni.webp", "f3_sam.webp", "h2_akane.webp", "h2_akane_card.webp", "h2_aria.webp", "h2_aria_card.webp", "h2_daiki.webp", "h2_daiki_card.webp", "h2_hana.webp", "h2_hana_card.webp", "h2_kage.webp", "h2_kage_card.webp", "h2_kasumi.webp", "h2_kasumi_card.webp", "h2_kohaku.webp", "h2_kohaku_card.webp", "h2_rai.webp", "h2_rai_card.webp", "h2_ren.webp", "h2_ren_card.webp", "h2_taro.webp", "h2_taro_card.webp", "h2_yuki.webp", "h2_yuki_card.webp", "h2_daiki_top.webp", "h2_hana_top.webp", "h2_kage_top.webp", "h2_kasumi_top.webp", "h2_kohaku_top.webp", "h2_rai_top.webp", "h2_ren_top.webp", "h2_taro_top.webp", "h2_yuki_top.webp", "kunai.webp", "ob_obs.webp", "ui_again.webp", "ui_cG.webp", "ui_cK.webp", "ui_cR.webp", "ui_cY.webp", "ui_home.webp", "ui_mute.webp", "ui_pause.webp", "ui_play.webp", "ui_snd.webp"];
self.addEventListener('install',e=>{e.waitUntil(caches.open(V).then(c=>c.addAll(CORE.map(u=>new Request(u,{cache:'reload'})))).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==V).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{
  const r=e.request;if(r.method!=='GET')return;
  const u=new URL(r.url);
  if(u.origin===location.origin){
    e.respondWith(caches.match(r,{ignoreSearch:true}).then(hit=>hit||fetch(r).then(res=>{if(res.ok){const cp=res.clone();caches.open(V).then(c=>c.put(r,cp))}return res})));
  }else if(/fonts\.(googleapis|gstatic)\.com$/.test(u.hostname)){
    e.respondWith(caches.open(V).then(c=>c.match(r).then(hit=>{const net=fetch(r).then(res=>{c.put(r,res.clone());return res}).catch(()=>hit);return hit||net})));
  }
});
