# hentakan pertama: kanvas/cap yang baru dibuat saat bos memakai jurus pertama kali
import sys
from glib import *
LQ=int(sys.argv[1]);g=G(save=FULL,w=800,h=360,dpr=2)
g.js('''()=>{const c=document.createElement('canvas');c.width=c.height=4;const x=c.getContext('2d',{willReadFrequently:true}),cv=document.getElementById('cv');window.__sync=()=>{x.drawImage(cv,0,0,4,4);return x.getImageData(0,0,1,1).data[0]}}''')
for b in sys.argv[2:]:
    r=g.js('''async([b,q])=>{window.__noloop=0;const v=__save();v.sel='ren';v.lvl.ren=15;__ev("qSet("+q+")");__duel(3,b,true);const W=ms=>new Promise(r=>setTimeout(r,ms));for(let i=0;i<400&&__ev("WARM.on");i++)await W(50);await W(300);window.__noloop=1;await W(60);__ev("qSet("+q+")");const G=__G,p=__pl(),out=[];for(let i=0;i<140;i++){p.hp=p.maxhp;p.inv=9;__update(1/60);if(i%4===0)__X.render(1/60)}__sync();
      const e=__EN.find(x=>x.duel);for(const s of ['BASIC','HOLD','DASH','SKILL_1','SKILL_2','SKILL_3','SKILL_4','SKILL_5','ULTIMATE','STAG','EXE']){e.D.st='IDLE';e.D.seq=[];e.D.ph=3;e.hp=e.maxhp*.5;try{__dSt(e,s)}catch(x){continue}if(e.D.st!==s)continue;let n=0,L=[],top=0;for(let i=0;i<260&&e.D.st===s;i++){p.hp=p.maxhp;p.inv=9;const c0=__cv.refs.length,u0=performance.now();__update(1/60);const u=performance.now()-u0;if(i%2===0){const t=performance.now();__X.render(1/60);const j=performance.now()-t;__sync();const f=performance.now()-t;const nw=__cv.refs.slice(c0).map(([r,s])=>{const c=r.deref();return c?c.width+'x'+c.height+' '+(s.match(/at (?!stamp)([A-Za-z0-9_.]+) /)||[])[1]:'?'});if(f>top)top=f;if(f>32||nw.length)L.push([i,+u.toFixed(1),+j.toFixed(1),+f.toFixed(1),nw.slice(0,4)])}if(i%30===0)await W(0)}out.push([s,+top.toFixed(1),L.sort((a,b)=>b[3]-a[3]).slice(0,3)])}return out}''',[b,LQ])
    print('==',b)
    for s,t,L in r:print('  ',s,t,L if L else '')
print(g.E[:3],g.js('__errs.slice(0,3)'));g.end()
