# daftar semua berkas gambar yang benar-benar dipakai game
import re,json,os
from glib import *
src=open('ui.py').read();i=src.index('SCR=[');j=src.index('\ntot=0');exec(src[i:j])
g=G(w=800,h=360,save={**FULL,'own':{h:1 for h in HER},'kris':9999,'lvl':{h:30 for h in HER}});U={}
def rq(r):
    m=re.search(r'127\.0\.0\.1:\d+/(assets/[^?]+)(\?.*)?$',r.url)
    if m:U.setdefault(m[1],set()).add(m[2] or '')
g.pg.on('request',rq)
g.js('()=>performance.getEntriesByType("resource").map(e=>e.name)')
for n in g.js('()=>performance.getEntriesByType("resource").map(e=>e.name)'):
    m=re.search(r'127\.0\.0\.1:\d+/(assets/[^?]+)(\?.*)?$',n)
    if m:U.setdefault(m[1],set()).add(m[2] or '')
print('awal',len(U))
g.js('()=>__ev("IMQ.slice().forEach(imGo);for(const k in SPI)imGo(SPI[k]);0")');g.pg.wait_for_timeout(3500);print('antrean',len(U))
for nm,c in SCR:
    try:g.js('c=>__ev(c+";0")',c)
    except Exception as e:print(nm,str(e)[:120])
    g.pg.wait_for_timeout(180)
for h in HER:
    for k in SK[h]:
        g.js('c=>__ev(c+";0")',f"save.skins=save.skins||{{}};{'save.skins.'+k+'=1;' if k else ''}save.skin.{h}={json.dumps(k) if k else 'null'};save.sel='{h}';dlg('skins',false);menuScr();skinScr('skin');shopFoc.ninja='{h}';shopScr('ninja');shopScr('skin');dlg('shop',false);PKR.id='{h}';PKR.k={json.dumps(k)};PKR.step=2;dlg('pick');pickDraw()")
        g.pg.wait_for_timeout(120)
g.js('c=>__ev(c+";0")',"dlg('pick',false);dlg('skins',false)")
for b in ['oni','tengu','mukuro','kurozane','hanzaki','tsuchi','shogun','orochi','kuroma','jenderal']:
    g.js('c=>__ev(c+";0")',f"menuScr();startDuel(3,'{b}',true)");g.pg.wait_for_timeout(700)
for s in range(50):
    g.js('c=>__ev(c+";0")',f"menuScr();startStage({s})");g.pg.wait_for_timeout(160)
g.js('c=>__ev(c+";0")',"menuScr();stagesScr()")
g.pg.wait_for_timeout(1500)
allf=set(os.path.join(d,f).replace('/home/claude/kageblade/','') for d,_,fs in os.walk('/home/claude/kageblade/assets') for f in fs)
used=set(U);print('dipakai',len(used),'dari',len(allf),'tidak ada',sorted(used-allf)[:10]);print('ukuran pakai',sum(os.path.getsize('/home/claude/kageblade/'+f) for f in used&allf)/1e6)
un=sorted(allf-used);print('tidak terpakai',len(un),sum(os.path.getsize('/home/claude/kageblade/'+f) for f in un)/1e6);print(' '.join(un))
print('banyak query',[(k,v) for k,v in U.items() if len(v)>1][:8]);json.dump({k:sorted(v) for k,v in U.items()},open('/home/claude/audit/used.json','w'))
print(g.E[:5]);g.end()
