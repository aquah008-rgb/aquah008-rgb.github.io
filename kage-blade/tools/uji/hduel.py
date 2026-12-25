import sys,re
from glib import *
S=open('/tmp/ag/index.html',encoding='utf8').read()
fn=[f for f in sorted(set(re.findall(r'^function ([A-Za-z0-9_]+)\(',S,re.M))) if not re.match(r'(update|render|loop|upd|save|start|warm|stamp|part$|burst|svFix|persist|sfx|tone|noise|au$)',f)]
g=G(save=FULL);g.pg.add_script_tag(path='prof.js');g.pg.add_script_tag(path='fnprof.js');g.js('window.__noloop=1');g.js('n=>__wrap(n)',fn)
for b in sys.argv[1].split(','):
    r=g.js('''async([bid,q])=>{const v=__save();v.sel='ren';v.lvl.ren=15;v.skin={};__ev("qSet("+q+")");__duel(3,bid,true);await __imgs1();const G=__G,p=__pl(),e=__EN.find(x=>x.duel),O=[];for(let i=0;i<150;i++)__update(1/60);
      for(const st of['IDLE','BASIC','SKILL_1','SKILL_3','SKILL_4','ULTIMATE','CHARGE']){e.D.st='IDLE';e.D.seq=[];e.D.ph=st==='IDLE'?1:3;e.hp=e.maxhp*.5;if(st!=='IDLE'){try{__dSt(e,st)}catch(x){continue}if(e.D.st!==st)continue}else{e.D.ai=9;p.x=e.x-420}__fn={};let n=0,mx=0,g=0,bl=0;for(let i=0;i<(st==='ULTIMATE'?320:110);i++){p.hp=p.maxhp;p.inv=9;__update(1/60);if(i%4===0){const c=__frame(1/60);n++;const q=(c.img||0)+(c.fill||0)+(c.stroke||0)+(c.fillRect||0)+(c.fillText||0)+(c.strokeText||0);g+=c.grad||0;bl+=c.blur||0;if(q>mx)mx=q}if(i%40===0)await new Promise(r=>setTimeout(r,0))}O.push([st,mx,Math.round(g/n),+(bl/n).toFixed(1),__fnTop(10,n)])}return O}''',[b,int(sys.argv[2]) if len(sys.argv)>2 else 0])
    for st,mx,gr,bl,top in r:print('==',b,st,'puncak',mx,'gradasi',gr,'blur',bl,'| '+' | '.join(f"{a[0]} x{a[1]} c{a[2]}"+(f" g{a[4]}" if a[4]>1 else '') for a in top),flush=True)
print(g.E[:4]);g.end()
