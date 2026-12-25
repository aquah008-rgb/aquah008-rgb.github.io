# lembar kontak bos cerita baru: python3 bos.py keluaran.jpg lv,lv,... [hero] ; tiap level: jalan, siaga, serang, kena
import sys,io
from PIL import Image,ImageDraw
from glib import *
out=sys.argv[1];LV=[int(x) for x in sys.argv[2].split(',')];h=sys.argv[3] if len(sys.argv)>3 else 'ren'
g=G(w=800,h=450,dpr=1,save={**FULL,'stars':[3]*300,'own':{x:1 for x in HER}});g.js('window.__noloop=1');rows=[]
g.js("()=>{const D=Date;__ev('0')}")
for lv in LV:
    r=g.js('''async([s,h])=>{const v=__save();v.sel=h;v.lvl[h]=40;__ev('qSet(0)');__start(s,false);await __imgs1();const G=__G,p=__pl();const z=G.zones[G.zones.length-1];p.x=z.x+300;G.zi=G.zones.length-1;G.lock=true;G.wave=0;G.waveT=.05;G.cam=p.x-420;G.hint=0;
      for(let i=0;i<90;i++){p.hp=p.maxhp;__update(1/60);if(i%15===0)__X.render(1/60)}const b=G.boss;return{n:b&&b.name,d:!!G.duel,th:G.th,bg:G.bg,rule:G.rule,al:G.al&&G.al.h.id,hp:b&&Math.round(b.hp),dmg:b&&Math.round(b.d.dmg),php:Math.round(p.maxhp),atk:Math.round(p.atk)}}''',[lv-1,h])
    print(lv,r,flush=True);row=[]
    for k in('jalan','siaga','serang','kena'):
        g.js('''async k=>{const G=__G,p=__pl(),P=()=>{p.hp=p.maxhp;G.msgT=0;G.shake=0;__update(1/60)};const b=()=>G.boss;
          if(!G.duel&&b()){const e=b();if(k==='jalan'){e.pat=null;e.cd=9;e.x=p.x+430;e.state='walk';e.stun=0;for(let i=0;i<16;i++){e.pat=null;e.cd=9;P();__X.render(1/60)}}
           else if(k==='siaga'){e.pat=null;e.cd=9;for(let i=0;i<70;i++){e.pat=null;e.cd=9;P();if(i>60)__X.render(1/60)}}
           else if(k==='serang'){e.cd=0;e.pat=null;let n=0;for(let i=0;i<240;i++){P();const s=e.pat&&e.pat[e.pi];if(s&&(s.t==='atk'||s.t==='slam'||s.t==='throw')){if(++n>3)break}if(i%6===0)__X.render(1/60)}__X.render(1/60)}
           else{e.pat=null;e.state='hurt';e.st=.3;e.flash=0;for(let i=0;i<3;i++){P();__X.render(1/60)}}}
          else for(let i=0;i<{jalan:60,siaga:60,serang:80,kena:60}[k];i++){P();if(i%10===0)__X.render(1/60)}__X.render(1/60)}''',k)
        row.append(Image.open(io.BytesIO(g.pg.screenshot())).convert('RGB').resize((480,270)))
    rows.append((lv,row))
c=Image.new('RGB',(480*4,270*len(rows)))
for j,(lv,r) in enumerate(rows):
    for i,im in enumerate(r):c.paste(im,(i*480,j*270))
    ImageDraw.Draw(c).text((8,j*270+252),'Lv %d'%lv,fill=(255,255,0))
c.save(out,quality=88);print(g.E[:4],g.js('__errs.slice(0,4)'));g.end()
