# tangkapan layar tampilan baru: python3 scr.py nama 'kode' [nama 'kode' ...]
import sys
from glib import *
w,h=int(__import__('os').environ.get('W','960')),int(__import__('os').environ.get('H','540'))
sv={**FULL,'own':{h:1 for h in HER},'lvl':{h:30 for h in HER},'stars':[3]*int(__import__('os').environ.get('ST','50'))}
ex=__import__('os').environ.get('SV');
if ex:sv.update(json.loads(ex))
g=G(w=w,h=h,save=sv)
A=sys.argv[1:]
for n,c in zip(A[::2],A[1::2]):
    try:g.js('c=>{__ev(c);return 0}',c)
    except Exception as e:print(n,str(e)[:300])
    g.pg.wait_for_timeout(int(__import__('os').environ.get('T','900')));g.pg.screenshot(path=f'/tmp/s_{n}.png')
print(g.E[:6],g.js('__errs.slice(0,5)'));g.end()
