# lembar kontak duel di layar panjang: python3 lebarduel.py keluaran.jpg w h bos,bos,... ; tiap bos: pembuka, siaga, 3 saat pamungkas
import sys,io
from PIL import Image,ImageDraw
from glib import *
out,w,h=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);B=sys.argv[4].split(',')
g=G(w=w,h=h,dpr=1.5,save={**FULL,'stars':[3]*50,'own':{x:1 for x in HER}});g.js('window.__noloop=1');rows=[]
if len(sys.argv)>5:g.js('v=>{__ev("SAF.style.padding=\'0 "+v+"px 0 "+v+"px\';fit()")}',int(sys.argv[5]))
for b in B:
    g.js('''async b=>{const v=__save();v.sel='ren';v.lvl.ren=30;__ev('qSet(0)');__duel(1,b,true);for(let i=0;i<40;i++){await new Promise(r=>setTimeout(r,50));if(await(async()=>{try{return __ev('dReady&&dReady("'+b+'")')}catch(_){return i>20}})())break}
      const p=__pl();for(let i=0;i<45;i++){p.hp=p.maxhp;__update(1/60);if(i%15===0)__X.render(1/60)}__X.render(1/60)}''',b);row=[Image.open(io.BytesIO(g.pg.screenshot())).convert('RGB')]
    g.js('''async()=>{const G=__G,p=__pl();for(let i=0;i<120;i++){p.hp=p.maxhp;__update(1/60);if(i%15===0)__X.render(1/60)}__X.render(1/60)}''');row.append(Image.open(io.BytesIO(g.pg.screenshot())).convert('RGB'))
    g.js('''()=>{const e=__G.boss;if(e&&e.D){e.D.ph=2;__dSt(e,'ULTIMATE')}}''')
    for n in(75,95,110):
        g.js('''async n=>{const p=__pl();for(let i=0;i<n;i++){p.hp=p.maxhp;p.inv=.1;__update(1/60);if(i%12===0)__X.render(1/60)}__X.render(1/60)}''',n);row.append(Image.open(io.BytesIO(g.pg.screenshot())).convert('RGB'))
    rows.append((b,row));print(b,g.js('({st:__G.boss&&__G.boss.D&&__G.boss.D.st,W:__ev("W"),cam:Math.round(__G.cam),x:Math.round(__pl().x)})'),flush=True)
tw=600;th=round(tw*h/w);c=Image.new('RGB',(tw*5,th*len(rows)))
for j,(b,r) in enumerate(rows):
    for i,im in enumerate(r):c.paste(im.resize((tw,th),Image.LANCZOS),(i*tw,j*th))
    ImageDraw.Draw(c).text((8,j*th+th-16),b,fill=(255,255,0))
c.save(out,quality=88);print(g.E[:4],g.js('__errs.slice(0,4)'));g.end()
