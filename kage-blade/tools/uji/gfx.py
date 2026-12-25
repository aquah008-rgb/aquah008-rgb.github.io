# mode grafis 3D dan Vektor: cari galat
import sys,time
from glib import *
M=sys.argv[1];T=time.time()
g=G(save=FULL,init='try{localStorage.setItem("kb_gfx2","%s")}catch(e){}'%M);g.js('window.__noloop=1')
if M=='3d':
    for i in range(40):
        if g.js('()=>!!(window.__K3&&(__K3.ok||__K3.fail))'):break
        g.pg.wait_for_timeout(500)
    print('K3',g.js('()=>({ok:!!__K3.ok,fail:__K3.fail&&String(__K3.fail)})'))
J=[{'s':0,'hero':'ren'},{'s':9,'hero':'aria','skin':'anginperak'},{'s':19,'hero':'kohaku'},{'s':24,'hero':'kasumi'},{'s':39,'hero':'hayate'},{'s':49,'hero':'kage'}]+[{'duel':[i%4,b],'hero':HER[(i*3)%12]} for i,b in enumerate(['oni','tengu','mukuro','kurozane','hanzaki','tsuchi','shogun','orochi','kuroma','jenderal'])]
for o in J:
    r=g.js('o=>__play(o)',{**o,'skin':o.get('skin',''),'lv':20,'god':1,'maxT':45,'r':10,'ki':1,'sk':.03})
    bad=r['err'] or r['bad'];print(('!! ' if bad else 'ok ')+M,o.get('duel') or 'Lv%d'%(o['s']+1),o['hero'],r['t'],r['mode'],f"gbr {r['rA']}ms maks {r['rMax']}",r['err'][:2],r['bad'][:4],flush=True)
g.js('()=>__X.render(1/60)');g.pg.screenshot(path=f'/tmp/gfx_{M}.png')
print('E',g.E[:5],g.js('__errs.slice(0,4)'),round(time.time()-T),'s');g.end()
