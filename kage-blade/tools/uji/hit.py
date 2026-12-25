# hentakan bingkai saat main sungguhan dari awal panggung (putaran game asli)
import sys
import glib
from glib import *
def run(d,jobs):
    glib.serve.__defaults__=(d,);out=[]
    g=G(w=800,h=360,dpr=2,save=FULL)
    for j in jobs:
        k,a,h,sk=(j.split(':')+['',''])[:4];h=h or 'ren'
        r=g.js('''async([k,a,h,sk])=>{const v=__save(),W=ms=>new Promise(r=>setTimeout(r,ms)),G=__G;v.own[h]=1;v.lvl[h]=15;v.sel=h;v.skins=v.skins||{};v.skin=v.skin||{};if(sk)v.skins[sk]=1;v.skin[h]=sk||null;v.sk={[h]:[0,3,3,3,3]};try{__ev("perfTick=()=>{}")}catch(e){}
          if(k==='s')__start(+a,false);else __duel(2,a,true);const t0=performance.now();await W(100);for(let i=0;i<200&&__ev("WARM.on");i++)await W(30);const ws=performance.now()-t0;const IN=__IN,R=[];let last=performance.now(),run=1;
          const tick=()=>{if(!run)return;const n=performance.now();R.push(n-last);last=n;const p=__pl();if(G.mode==='play'){p.hp=p.maxhp;const L=__EN.filter(e=>!e.dead);let e=null,d=1e9;for(const q of L){const a=Math.abs(q.x-p.x);if(a<d){d=a;e=q}}if(!e){__K.KeyD=1;__K.KeyA=0}else{const s=Math.sign(e.x-p.x);__K.KeyD=d>90&&s>0?1:0;__K.KeyA=d>90&&s<0?1:0;if(d<170&&Math.random()<.2)IN.atk=1;if(d<400){for(const q of['s1','s2','s3','s4'])if(Math.random()<.01)IN[q]=1;if(p.ki>=100&&Math.random()<.03)IN.ult=1}if(Math.random()<.01)IN.dash=1}}requestAnimationFrame(tick)};requestAnimationFrame(tick);await W(14000);run=0;__K.KeyD=__K.KeyA=0;R.shift();R.sort((a,b)=>a-b);const q=x=>Math.round(R[Math.min(R.length-1,Math.floor(R.length*x))]);return{ws:Math.round(ws),n:R.length,med:q(.5),p95:q(.95),p99:q(.99),mx:q(1),b50:R.filter(x=>x>50).length,b100:R.filter(x=>x>100).length}}''',[k,a,h,sk])
        out.append(r)
    e=g.E[:3];g.end();return out,e
jobs=sys.argv[1:];A,ea=run('/tmp/ag_old',jobs);B,eb=run('/tmp/ag',jobs);print('galat',ea,eb)
for j,x,y in zip(jobs,A,B):print('%-30s lama %s\n%-30s baru %s'%(j,x,'',y))
