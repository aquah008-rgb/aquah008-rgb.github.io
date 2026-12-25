# HP lambat memakai grafis 3D: harus kembali ke Anime sendiri
from glib import *
g=G(w=960,h=540,save=FULL,init='try{localStorage.setItem("kb_gfx2","3d")}catch(e){}')
g.js('()=>{__start(5,false)}');cd=g.cx.new_cdp_session(g.pg);cd.send('Emulation.setCPUThrottlingRate',{'rate':4})
for i in range(30):
    g.pg.wait_for_timeout(1000);r=g.js('()=>[window.__gfx,__ev("LITE"),__ev("PQ.hf"),localStorage.getItem("kb_gfx2"),document.getElementById("toast")&&document.getElementById("toast").textContent]');g.js('()=>{const p=__pl();p.hp=p.maxhp}')
    if r[0]=='anime':break
print(i,r,g.E[:3]);g.end()
