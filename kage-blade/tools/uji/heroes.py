# semua ninja x skin di mode Bertahan (dan duel), semua jurus dipakai, catat galat + gambar efek yang dibaca
import sys,time,json
from glib import *
st,n=int(sys.argv[1]),int(sys.argv[2]);Q=int(sys.argv[3]) if len(sys.argv)>3 else -1
L=[(h,k) for h in HER for k in SK[h]][st::n];T=time.time()
g=G(save=FULL);g.js('window.__noloop=1');U={}
for i,(h,k) in enumerate(L):
    g.js('q=>{window.__ku={};__ev("qSet("+q+")")}',Q if Q>=0 else i%4)
    r=g.js('o=>__play(o)',{'s':(i*7)%50,'hero':h,'skin':k,'lv':20,'god':1,'maxT':75,'r':6,'ki':1,'sk':.05,'surv':1,'wave':1+i%9})
    bad=r['err'] or r['bad']
    U.setdefault(h,set()).update(g.js('Object.keys(window.__ku||{})'))
    print(('!! ' if bad else 'ok ')+f"{h}/{k or '-'} {r['t']}s {r['mode']} gel {r['wave']} | PT {r['pt']} PR {r['pr']} fx {r['fx']} en {r['en']} | upd {r['u']}ms maks {r['uMax']} | gbr {r['rA']}ms maks {r['rMax']}",r['err'][:3] if r['err'] else '',r['bad'][:4] if r['bad'] else '',flush=True)
# mati di Bertahan -> layar hasil
r=g.js('o=>__play(o)',{'s':3,'hero':'aria','skin':'','lv':1,'maxT':300,'r':30,'surv':1,'wave':9,'giveUp':1});print('mati bertahan',r['mode'],r['wave'],r['err'][:2])
json.dump({h:sorted(v) for h,v in U.items()},open(f'/tmp/ku{st}.json','w'))
print('E',g.E[:6],g.js('__errs.slice(0,5)'),round(time.time()-T),'s');g.end()
