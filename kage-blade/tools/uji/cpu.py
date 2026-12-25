# profil CPU gambar untuk satu ninja: fungsi paling lama
import sys,collections
from glib import *
h,k=(sys.argv[1].split('/')+[''])[:2];s=int(sys.argv[2])
g=G(save=FULL);cd=g.cx.new_cdp_session(g.pg);cd.send('Profiler.enable');g.js('window.__noloop=1');g.js('q=>__ev("qSet("+q+")")',int(sys.argv[3]) if len(sys.argv)>3 else 0)
cd.send('Profiler.setSamplingInterval',{'interval':200});cd.send('Profiler.start')
r=g.js('o=>__play(o)',{'s':s,'hero':h,'skin':k,'lv':10,'god':1,'maxT':60,'r':4,'ki':1})
p=cd.send('Profiler.stop')['profile'];print({x:r[x] for x in('t','u','uMax','rA','rMax','pt','fx')},r['err'][:2])
N={n['id']:n for n in p['nodes']};dt=p['timeDeltas'];T=collections.Counter()
par={}
for n in p['nodes']:
    for c in n.get('children',[]):par[c]=n['id']
own=collections.Counter()
for i,d in zip(p['samples'],dt):
    n=N[i];f=n['callFrame'];nm=f['functionName'] or '(anon)';T[nm]+=d
    # fungsi gim terdekat di atas fungsi asli
    j=i
    while j in N and (N[j]['callFrame']['url']=='' or not N[j]['callFrame']['functionName']) and j in par:j=par[j]
    own[N[j]['callFrame']['functionName']+':'+str(N[j]['callFrame']['lineNumber']+1)]+=d
tot=sum(dt)
print('sendiri:',[(a,round(b/1000)) for a,b in T.most_common(14)]);print('fungsi gim:',[(a,round(b/1000)) for a,b in own.most_common(22)],'total ms',round(tot/1000));print(g.E[:3]);g.end()
