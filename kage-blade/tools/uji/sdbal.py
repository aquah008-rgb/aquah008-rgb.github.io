# imbang duel cerita: python3 sdbal.py 59,69,... [N] [hero]
import sys,re
from glib import *
src=open('/home/claude/work/jd5.py',encoding='utf8').read()
i=src.index('r=await pg.evaluate("""([tier,lv,bid])=>{')+len('r=await pg.evaluate("""');j=src.index('return res}""",[tier,lv,bid])')+len('return res}')
js=src[i:j];N=int(sys.argv[2]) if len(sys.argv)>2 else 12;h=sys.argv[3] if len(sys.argv)>3 else 'ren'
assert js.count('__duel(tier,bid,true)')==1;js=js.replace('__duel(tier,bid,true)','__sd(tier)').replace('n<24','n<'+str(N)).replace('save.lvl.ren=lv',f"save.lvl.{h}=lv;save.sel='{h}';save.sk={{{h}:[0,3,3,3,3]}}")
g=G(save={**FULL,'stars':[3]*300,'own':{x:1 for x in HER}});g.js('window.__noloop=1')
g.js('''()=>{window.__sd=s=>{__start(s,false);const G=__G,p=__pl(),z=G.zones[G.zones.length-1];G.zi=G.zones.length-1;G.lock=true;p.x=z.x+330;G.cam=p.x-420;G.wave=1;__ev('{const q=sdX('+s+');storyDuel(q.bid,q.T)}')}}''')
for s in [int(x) for x in sys.argv[1].split(',')]:
    bid=g.js("s=>__ev('sdX('+s+').bid')",s);g.js("async s=>{__sd(s);await __imgs1()}",s);g.pg.wait_for_timeout(500)
    r=g.js('a=>('+js+')(a)',[s,30+3*(s//10-4),bid])
    print('Lv',s+1,bid,'menang',sum(x[0]=='M' for x in r),'/',len(r),'nyawa sisa',round(sum(int(x.split(' ')[1].split('/')[0]) for x in r)/len(r)),'waktu',round(sum(int(x[1:].split('s')[0]) for x in r)/len(r)),r[:4],flush=True)
print(g.E[:4],g.js('__errs.slice(0,4)'));g.end()
