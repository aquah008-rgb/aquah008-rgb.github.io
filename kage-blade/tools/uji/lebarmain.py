# main sungguhan di layar panjang: python3 lebarmain.py keluaran.jpg w h
import sys,io
from PIL import Image
from glib import *
out,w,h=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);g=G(w=w,h=h,dpr=2,save={**FULL,'stars':[3]*100,'own':{x:1 for x in HER},'lvl':{x:30 for x in HER}});g.js('window.__noloop=1');I=[]
def shot():I.append(Image.open(io.BytesIO(g.pg.screenshot())).convert('RGB'))
def go(lv,hero,zone,n,act=''):
    g.js('''async([s,h,z,n,act])=>{const v=__save();v.sel=h;__ev('qSet(0)');__start(s,false);await __imgs1();const G=__G,p=__pl();G.zi=z;G.lock=true;G.wave=0;G.waveT=.05;p.x=G.zones[z].x+430;G.cam=p.x-W1();G.hint=0;function W1(){return __ev('W')*.45}
      for(let i=0;i<n;i++){p.hp=p.maxhp;p.sk1=0;__update(1/60);if(i%15===0)__X.render(1/60);if(act&&i===n-26){p.s1=p.s2=p.s3=p.s4=0;__IN[act]=1}}for(let i=0;i<6;i++){__X.render(1/60);await new Promise(r=>setTimeout(r,60))}}''',[lv,hero,zone,n,act]);shot()
go(6,'kage',1,150,'s2');go(24,'hana',0,140,'s1');go(56,'yuki',1,200,'s3');go(83,'daiki',0,160,'s4');go(33,'ren',2,170,'');go(49,'hayate',0,200,'s1')
tw=960;th=round(tw*h/w);c=Image.new('RGB',(tw*2+6,(th+6)*3))
for i,im in enumerate(I):c.paste(im.resize((tw,th),Image.LANCZOS),((i%2)*(tw+6),(i//2)*(th+6)))
c.save(out,quality=88);print(g.E[:4],g.js('__errs.slice(0,4)'));g.end()
