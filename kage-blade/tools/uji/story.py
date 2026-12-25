import sys,random,time
from glib import *
a,b,st=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]) if len(sys.argv)>3 else 1
random.seed(a*7+st);g=G(save=FULL);g.js('window.__noloop=1');T=time.time()
Q=int(sys.argv[4]) if len(sys.argv)>4 else -1
for s in range(a,b,st):
    h=HER[(s*5+st)%12];k=SK[h][(s//12+s)%len(SK[h])]
    g.js('q=>__ev("qSet("+q+")")',Q if Q>=0 else s%4)
    r=g.js('o=>__play(o)',{'s':s,'hero':h,'skin':k,'lv':min(30,3+s//2) if s<50 else 30+3*(s//10-4),'god':s%3!=0,'maxT':300,'r':int(__import__('os').environ.get('R','10')),'ki':1})
    bad=r['err'] or r['bad'] or r['mode']!='result'
    print(('!! ' if bad else 'ok ')+f"Lv{s+1} {h}/{k or '-'} {r['t']}s {r['mode']} menang={r['won']} zona {r['zi']+1}/{r['zones']} rev={r['rev']} | PT {r['pt']} PR {r['pr']} fx {r['fx']} en {r['en']} | upd {r['u']}ms maks {r['uMax']} | gbr {r['rA']}ms maks {r['rMax']}",r['err'][:3] if r['err'] else '',r['bad'][:4] if r['bad'] else '',flush=True)
print('mem',{k:v for k,v in g.js('__mem()').items() if k!='big'});print('E',g.E[:6],g.js('__errs.slice(0,5)'),round(time.time()-T),'s');g.end()
