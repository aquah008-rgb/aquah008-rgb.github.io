# jurus pamungkas tiap hero di layar panjang: python3 lebarult.py keluaran.jpg w h hero,hero,...
import sys,io
from PIL import Image,ImageDraw
from glib import *
out,w,h=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);HL=sys.argv[4].split(',')
g=G(w=w,h=h,dpr=1.5,save={**FULL,'stars':[3]*50,'own':{x:1 for x in HER}});g.js('window.__noloop=1');rows=[]
for q in HL:
    hid,k=(q.split('/')+[''])[:2]
    g.js('''async([h,k])=>{const v=__save();v.sel=h;v.lvl[h]=30;v.skins=v.skins||{};v.skin=v.skin||{};if(k)v.skins[k]=1;v.skin[h]=k||null;__ev('qSet(0)');__start(3,false);const G=__G;for(let i=0;i<30;i++){__update(1/60);await new Promise(r=>setTimeout(r,40))}
      const p=__pl();G.zi=0;G.lock=true;G.zones[0].waves=[];G.wave=9;G.spq=[];p.x=G.zones[0].x+380;G.cam=G.zones[0].x-140;__EN.length=0;for(let i=0;i<5;i++){const e=__spawn(['grunt','thrower','shield','archer','brute'][i%5],p.x+130+i*110,false);e.hp=e.maxhp=1e6}
      for(let i=0;i<20;i++){G.waveT=99;__update(1/60)}__X.render(1/60);p.ki=100;__IN.ult=1}''',[hid,k]);row=[]
    for n in(28,36,40,50,50):
        g.js('''async n=>{const G=__G,p=__pl();for(let i=0;i<n;i++){G.waveT=99;p.hp=p.maxhp;__update(1/60);if(i%8===0)__X.render(1/60)}__X.render(1/60);await new Promise(r=>setTimeout(r,60))}''',n);row.append(Image.open(io.BytesIO(g.pg.screenshot())).convert('RGB'))
    rows.append((q,row));print(q,flush=True)
tw=600;th=round(tw*h/w);c=Image.new('RGB',(tw*5,th*len(rows)))
for j,(b,r) in enumerate(rows):
    for i,im in enumerate(r):c.paste(im.resize((tw,th),Image.LANCZOS),(i*tw,j*th))
    ImageDraw.Draw(c).text((8,j*th+th-16),b,fill=(255,255,0))
c.save(out,quality=88);print(g.E[:4],g.js('__errs.slice(0,4)'));g.end()
