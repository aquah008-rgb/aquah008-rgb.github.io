import io
from PIL import Image
from glib import *
R=[]
for q in(0,2):
    for kind in('s','d'):
        g=G(w=800,h=360,dpr=2,save=FULL,init="(()=>{let s=12345;window.__seed=v=>{s=v};Math.random=()=>{s=(s*1103515245+12345)&0x7fffffff;return s/0x7fffffff}})()");g.js('window.__noloop=1')
        r=g.js('''async([kind,q])=>{__seed(777);const v=__save();v.sel='ren';v.lvl.ren=20;__ev('qSet('+q+')');if(kind==='d')__duel(1,'oni',true);else __start(23,false);await __imgs1();__ev('qSet('+q+')');const G=__G,p=__pl();
          if(kind!=='d'){for(let i=0;i<30;i++)__update(1/60);G.zi=0;G.lock=true;G.zones[0].waves=[];G.wave=9;G.spq=[];p.x=G.zones[0].x+400;G.cam=p.x-420;__EN.length=0;for(let i=0;i<4;i++){const e=__spawn(['grunt','thrower','shield','brute'][i],p.x+110+i*60,false);e.hp=e.maxhp=1e6}}else for(let i=0;i<170;i++){p.hp=p.maxhp;__update(1/60)}
          p.ki=100;p.s3=0;__IN.s3=1;for(let i=0;i<400;i++){p.hp=p.maxhp;G.waveT=99;__update(1/60);if(i%12===0)__X.render(1/60);if(i>5&&i%40===0){p.s1=p.s2=p.s3=0;__IN[['s1','s2','s3'][(i/40|0)%3]]=1}if(G.imp>.03){__X.render(1/60);return i}if(i%30===0)await new Promise(r=>setTimeout(r,0))}return -1}''',[kind,q])
        print(q,kind,r,g.E[:2]);R.append(Image.open(io.BytesIO(g.pg.screenshot())).convert('RGB').resize((800,360)));g.end()
c=Image.new('RGB',(1600,730))
for i,im in enumerate(R):c.paste(im,((i%2)*800,(i//2)*365))
c.save('/tmp/z.jpg',quality=88)
