# dari mana kerusakan dan pemulihan tiap ninja di duel: python3 sumber.py <folder> <tingkat> <N> <mode> <hero,..> <bos,..>
import sys,json
import glib
from glib import *
d,ti,N,mode=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);glib.serve.__defaults__=(d,)
js=open(__file__.replace('sumber.py','strict_bot.js')).read()
g=G(w=800,h=360,save={**FULL,'own':{h:1 for h in HER},'gift0':1,'gift1':1});g.js('window.__noloop=1');g.pg.wait_for_timeout(1500)
import os
if os.environ.get('NRK'):g.js('c=>{__ev("(()=>{const q="+c+";for(const h in q)NRK[h]=Object.assign(NRK[h]||{},q[h])})()")}',os.environ['NRK'])
g.js('''()=>__ev(`(()=>{const a=hurtEnemy,b=hurtPlayer,u=update;window.__S={};window.__R={t:0,n:0,heal:0};
 hurtEnemy=function(e,dmg,kx,ky,o){const h=e.hp,r=a(e,dmg,kx,ky,o),q=Math.max(0,h-Math.max(0,e.hp));if(e.duel&&q>0){const p=pl,uf=G.fx.find(f=>f.k==='ult'),k=uf?'ULT':o&&o.dot?'dot':p.state==='skill'&&p.sk?p.sk.k:p.state==='attack'?(p.strike&&p.strike.chg?'charge':'pukulan'):p.state==='plunge'?'terjun':'lain('+p.state+')';const c=__S[k]=__S[k]||[0,0];c[0]+=q/e.maxhp;c[1]++}return r};
 hurtPlayer=function(d,x,k){const h=pl.hp;b(d,x,k);if(pl.hp<h){__R.t+=(h-pl.hp)/pl.maxhp;__R.n++}};
 let lh=null,lp=null;update=function(dt){const h0=pl?pl.hp:0,p0=pl;const t0=__R.t;u(dt);if(pl&&p0===pl){const loss=(__R.t-t0)*pl.maxhp,d=pl.hp-(h0-loss);if(d>.5)__R.heal+=d/pl.maxhp}}})()`)''')
for h in sys.argv[5].split(','):
    for b in sys.argv[6].split(','):
        g.js('()=>{for(const k in __S)delete __S[k];__R.t=0;__R.n=0;__R.heal=0}')
        r=g.js(js,[ti,{0:3,1:8,2:14,3:20}[ti],b,h,N,mode,'']);S=g.js('()=>({s:__S,r:__R})');T=sum(x[1] for x in r)
        L=sorted(S['s'].items(),key=lambda x:-x[1][0]);print(f"{h:7}{b:9} menang {sum(x[0] for x in r)}/{N} {T/N:4.0f}s | kena {S['r']['n']/N:.1f}x = {100*S['r']['t']/N:.0f}% HP, pulih {100*S['r']['heal']/N:.0f}% |",', '.join(f"{k} {100*v[0]/N:.0f}% ({v[1]/N:.0f}x)" for k,v in L[:9]),flush=True)
print('E',g.E[:4],g.js('__errs.slice(0,4)'));g.end()
