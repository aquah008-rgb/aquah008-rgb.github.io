# galeri bos: python3 bos2.py out.jpg dari sampai -> potongan dekat (siaga + serang)
import sys,io
from PIL import Image,ImageDraw
from glib import *
out=sys.argv[1];a,b=int(sys.argv[2]),int(sys.argv[3])
g=G(w=960,h=540,dpr=1,save={**FULL,'stars':[3]*300,'own':{x:1 for x in HER}});g.js('window.__noloop=1');T=[]
g.js("()=>{__ev('MUS.forEach(()=>0)')}")
for lv in range(a,b+1):
    n=g.js('''async s=>{const v=__save();v.sel='ren';v.lvl.ren=40;__ev('qSet(0)');__start(s,false);if(__ev('lvI('+s+').k')===9)return null;await __imgs1();const G=__G,p=__pl();const z=G.zones[G.zones.length-1];z.waves[0].list=z.waves[0].list.slice(0,1);p.x=z.x+300;G.zi=G.zones.length-1;G.lock=true;G.wave=0;G.waveT=.05;G.cam=p.x-420;G.hint=0;
      for(let i=0;i<75;i++){p.hp=p.maxhp;__update(1/60)}const e=G.boss;if(!e)return'TIDAK ADA BOS';for(let i=0;i<50;i++){e.pat=null;e.cd=9;e.x=p.x+260;e.vx=0;e.f=-1;p.hp=p.maxhp;G.msgT=0;G.shake=0;__update(1/60);if(i>40)__X.render(1/60)}return e.name+' | '+e.bs.st}''',lv-1)
    if not n:continue
    def crop():
        x=g.js("__G.boss?__G.boss.x-__G.cam:500");im=Image.open(io.BytesIO(g.pg.screenshot())).convert('RGB');x=max(150,min(810,x));return im.crop((int(x-150),210,int(x+150),510))
    A=crop()
    g.js('''async()=>{const G=__G,p=__pl(),e=G.boss;if(!e)return;e.cd=0;e.pat=null;let n=0;for(let i=0;i<240;i++){p.hp=p.maxhp;p.x=Math.min(p.x,e.x-90);G.msgT=0;G.shake=0;__update(1/60);const s=e.pat&&e.pat[e.pi];if(s&&(s.t==='atk'||s.t==='slam'||s.t==='throw')){if(++n>2)break}if(i%6===0)__X.render(1/60)}__X.render(1/60)}''')
    B=crop();T.append((lv,n,A,B))
W=6;c=Image.new('RGB',(W*304,((len(T)+W//2-1)//(W//2))*318));d=ImageDraw.Draw(c)
for i,(lv,n,A,B) in enumerate(T):
    x,y=(i%(W//2))*608,(i//(W//2))*318;c.paste(A,(x,y));c.paste(B,(x+302,y));d.text((x+4,y+302),f'{lv} {n}',fill=(255,255,120))
c.save(out,quality=88);print(len(T),g.E[:4],g.js('__errs.slice(0,4)'));g.end()
