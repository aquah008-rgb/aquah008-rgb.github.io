# ulangi satu level beberapa kali: python3 ulang.py folder level(1..) hero skin n
import sys
import glib
from glib import *
glib.serve.__defaults__=(sys.argv[1],);s=int(sys.argv[2])-1;h,k,n=sys.argv[3],sys.argv[4].replace('-',''),int(sys.argv[5]);g=G(save=FULL);g.js('window.__noloop=1')
for i in range(n):
    r=g.js('o=>__play(o)',{'s':s,'hero':h,'skin':k,'lv':min(30,3+s//2) if s<50 else 30+3*(s//10-4),'god':False,'maxT':480,'r':20,'ki':1})
    e=g.js('()=>__EN.filter(e=>!e.dead).map(e=>[e.type,Math.round(e.x),Math.round(e.y),e.state,Math.round(e.hp),Math.round(e.maxhp),e.duel?e.D.st:""])')
    print(r['t'],r['mode'],r['won'],f"zona {r['zi']+1}/{r['zones']}",'rev',r['rev'],'fx',r['fx'],r['err'][:2],r['bad'][:3],e if r['mode']=='play' else '',flush=True)
print(g.E[:3],g.js('__errs.slice(0,3)'));g.end()
