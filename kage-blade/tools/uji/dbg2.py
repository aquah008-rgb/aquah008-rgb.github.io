import sys
from glib import *
M=sys.argv[1];g=G(save=FULL,init='try{localStorage.setItem("kb_gfx2","%s")}catch(e){}'%M);g.js('window.__noloop=1')
if M=='3d':
    for i in range(40):
        if g.js('()=>!!(window.__K3&&(__K3.ok||__K3.fail))'):break
        g.pg.wait_for_timeout(500)
for k in range(int(sys.argv[2])):
    r=g.js('o=>__play(o)',{'duel':[0,'oni'],'hero':'ren','skin':'','lv':20,'god':1,'maxT':45,'r':300,'ki':1,'sk':.03})
    if r['err']:
        print(k,r['err'][:1]);print(g.js('''()=>{const f=o=>{const a={};for(const k in o){const v=o[k];if(v===null||typeof v==='number'||typeof v==='boolean'||typeof v==='string')a[k]=typeof v==='number'?+v.toFixed(3):v}return a};const e=__EN[0];return JSON.stringify({G:f(__G),duel:f(__G.duel),p:f(__pl()),e:f(e),D:e&&f(e.D),fx:__G.fx.slice(0,8).map(f)})}'''));break
    else:print(k,'ok',r['t'],r['mode'],end=' ',flush=True)
g.end()
