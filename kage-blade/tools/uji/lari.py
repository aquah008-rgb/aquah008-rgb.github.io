import sys
sys.path.insert(0,'/home/claude/audit/t')
import glib
from glib import *
glib.serve.__defaults__=(sys.argv[1],)
hero=sys.argv[2];skin=sys.argv[4] if len(sys.argv)>4 else '';g=G(w=960,h=540,dpr=2,save={**FULL,'own':{hero:1},'sel':hero,'lvl':{hero:20},**({'skins':{skin:1},'skin':{hero:skin}} if skin else {})});g.js('window.__noloop=1')
g.js('async h=>{for(let i=0;i<300;i++)__save().seen[i]=1;__start(5,false);await __imgs1();const G=__G;G.zi=0;G.lock=false;G.zones.forEach(z=>z.waves=[]);G.wave=9;G.spq=[];__EN.length=0;for(let i=0;i<60;i++){__EN.length=0;__update(1/60)}}',hero)
from PIL import Image
L=[]
def snap():
    g.js('()=>{__X.render(1/60)}');x=g.js('()=>[(__pl().x-__G.cam)*1,__pl().y,__pl().state,Math.round(__pl().vx)]');g.pg.screenshot(path='/tmp/_r.png');im=Image.open('/tmp/_r.png').convert('RGB');cx=int(x[0]*2);cy=int(x[1]*2);L.append(im.crop((cx-240,cy-330,cx+250,cy+40)));return x
print(snap())
g.js('()=>{__K.KeyD=1;for(let i=0;i<30;i++){__EN.length=0;__update(1/60)}}')
for k in range(11):print(snap()) if k in(0,5) else snap();g.js('()=>{for(let i=0;i<3;i++){__EN.length=0;__update(1/60)}}')
print('galat',g.E[:3],g.js('__errs.slice(0,3)'));g.end()
w,h=L[0].size;S=Image.new('RGB',(w*6,h*2))
for i,x in enumerate(L):S.paste(x,((i%6)*w,(i//6)*h))
S.save(sys.argv[3]);print(S.size)
