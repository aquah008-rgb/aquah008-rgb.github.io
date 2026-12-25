# laju bingkai nyata (perangkat lunak) dengan putaran game asli, mutu dikunci
import sys
import glib
from glib import *
def run(d,jobs,q):
    glib.serve.__defaults__=(d,);g=G(w=800,h=360,dpr=2,save=FULL);out=[]
    for h,k,sk in jobs:
        r=g.js('''async([h,k,nm,q])=>{const v=__save();v.own[h]=1;v.lvl[h]=20;v.sel=h;v.skins=v.skins||{};v.skin=v.skin||{};if(k)v.skins[k]=1;v.skin[h]=k||null;v.sk={[h]:[0,5,5,5,5]};
          __ev("perfTick=()=>{}");__ev("LITE="+q[0]+";DPRC="+q[1]+";fit()");__start(23,false);const G=__G;const W=ms=>new Promise(r=>setTimeout(r,ms));for(let i=0;i<80&&__ev("WARM.on");i++)await W(100);const p=__pl();G.zi=0;G.lock=true;G.zones[0].waves=[];G.wave=9;G.spq=[];p.x=G.zones[0].x+450;G.cam=p.x-420;__EN.length=0;for(let i=0;i<8;i++){const e=__spawn(['grunt','thrower','assassin','shield','archer'][i%5],p.x+90+i*45,false);e.hp=e.maxhp=1e6}
          const R=[];let n=0,t0=performance.now(),last=t0,run=1;const tick=t=>{if(!run)return;n++;const x=performance.now();R.push(x-last);last=x;p.hp=p.maxhp;p.inv=0;G.waveT=99;if(nm!=='lari'){p.ki=100;if(p.state==='idle'||p.state==='run')if((p[nm]||0)<=0||nm==='ult')__IN[nm]=1;if(nm!=='ult')p[nm]=Math.min(p[nm]||0,.3)}requestAnimationFrame(tick)};requestAnimationFrame(tick);await W(5000);run=0;const T=performance.now()-t0;R.sort((a,b)=>a-b);return[+(n/T*1000).toFixed(1),Math.round(R[R.length>>1]),Math.round(R[Math.floor(R.length*.95)]),Math.round(R[R.length-1])]}''',[h,k,sk,q])
        out.append(r)
    e=g.E[:3];g.end();return out,e
jobs=[(a.split(':')[0].split('/')+[''])[:2]+[a.split(':')[1]] for a in sys.argv[2:]];q=json.loads(sys.argv[1])
A,ea=run('/tmp/ag_old',jobs,q);B,eb=run('/tmp/ag',jobs,q);print('galat',ea,eb)
for j,x,y in zip(jobs,A,B):print('%-26s lama fps %5.1f tengah %3d p95 %4d maks %4d | baru fps %5.1f tengah %3d p95 %4d maks %4d'%('/'.join(j),*x,*y))
