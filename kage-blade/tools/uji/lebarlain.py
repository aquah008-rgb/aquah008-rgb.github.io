# layar potongan bos, layar tunggu, grafis 3D dan vektor di layar panjang
import sys,io
from PIL import Image
from glib import *
w,h=int(sys.argv[2]),int(sys.argv[3]);g=G(w=w,h=h,dpr=1.5,save={**FULL,'own':{x:1 for x in HER},'lvl':{x:20 for x in HER}});I=[]
def shot():I.append(Image.open(io.BytesIO(g.pg.screenshot())).convert('RGB'))
g.js('window.__noloop=1')
for b in('oni','shogun','kuroma'):
    g.js('''async b=>{__save().sel='ren';__ev('qSet(0)');__duel(1,b,true);for(let i=0;i<60;i++)await new Promise(r=>setTimeout(r,40));await __imgs1();const p=__pl();for(let i=0;i<160;i++){p.hp=p.maxhp;__update(1/60)}const G=__G;G.duel.cut=G.t;for(let i=0;i<28;i++){p.hp=p.maxhp;__update(1/60)}__X.render(1/60)}''',b);g.pg.wait_for_timeout(200);g.js('()=>__X.render(1/60)');shot()
g.js('''async()=>{__start(7,false);window.__noloop=0;await new Promise(r=>setTimeout(r,120));window.__noloop=1}''');shot()
for m in('3d','2d'):
    g.js('''async m=>{window.__gfx=m;if(m==='3d')__K3.load('assets/3d/');for(let i=0;i<100&&m==='3d'&&!__K3.ok;i++)await new Promise(r=>setTimeout(r,100));__start(2,false);const G=__G,p=__pl();G.zi=1;G.lock=true;G.wave=0;G.waveT=.05;p.x=G.zones[1].x+430;G.cam=p.x-540;for(let i=0;i<130;i++){p.hp=p.maxhp;__update(1/60);if(i%20===0)__X.render(1/60)}__X.render(1/60)}''',m);g.pg.wait_for_timeout(150);shot()
tw=900;th=round(tw*h/w);c=Image.new('RGB',(tw*2+6,(th+6)*3))
for i,im in enumerate(I):c.paste(im.resize((tw,th),Image.LANCZOS),((i%2)*(tw+6),(i//2)*(th+6)))
c.save(sys.argv[1],quality=88);print(g.E[:4],g.js('__errs.slice(0,4)'));g.end()
