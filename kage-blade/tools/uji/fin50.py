import sys
import glib
from glib import *
if len(sys.argv)>3:glib.serve.__defaults__=(sys.argv[3],)
g=G(save=FULL);g.js('window.__noloop=1');H=sys.argv[1].split(',')
for k in range(int(sys.argv[2])):
    h=H[k%len(H)]
    r=g.js('''async o=>{const W=ms=>new Promise(r=>setTimeout(r,ms));const v=__save();v.own[o.h]=1;v.lvl[o.h]=30;v.sel=o.h;v.skin[o.h]=null;__start(49,false);await __imgs1();const G=__G,p=__pl(),IN=__IN;G.zi=G.zones.length-2;p.x=G.zones[G.zones.length-1].x+430;G.cam=p.x-420;let t=0,b=null,log=[],last='',fin=0,stuck=0,hpl=0;
      for(let i=0;i<60*150;i++){if(G.mode!=='play')break;p.hp=p.maxhp;if(i%420===0)p.ki=100;b=__EN.find(e=>e.duel);if(b&&!b._c){b._c=1;b.hp=b.maxhp*.12}
        const e=b&&!b.dead?b:__EN.find(e=>!e.dead);IN.ax=0;if(e){const d=Math.abs(e.x-p.x),s=Math.sign(e.x-p.x);__K.KeyD=d>85&&s>0?1:0;__K.KeyA=d>85&&s<0?1:0;if(d<170&&Math.random()<.22)IN.atk=1;for(const k of['s1','s2','s3','s4'])if(Math.random()<.03)IN[k]=1;if(p.ki>=100&&Math.random()<.2)IN.ult=1;if(Math.random()<.012)IN.jump=1;if(Math.random()<.014)IN.dash=1}
        __update(1/60);t+=1/60;if(b){const q=b.D.st+(G.gfin?'/gf':'')+(b.dead?'/mati':'');if(q!==last){log.push(t.toFixed(1)+':'+q+':'+Math.round(b.hp));last=q}if(b.D.st==='FINAL'&&!b.dead){fin+=1/60;if(fin>20)break}}if(i%120===0)await W(0)}
      __K.KeyA=__K.KeyD=0;for(const k in IN)IN[k]=0;return{t:Math.round(t),mode:G.mode,won:G.won,fin:+fin.toFixed(1),log:log.slice(-8),gf:G.gfin&&{t:G.gfin.t,go:G.gfin.go},st:b&&b.D.st,p:p.state}}''',{'h':h})
    print(('!! ' if r['fin']>12 else 'ok ')+h,r,flush=True)
print(g.E[:3]);g.end()
