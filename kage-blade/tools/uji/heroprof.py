import sys,json
from glib import *
H=sys.argv[1].split(',') if len(sys.argv)>1 else HER
g=G(save=FULL);g.pg.add_script_tag(path='prof.js');g.js('window.__noloop=1')
print('pasca siap')
for h in H:
  for k in SK[h]:
    r=g.js('''async([h,k])=>{const v=__save(),out={};v.own[h]=1;v.lvl[h]=20;v.sel=h;if(k)v.skins[k]=1;v.skin[h]=k||null;v.sk={[h]:[0,5,5,5,5]};
     const run=async(nm,act,dur)=>{__start(34,false);const G=__G;for(let i=0;i<30;i++)__update(1/60);const p=__pl();G.zi=0;G.lock=true;G.zones[0].waves=[];G.wave=9;G.spq=[];G.waveT=99;p.x=G.zones[0].x+450;G.cam=p.x-420;__EN.length=0;for(let i=0;i<7;i++){const e=__spawn(['grunt','thrower','assassin','shield','archer'][i%5],p.x+90+i*45,false);e.hp=e.maxhp=1e6}
       const F=[];act(p);for(let i=0;i<dur*60;i++){p.hp=p.maxhp;G.waveT=99;__update(1/60);if(i%2===0){F.push(__frame(1/60));if(i%20===0)await new Promise(r=>setTimeout(r,0))}}
       const S=F.slice().sort((a,b)=>b.ms-a.ms),mx=k=>Math.max(...F.map(f=>f[k]||0)),av=k=>F.reduce((s,f)=>s+(f[k]||0),0)/F.length;const calls=f=>(f.img||0)+(f.fill||0)+(f.stroke||0)+(f.fillRect||0)+(f.fillText||0)+(f.strokeText||0);
       out[nm]={ms:+av('ms').toFixed(1),mak:Math.round(S[0].ms),call:Math.round(F.reduce((s,f)=>s+calls(f),0)/F.length),callMx:Math.max(...F.map(calls)),img:mx('img'),Mpx:+(mx('imgPx')/1e6).toFixed(1),gradMpx:+(mx('gradPx')/1e6).toFixed(1),grad:mx('grad'),blur:mx('blur'),PT:__PT().length}};
     await run('jalan',p=>{},.6);
     for(const s of['s1','s2','s3','s4'])await run(s,p=>{p[s]=0;__IN[s]=1},1.8);
     await run('ult',p=>{p.ki=100;__IN.ult=1},5);
     await run('tenaga',p=>{__IN.atk=1;__IN.hold=1;setTimeout(()=>{},0);let n=0;const id=0},1.6);__IN.hold=0;
     return out}''',[h,k])
    print('==',h,k or '-');[print('  %-7s'%n,' '.join(f'{a}={b}' for a,b in q.items())) for n,q in r.items()];sys.stdout.flush()
print(g.E[:5],g.js('__errs.slice(0,3)'));g.end()
