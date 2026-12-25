# kebocoran memori: jumlah kanvas per pembuat sesudah banyak level
import collections,re
from glib import *
g=G(save=FULL);g.js('window.__noloop=1')
def rep(t):
    r=g.js('()=>{if(window.gc)gc();const o={};for(const[r,s]of __cv.refs){const c=r.deref();if(!c)continue;const m=(s.match(/at (?!stamp|Object|Array|new |window)([A-Za-z0-9_.$]+) /)||[0,"?"])[1];o[m]=o[m]||[0,0];o[m][0]++;o[m][1]+=c.width*c.height*4/1048576}return o}')
    L=sorted(r.items(),key=lambda x:-x[1][1]);print(t,'total',sum(v[0] for v in r.values()),round(sum(v[1] for v in r.values())),'MB |',[(k,v[0],round(v[1],1)) for k,v in L[:12]],'heap',g.js('()=>Math.round(performance.memory.usedJSHeapSize/1048576)'),flush=True)
rep('awal')
J=[('kagami','danauperak',i*7) for i in range(3)]+[('ren','lavaobsidian',i) for i in range(4)]+[('aria','',5),('kohaku','amaterasu',9),('kasumi','klonbayangan',14),('hayate','',19),('gin','rajaiblis',24),('kage','',29),('yuki','',39),('rai','',49)]
for h,k,s in J:
    g.js('o=>__play(o)',{'s':s,'hero':h,'skin':k,'lv':25,'god':1,'maxT':60,'r':30,'ki':1});g.pg.wait_for_timeout(300);rep(f'{h} Lv{s+1}')
for b in ['oni','kuroma','orochi','jenderal','shogun','tsuchi']:
    g.js('o=>__play(o)',{'duel':[1,b],'hero':'ren','skin':'lavaobsidian','lv':20,'god':1,'maxT':40,'r':30,'ki':1});g.pg.wait_for_timeout(300);rep('duel '+b)
print(g.E[:3]);g.end()
