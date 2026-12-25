import sys
import glib
from glib import *
if len(sys.argv)>2:glib.serve.__defaults__=(sys.argv[2],)
jobs=sys.argv[1].split(',')
g=G(w=800,h=360,dpr=2,save=FULL)
for j in jobs:
    k,a=j.split(':')
    r=g.js('''async([k,a])=>{const v=__save(),W=ms=>new Promise(r=>setTimeout(r,ms));const [hero,skin]=k==='s'?['kohaku','amaterasu']:['ren','lavaobsidian'];v.own[hero]=1;v.lvl[hero]=20;v.sel=hero;v.skins[skin]=1;v.skin[hero]=skin;
      if(k==='s')__start(+a,false);else __duel(1,a,true);const t0=performance.now();await W(200);for(let i=0;i<120&&__ev("WARM.on");i++)await W(50);const wt=performance.now()-t0;
      const p=__pl(),G=__G;if(k==='s'){for(let i=0;i<200;i++){p.inv=9;__K.KeyD=1;await W(20);if(G.zi>=0)break}__K.KeyD=0;await W(1500);for(const s of['s1','s2','s3','s4']){p[s]=0;__IN[s]=1;await W(900)}p.ki=100;__IN.ult=1;await W(4500)}else{const e=__EN.find(x=>x.duel);p.inv=99;for(const s of['BASIC','SKILL_1','SKILL_2','SKILL_3','SKILL_4','ULTIMATE']){e.D.st='IDLE';p.hp=p.maxhp;p.inv=9;try{__dSt(e,s)}catch(x){}await W(1500)}}
      if(window.gc)gc();await W(300);if(window.gc)gc();const m=__mem();let sil=__ev("[SLC.size,SLA]"),st=__ev("[STP.size,STA]");let dec=0,L=[];for(const i of __imgs)if(i.__w||i.__bm){}return{wt:Math.round(wt),m,sil,st,bms:__ev("[...BMS].reduce((s,i)=>s+i.naturalWidth*i.naturalHeight*4/1048576,0)")}}''',[k,a])
    m=r['m'];print('==',j,'siap',r['wt'],'ms | kanvas',m['kanvasMB'],'MB',m['kanvasN'],'| bitmap',round(r['bms']),'MB | siluet',r['sil'],'| cap',r['st'],flush=True)
    for b in m['big'][:9]:print('    ',b[0],'MB',b[1],b[2].split(' < ')[0][:70],'<',(b[2].split(' < ')+['',''])[1][:60])
print(g.E[:4]);g.end()
