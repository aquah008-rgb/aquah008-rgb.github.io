# tampilan tiap tingkat mutu pada keadaan yang sama
import sys,io,base64
from PIL import Image
from glib import *
RNG="(()=>{let s=12345;window.__seed=v=>{s=v};Math.random=()=>{s=(s*1103515245+12345)&0x7fffffff;return s/0x7fffffff}})()"
out=sys.argv[1];rows=[]
for a in sys.argv[2:]:
    m,fr=a.rsplit('@',1);fr=int(fr);row=[]
    for q in(0,1,2,3):
        g=G(w=800,h=360,dpr=2,save=FULL,init=RNG);g.js('window.__noloop=1')
        p=m.split(':');h,k=(p[1].split('/')+[''])[:2]
        g.js('''async([kind,arg,h,k,sk,fr,q])=>{__seed(777);const v=__save();v.own[h]=1;v.lvl[h]=20;v.sel=h;v.skins=v.skins||{};v.skin=v.skin||{};if(k)v.skins[k]=1;v.skin[h]=k||null;__ev('qSet('+q+')');if(kind==='d')__duel(1,arg,true);else __start(+arg,false);await __imgs1();__ev('qSet('+q+')');const G=__G,p=__pl();
          if(kind!=='d'){for(let i=0;i<30;i++)__update(1/60);G.zi=0;G.lock=true;G.zones[0].waves=[];G.wave=9;G.spq=[];p.x=G.zones[0].x+400;G.cam=p.x-420;__EN.length=0;for(let i=0;i<5;i++){const e=__spawn(['grunt','thrower','shield','archer','brute'][i%5],p.x+110+i*60,false);e.hp=e.maxhp=1e6}}else for(let i=0;i<170;i++){p.hp=p.maxhp;__update(1/60)}
          p.ki=100;if(sk!=='diam'){p[sk]=0;__IN[sk]=1}for(let i=0;i<=fr;i++){p.hp=p.maxhp;G.waveT=99;__update(1/60);if(i%12===0||i>fr-3)__X.render(1/60);if(i%30===0)await new Promise(r=>setTimeout(r,0))}}''',[p[0][0],p[0][1:],h,k,p[2],fr,q])
        row.append(Image.open(io.BytesIO(g.pg.screenshot())).convert('RGB'));print(a,q,g.js('[__ev("LITE"),__ev("DPR")]'),g.E[:2],flush=True);g.end()
    rows.append(row)
w,h=800,360;c=Image.new('RGB',(w*2,h*2*len(rows)))
for j,r in enumerate(rows):
    for i,im in enumerate(r):c.paste(im.resize((w,h),Image.LANCZOS),((i%2)*w,(j*2+i//2)*h))
c.save(out,quality=90)
