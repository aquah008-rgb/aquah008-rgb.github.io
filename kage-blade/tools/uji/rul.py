# tangkapan tengah level: python3 rul.py out.jpg lv:hero:detik ...
import sys,io
from PIL import Image
from glib import *
g=G(w=960,h=540,save={**FULL,'stars':[3]*300,'own':{x:1 for x in HER}});g.js('window.__noloop=1');L=[]
for a in sys.argv[2:]:
    s,h,t=a.split(':')
    print(a,g.js('''async([s,h,t])=>{const v=__save();v.sel=h;v.lvl[h]=36;__ev('qSet(0)');__start(s,false);await __imgs1();const G=__G,p=__pl(),K=__K;for(let i=0;i<t*60;i++){p.hp=p.maxhp;const L=__EN.filter(e=>!e.dead);let e=null,d=1e9;for(const q of L){const a=Math.abs(q.x-p.x);if(a<d){d=a;e=q}}K.KeyA=K.KeyD=0;if(e){const s=Math.sign(e.x-p.x);K.KeyD=d>85&&s>0?1:0;K.KeyA=d>85&&s<0?1:0;if(d<170&&Math.random()<.2)__IN.atk=1}else if(!G.lock)K.KeyD=1;__update(1/60);if(i%6===0||i>t*60-4)__X.render(1/60)}__X.render(1/60);return{rule:G.rule,al:G.al&&G.al.h.id,en:__EN.length,alx:G.al&&Math.round(G.al.x-p.x)}}''',[int(s)-1,h,float(t)]))
    L.append(Image.open(io.BytesIO(g.pg.screenshot())).convert('RGB').resize((800,450)))
c=Image.new('RGB',(1600,450*((len(L)+1)//2)))
for i,im in enumerate(L):c.paste(im,((i%2)*800,(i//2)*450))
c.save(sys.argv[1],quality=88);print(g.E[:4],g.js('__errs.slice(0,4)'));g.end()
