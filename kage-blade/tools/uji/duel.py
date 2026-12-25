import sys,random,time
from glib import *
a,st=int(sys.argv[1]),int(sys.argv[2]);B=['oni','tengu','mukuro','kurozane','hanzaki','tsuchi','shogun','orochi','kuroma','jenderal']
g=G(save=FULL);g.js('window.__noloop=1');T=time.time();n=0
for i in range(a,40,st):
    b=B[i%10];ti=(i//10+i%10)%4;h=HER[(i*5+i//10)%12];k=SK[h][(i//3)%len(SK[h])];g.js('q=>__ev("qSet("+q+")")',i%4)
    r=g.js('o=>__play(o)',{'duel':[ti,b],'hero':h,'skin':k,'lv':[3,8,14,20][ti],'god':i%2,'maxT':200,'r':8,'sk':.02,'giveUp':i%4==0})
    bad=r['err'] or r['bad'] or r['mode'] not in('result','play') or (r['mode']=='play' and not i%2==0 and r['t']<199)
    print(('!! ' if bad else 'ok ')+f"{b} t{ti} {h}/{k or '-'} {r['t']}s {r['mode']} menang={r['won']} rev={r['rev']} | PT {r['pt']} fx {r['fx']} | upd {r['u']}ms maks {r['uMax']} | gbr {r['rA']}ms maks {r['rMax']}",r['err'][:3] or '',r['bad'][:4] or '',flush=True)
print('E',g.E[:6],g.js('__errs.slice(0,5)'),round(time.time()-T),'s');g.end()
