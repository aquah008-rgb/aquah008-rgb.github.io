# kekuatan ninja di duel (gambar bos dimuat dulu supaya hasilnya sama seperti di HP)
# python3 rata.py <folder> <tingkat> <N> <hero,..|semua> <bos,..|semua> '<NRK json atau {}>' [keluaran.json]
import sys,json
import glib
from glib import *
glib.serve.__defaults__=(sys.argv[1],);js=open(__file__.replace('rata.py','strict_bot.js')).read();ti=int(sys.argv[2]);N=int(sys.argv[3]);base=json.loads(sys.argv[6]);BB=['oni','tengu','mukuro','kurozane','hanzaki','tsuchi','shogun','orochi','kuroma','jenderal']
H=HER if sys.argv[4]=='semua' else sys.argv[4].split(',');B=BB if sys.argv[5]=='semua' else sys.argv[5].split(',');O={}
g=G(w=800,h=360,save={**FULL,'own':{h:1 for h in HER},'gift0':1,'gift1':1});g.js('window.__noloop=1');g.pg.wait_for_timeout(1500)
for b in BB:g.js('b=>{__duel(3,b,true);for(let i=0;i<30;i++)__update(.016);__X.render(1/60)}',b);g.pg.wait_for_timeout(350)
g.pg.wait_for_timeout(2500)
if base:g.js('c=>{__ev("(()=>{const q="+c+";for(const h in q)NRK[h]=q[h]})()")}',json.dumps(base))
for h in H:
    O[h]={}
    for m in(0,1):
        R={b:g.js(js,[ti,{0:3,1:8,2:14,3:20}[ti],b,h,N,m,'']) for b in B};al=[x for b in B for x in R[b]];O[h][m]={b:[sum(x[0] for x in R[b]),N] for b in B}
        print(f"{h:7} m{m} {100*sum(x[0] for x in al)/len(al):3.0f}% {sum(x[1] for x in al)/len(al):3.0f}s |",' '.join(f"{b[:5]} {100*O[h][m][b][0]//N}%" for b in B),flush=True)
    if len(sys.argv)>7:json.dump(O,open(sys.argv[7],'w'))
print('E',g.E[:3],g.js('__errs.slice(0,3)'));g.end()
