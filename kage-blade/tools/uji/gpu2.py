# biaya gambar sesungguhnya (termasuk kerja kartu grafis) + fungsi mana yang paling berat, diukur dengan mematikan satu per satu
import sys,re
import glib
from glib import *
if '--old' in sys.argv:glib.serve.__defaults__=('/tmp/ag_old',);sys.argv.remove('--old')
S=open(glib.serve.__defaults__[0]+'/index.html',encoding='utf8').read()
fn=[f for f in sorted(set(re.findall(r'^function ([A-Za-z0-9_]+)\(',S,re.M))) if re.match(r'(draw|glow|ambient|duelOverlay|duelHUD|sgOverlay|animeCutIn|skillBanner|iceShell|ENOVL|slicedDraw|sakuraMandala|k3flush|mark$|zline|sunHalo|kmHorse|khHorse|pmDraw|[a-z]{1,3}(Body|Front|Back|Draw|Over|Low|Ground))',f) and f not in('drawHUD0',)]+['hal','glow','glowImg','spPaint','rgDraw','rgSil','stamp']
LQ=int(sys.argv.pop(1));g=G(save=FULL);g.js('window.__noloop=1;window.__LQ='+str(LQ))
g.js('''()=>{const c=document.createElement('canvas');c.width=c.height=4;const x=c.getContext('2d',{willReadFrequently:true}),cv=document.getElementById('cv');window.__sync=()=>{x.drawImage(cv,0,0,4,4);return x.getImageData(0,0,1,1).data[0]};window.__cost=n=>{__sync();const t=performance.now();for(let i=0;i<n;i++)__X.render(1/60);__sync();return(performance.now()-t)/n};
 window.__abl=(F,n)=>{__cost(n);__cost(n);const base=Math.min(__cost(n),__cost(n)),o=[];for(const f of F){let c;try{__ev(`window.__of=${f};${f}=()=>{}`);c=Math.min(__cost(n),__cost(n))}catch(e){c=base}finally{__ev(`${f}=window.__of`)}o.push([f,+(base-c).toFixed(1)])}o.sort((a,b)=>b[1]-a[1]);return{base:+base.toFixed(1),top:o.slice(0,9)}}}''')
for a in sys.argv[1:]:
    q=a.split('/')+['','','','']
    if q[0]=='duel':
        r=g.js('''async([F,bid,st])=>{const v=__save();v.sel='ren';v.lvl.ren=15;__ev("qSet(__LQ)");__duel(3,bid,true);await __imgs1();const G=__G,p=__pl();const S=[];let best=[0];for(let i=0;i<150;i++)__update(1/60);const e=__EN.find(x=>x.duel);for(const s of ['BASIC','HOLD','DASH','SKILL_1','SKILL_2','SKILL_3','SKILL_4','SKILL_5','ULTIMATE']){e.D.st='IDLE';e.D.seq=[];e.D.ph=3;e.hp=e.maxhp*.5;try{__dSt(e,s)}catch(x){continue}if(e.D.st!==s)continue;let m=0;for(let i=0;i<280&&e.D.st===s;i++){p.hp=p.maxhp;p.inv=9;__update(1/60);if(i%14===7){const c=__cost(1);if(c>m)m=c;if(c>best[0]&&!best.stop){best=[c,s,i]}}if(i%30===0)await new Promise(r=>setTimeout(r,0))}S.push(s+' '+m.toFixed(0))}
          // ulangi keadaan terberat lalu matikan satu per satu
          e.D.st='IDLE';e.D.seq=[];try{__dSt(e,best[1])}catch(x){}for(let i=0;i<=best[2];i++){p.hp=p.maxhp;p.inv=9;__update(1/60)}const A=__abl(F,3);return{S,best,A}}''',[fn,q[1],0])
        print('== duel',q[1],r['S']);print('   terberat',r['best'],'dasar',r['A']['base'],r['A']['top'],flush=True);continue
    h,k,s=q[:3]
    r=g.js('''async([F,h,k,s])=>{__ev("qSet(__LQ)");const v=__save();v.own[h]=1;v.lvl[h]=20;v.sel=h;v.skins=v.skins||{};v.skin=v.skin||{};if(k)v.skins[k]=1;v.skin[h]=k||null;v.sk={[h]:[0,5,5,5,5]};const out={};let best=[0];
      const setup=()=>{__start(s,false);const G=__G,p=__pl();for(let i=0;i<20;i++)__update(1/60);G.zi=0;G.lock=true;G.zones[0].waves=[];G.wave=9;G.spq=[];p.x=G.zones[0].x+450;G.cam=p.x-420;__EN.length=0;for(let i=0;i<6;i++){const e=__spawn(['grunt','thrower','assassin','shield','archer'][i%5],p.x+90+i*45,false);e.hp=e.maxhp=1e6}p.ki=100;return p};
      setup();await __imgs1();const go=(p,nm)=>{if(nm==='tenaga'){__IN.atk=1;__IN.hold=1}else if(nm!=='lari'){p[nm]=0;__IN[nm]=1}else __K.KeyD=1};
      for(const nm of['lari','s1','s2','s3','s4','ult','tenaga']){const p=setup();go(p,nm);let m=0,sum=0,n=0;const D=nm==='ult'?300:nm==='lari'?50:120;for(let i=0;i<D;i++){p.hp=p.maxhp;__G.waveT=99;__update(1/60);if(i%10===5){const c=__cost(1);sum+=c;n++;if(c>m)m=c;if(c>best[0])best=[c,nm,i]}if(i%40===0)await new Promise(r=>setTimeout(r,0))}__IN.hold=0;__K.KeyD=0;out[nm]=[+(sum/n).toFixed(1),+m.toFixed(1)]}
      const p=setup();go(p,best[1]);for(let i=0;i<=best[2];i++){p.hp=p.maxhp;__G.waveT=99;__update(1/60)}const A=__abl(F,3);__IN.hold=0;__K.KeyD=0;return{out,best,A}}''',[fn,h,k,int(s or 23)])
    print('==',a,' '.join(f'{x} {y[0]}/{y[1]}' for x,y in r['out'].items()));print('   terberat',r['best'][1:],'dasar',r['A']['base'],r['A']['top'],flush=True)
print(g.E[:3]);g.end()
