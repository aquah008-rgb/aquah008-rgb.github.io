# berapa besar gambar (sesudah dibuka) yang dipakai dalam satu pertarungan
import sys
from glib import *
INIT='''(()=>{const D=CanvasRenderingContext2D.prototype,o=D.drawImage;window.__u=new Map();D.drawImage=function(i,...a){if(i&&i.naturalWidth){const k=i.src.split('/').slice(-2).join('/');let e=__u.get(k);if(!e)__u.set(k,e=[i.naturalWidth,i.naturalHeight,0]);e[2]++}return o.call(this,i,...a)};})()'''
for a in sys.argv[1:]:
    p=a.split(':');save={**FULL,'own':{h:1 for h in HER},'lvl':{h:30 for h in HER},'sel':p[2]}
    if len(p)>3:save['skins']={p[3]:1};save['skin']={p[2]:p[3]}
    g=G(w=800,h=360,dpr=2,save=save,init=INIT)
    g.js('()=>{__u.clear()}')
    if p[0]=='s':g.js('n=>__ev("menuScr();startStage("+n+");0")',int(p[1]))
    else:g.js('b=>__ev("menuScr();startDuel(3,\'"+b+"\',true);0")',p[1])
    g.pg.wait_for_timeout(3000)
    r=g.js('''()=>{__noloop=1;for(let i=0;i<3600;i++){if(__G.mode!=='play'){try{__ev('if(G.mode==="story")storyNext(true)')}catch(_){}}const p=__pl();if(p){p.hp=p.mhp;p.ki=100}__hold(i);__update(1/60);if(i%6===0)__X.render(1/60)}return[...__u].map(([k,v])=>[k,...v,v[0]*v[1]*4/1e6]).sort((a,b)=>b[4]-a[4])}''' if False else '''async()=>{const t0=performance.now();while(performance.now()-t0<20000){await new Promise(r=>setTimeout(r,60));const p=__pl();if(p){p.hp=p.mhp||p.hp;if(p.ki!==undefined)p.ki=100}try{const k=['KeyJ','KeyU','KeyI','KeyO','KeyL','KeyP','KeyK','KeyD','KeyA'][(Math.random()*9)|0];dispatchEvent(new KeyboardEvent('keydown',{code:k}));setTimeout(()=>dispatchEvent(new KeyboardEvent('keyup',{code:k})),120)}catch(_){}}return[...__u].map(([k,v])=>[k,...v,v[0]*v[1]*4/1e6]).sort((a,b)=>b[4]-a[4])}''')
    print(a,'jumlah',len(r),'total MB',round(sum(x[4] for x in r)));print('  ',[(x[0],x[1],x[2],x[3],round(x[4],1)) for x in r[:24]]);print(g.E[:3]);g.end()
