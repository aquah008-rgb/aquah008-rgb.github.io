# bot ketat di duel: python3 strict.py <folder> <tingkat 0-3> <N> <mode 0=jurus 1-2, 1=semua jurus> <hero,..|semua> <bos,..|semua> [keluaran.json]
import sys,json,time
import glib
from glib import *
d,ti,N,mode=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);glib.serve.__defaults__=(d,)
H=HER if sys.argv[5]=='semua' else sys.argv[5].split(',');BB=['oni','tengu','mukuro','kurozane','hanzaki','tsuchi','shogun','orochi','kuroma','jenderal'];B=BB if sys.argv[6]=='semua' else sys.argv[6].split(',')
LV={0:3,1:8,2:14,3:20}[ti];js=open(__file__.replace('strict.py','strict_bot.js')).read();T=time.time()
g=G(w=800,h=360,save={**FULL,'own':{h:1 for h in HER},'gift0':1,'gift1':1});g.js('window.__noloop=1');g.pg.wait_for_timeout(1500);O={}
import os
if os.environ.get('NRK'):g.js('c=>{__ev("(()=>{const q="+c+";for(const h in q)NRK[h]=Object.assign(NRK[h]||{},q[h])})()")}',os.environ['NRK'])
for h in H:
    O[h]={}
    for b in B:
        r=g.js(js,[ti,LV,b,h,N,mode,'']);O[h][b]=r
    w={b:sum(x[0] for x in O[h][b]) for b in B};al=[x for b in B for x in O[h][b]];kl=[x for x in al if not x[0]];mn=[x for x in al if x[0]]
    print(f"{h:8} menang {sum(w.values()):3}/{len(al)} = {100*sum(w.values())/len(al):3.0f}% | sisa HP saat menang {sum(x[2] for x in mn)/max(1,len(mn)):3.0f}% | sisa HP bos saat kalah {sum(x[3] for x in kl)/max(1,len(kl)):3.0f}% | lama {sum(x[1] for x in al)/len(al):3.0f}s |",' '.join(f'{b[:4]}{w[b]}' for b in B),flush=True)
print('E',g.E[:4],g.js('__errs.slice(0,4)'),round(time.time()-T),'s');g.end()
if len(sys.argv)>7:json.dump(O,open(sys.argv[7],'w'))
