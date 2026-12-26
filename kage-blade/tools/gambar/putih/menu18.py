import sys;sys.path.insert(0,'/home/claude/audit/t')
from glib import *
from PIL import Image
K={'kage':['mahkotagerhana','tanabata'],'daiki':['gunungsuci','merahputih'],'gin':['rajaiblis','labu'],'ren':['lavaobsidian','barongsai'],'hayate':['prismaperak','seribubulan'],'yuki':['saljunatal'],'hana':['kembangapi'],'taro':['kongogolem'],'kasumi':['klonbayangan','hatisakura'],'rai':['tempaguntur'],'kohaku':['musimsemi'],'aria':['lebaran']}
g=G(w=844,h=390,dpr=1.5,touch=True,save={**FULL,'own':{h:1 for h in HER},'lvl':{h:20 for h in HER},'skins':{k:1 for v in K.values() for k in v}});S=[]
def sh():
    g.pg.wait_for_timeout(420);g.pg.screenshot(path='/tmp/_m.png');S.append(Image.open('/tmp/_m.png').convert('RGB').resize((640,296),Image.LANCZOS))
A=sys.argv[2]
if A=='pilih':
    for h in K:
        for k in K[h]:g.js('([h,k])=>{__ev("menuScr();save.sel="+JSON.stringify(h)+";pickScr({btn:\'PAKAI\'});PKR.id="+JSON.stringify(h)+";PKR.k="+JSON.stringify(k)+";PKR.step=2;pickDraw()")}',[h,k]);sh()
else:
    for c in ["menuScr();shopScr('skin')"]+["shopFoc.skin='%s';shopScr('skin')"%h for h in('kage','daiki','taro','rai','kasumi','hayate','gin')]+["$('shopBody').scrollTop=600","shopScr('event')","dlg('shop',false);skinScr('skin')","dlg('skins',false);eventScr()","dlg('event',false);heroesScr()","menuScr()"]:
        try:g.js('c=>{__ev(c)}',c)
        except Exception as e:print(c,str(e)[:160])
        sh()
c=3;W=Image.new('RGB',(c*644,((len(S)+c-1)//c)*300))
for i,s in enumerate(S):W.paste(s,((i%c)*644,(i//c)*300))
W.save(sys.argv[1]);print(W.size,g.E[:3],g.js('__errs.slice(0,3)'));g.end()
