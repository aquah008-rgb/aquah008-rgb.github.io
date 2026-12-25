import sys,re
from glib import *
S=open('/tmp/ag/index.html',encoding='utf8').read()
fn=sorted(set(re.findall(r'^function ((?:draw|spr|spP|rg|id|ambient|animeCut|skillB|skBurst|heroSkill|sunHalo|kit|zline|accDraw|k3|ENOVL|iceShell|mark|bar|duel|sg|jd|km|bn|or|sp)[A-Za-z0-9_]*)\(',S,re.M)))
hs=[a.split('/') for a in sys.argv[1].split(',')]
g=G(save=FULL);g.pg.add_script_tag(path='prof.js');g.pg.add_script_tag(path='fnprof.js');g.js('window.__noloop=1');g.js('n=>__wrap(n)',fn)
for q in hs:
  h=q[0];k=q[1] if len(q)>1 else ''
  for nm,act in [('s1','s1'),('s2','s2'),('s3','s3'),('s4','s4'),('ult','ult')]:
    r=g.js('''async([h,k,nm])=>{const v=__save();v.own[h]=1;v.lvl[h]=20;v.sel=h;if(k)v.skins[k]=1;v.skin[h]=k||null;v.sk={[h]:[0,5,5,5,5]};__start(34,false);const G=__G;for(let i=0;i<30;i++)__update(1/60);const p=__pl();G.zi=0;G.lock=true;G.zones[0].waves=[];G.wave=9;G.spq=[];p.x=G.zones[0].x+450;G.cam=p.x-420;__EN.length=0;for(let i=0;i<6;i++){const e=__spawn(['grunt','thrower','assassin','shield','archer'][i%5],p.x+90+i*45,false);e.hp=e.maxhp=1e6}
      __fn={};p.ki=100;p[nm]=0;__IN[nm]=1;let n=0,ms=0,mx=0;const dur=nm==='ult'?5:1.8;for(let i=0;i<dur*60;i++){p.hp=p.maxhp;G.waveT=99;__update(1/60);if(i%3===0){const c=__frame(1/60);n++;ms+=c.ms;const q=(c.img||0)+(c.fill||0)+(c.stroke||0)+(c.fillRect||0);if(q>mx)mx=q}if(i%30===0)await new Promise(r=>setTimeout(r,0))}return{top:__fnTop(9,n),mx,pt:__PT().length}}''',[h,k,nm])
    print('==',h,k,nm,'puncak',r['mx'],'| '+' | '.join(f"{a[0]} x{a[1]} c{a[2]}"+(f" BLUR{a[3]}" if a[3] else '')+(f" g{a[4]}" if a[4]>1 else '') for a in r['top']),flush=True)
print(g.E[:4]);g.end()
