import sys;sys.path.insert(0,'/home/claude/audit/t')
from glib import *
from PIL import Image
HS=[a.split(':') for a in sys.argv[2:]];g=G(w=int(__import__('os').environ.get('W','960')),h=int(__import__('os').environ.get('H','540')),dpr=1.5,save={**FULL,'own':{h:1 for h in HER},'lvl':{h:20 for h in HER},'skins':{k:1 for _,k in HS}});g.js('window.__noloop=1');S=[]
for i,(h,k) in enumerate(HS):
    g.js('async([h,k])=>{for(let i=0;i<300;i++)__save().seen[i]=1;__save().sel=h;__ev("save.skin[save.sel]="+JSON.stringify(k));__start(3,false);await __imgs1()}',[h,k]);g.pg.wait_for_timeout(900)
    g.js('()=>{for(let k=0;k<30;k++)__update(1/60);__pl().state="idle";__X.render(1/60)}');g.pg.wait_for_timeout(200)
    g.js('()=>{__ev("startUlt()");for(let k=0;k<22;k++)__update(1/60);__X.render(1/60)}');g.pg.wait_for_timeout(450);g.js('()=>__X.render(1/60)');g.pg.screenshot(path='/tmp/_u.png');S.append(Image.open('/tmp/_u.png').convert('RGB').resize((640,round(640*g.pg.viewport_size['height']/g.pg.viewport_size['width']))))
W=Image.new('RGB',(3*644,((len(S)+2)//3)*364))
for i,s in enumerate(S):W.paste(s,((i%3)*644,(i//3)*364))
W.save(sys.argv[1]);print(W.size,g.E[:3],g.js('__errs.slice(0,3)'));g.end()
