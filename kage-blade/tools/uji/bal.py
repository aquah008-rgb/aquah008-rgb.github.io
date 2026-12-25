# cek keseimbangan save/restore tiap fungsi gambar (tumpukan bocor = makin lama makin berat)
import sys,re
from glib import *
S=open('/tmp/ag/index.html',encoding='utf8').read()
fn=sorted(set(re.findall(r'^function ([A-Za-z0-9_]+)\(',S,re.M)))
g=G(save=FULL);g.js('window.__noloop=1')
g.js('''()=>{const P=CanvasRenderingContext2D.prototype,cv=document.getElementById('cv');window.__d=0;window.__dmin=0;const s=P.save,r=P.restore;P.save=function(){if(this.canvas===cv)__d++;return s.apply(this,arguments)};P.restore=function(){if(this.canvas===cv)__d--;return r.apply(this,arguments)};window.__lk={};}''')
g.js('''n=>{for(const f of n){if(['update','render','loop','save'].includes(f)||/^(upd|__)/.test(f))continue;try{__ev(`{const o=${f};if(typeof o==='function')${f}=function(...a){const d=__d;const v=o.apply(this,a);if(__d!==d){const k='${f}';(__lk[k]=__lk[k]||[0,0])[0]++;__lk[k][1]+=__d-d}return v}}`)}catch(e){}}}''',fn)
for a in sys.argv[1:]:
    h,k,s=(a.split('/')+['',''])[:3]
    r=g.js('''async o=>{__lk={};const R=await __play(o);return{lk:__lk,d:__d,err:R.err.slice(0,2)}}''',{'s':int(s or 20),'hero':h,'skin':k,'lv':20,'god':1,'maxT':60,'r':3,'ki':1})
    print(a,'dalam tumpukan',r['d'],{x:y for x,y in sorted(r['lk'].items(),key=lambda q:-abs(q[1][1]))[:8]},r['err'],flush=True)
g.end()
