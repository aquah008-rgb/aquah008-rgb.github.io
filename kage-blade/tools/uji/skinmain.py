# satu hero + skin di semua tingkat kualitas, cerita, bertahan, duel: python3 skinmain.py kagami danauperak
import sys,time
from glib import *
h,k=sys.argv[1],sys.argv[2];g=G(save={**FULL,'own':{x:1 for x in HER},'skins':{k:1}});g.js('window.__noloop=1');T=time.time();n=0
J=[({'s':s},q) for s,q in((0,0),(9,1),(24,2),(49,3),(59,1),(106,0))]+[({'s':12,'surv':1,'wave':6},q) for q in(0,3)]+[({'duel':[i%4,b]},i%4) for i,b in enumerate(['oni','tengu','mukuro','kurozane','hanzaki','tsuchi','shogun','orochi','kuroma','jenderal'])]
for o,q in J:
    g.js('q=>__ev("qSet("+q+")")',q);r=g.js('o=>__play(o)',{**o,'hero':h,'skin':k,'lv':20,'god':1,'maxT':70,'r':6,'ki':1,'sk':.05})
    bad=r['err'] or r['bad'];n+=bool(bad);print(('!! ' if bad else 'ok ')+f"{o} kualitas {q} {r['t']}s {r['mode']} | upd {r['u']}ms maks {r['uMax']} | gbr {r['rA']}ms maks {r['rMax']}",r['err'][:3] or '',r['bad'][:4] or '',flush=True)
print('GAGAL',n,'E',g.E[:6],g.js('__errs.slice(0,5)'),round(time.time()-T),'s');g.end()
