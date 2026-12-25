import sys,time
from glib import *
T=int(sys.argv[1]) if len(sys.argv)>1 else 6
g=G(w=800,h=360,dpr=2,save={'gift0':1,'gift1':1},wait=False)
cd=g.cx.new_cdp_session(g.pg);cd.send('Network.enable');req={};
cd.on('Network.requestWillBeSent',lambda e:req.__setitem__(e['requestId'],[e['request']['url'].split('/assets/')[-1],0,e.get('type')]))
cd.on('Network.loadingFinished',lambda e:req.get(e['requestId'],[0,0,0]).__setitem__(1,e.get('encodedDataLength',0)))
cd.send('Emulation.setCPUThrottlingRate',{'rate':T});t=time.time();g.pg.reload(wait_until='commit')
g.pg.wait_for_function('window.__SPR&&window.__SPR()',timeout=120000);print('siap main',round(time.time()-t,1),'s');g.pg.wait_for_timeout(6000)
import collections;C=collections.Counter();N=collections.Counter()
for u,b,ty in req.values():k=u.split('/')[0] if '/' in u and not u.startswith('http') else u[:40];C[k]+=b;N[k]+=1
for k,v in C.most_common(20):print(k,N[k],round(v/1048576,2),'MB')
print('total',round(sum(C.values())/1048576,1),'MB',sum(N.values()),'berkas');print(g.E[:4]);print({k:v for k,v in g.js('__mem()').items()});g.end()
