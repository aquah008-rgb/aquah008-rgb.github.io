# lihat jurus Kagami: python3 kg.py <folder> <hero> <nama:ms,ms,...> ...   (nama: a1..a4 kombo, c1/c2 serangan tenaga, s1..s4, u, dash, trait)
import sys,os
import glib
from glib import *
d,hero=sys.argv[1],sys.argv[2];glib.serve.__defaults__=(d,)
skin=os.environ.get('SKIN','');lite=os.environ.get('LITE');bg=int(os.environ.get('BGS','3'));foe=os.environ.get('FOE','grunt,brute,grunt')
g=G(w=960,h=540,save={**FULL,'own':{hero:1},'lvl':{hero:20},'sel':hero,'skins':{skin:1} if skin else {},'skin':{hero:skin} if skin else {}})
g.js('n=>{window.__noloop=1;window.__tunggu=n}',int(os.environ.get('TUNGGU','20')))
SET='''async([hero,skin,bg,foe])=>{const v=__save();v.own[hero]=1;v.lvl[hero]=20;v.sel=hero;v.sk={[hero]:[0,3,3,3,3]};if(skin){v.skins[skin]=1;v.skin[hero]=skin}else v.skin[hero]=null;for(let i=0;i<300;i++)v.seen[i]=1;__start(bg,false);await __imgs1();const G=__G,p=__pl();G.zi=0;G.lock=true;G.zones[0].waves=[];G.wave=9;G.spq=[];p.x=G.zones[0].x+360;p.f=1;G.cam=p.x-330;__EN.length=0;
 foe.split(',').forEach((t,i)=>{const e=__spawn(t,p.x+170+i*120,0);});for(const e of __EN){e.drop=0;e.y=468;e.vy=0;e.ground=true;e.state='idle';e.cd=99;e.f=-1;e.hp=e.maxhp=e.lag=99999}
 for(let i=0;i<(window.__tunggu||20);i++){for(const e of __EN){e.cd=99;e.pat=null}__update(1/60)}for(const e of __EN){e.cd=99;e.pat=null}return[p.x,G.cam,__EN.map(e=>[e.type,Math.round(e.x),Math.round(e.y)])]}'''
STEP='''([n,hold])=>{const G=__G,p=__pl();for(let i=0;i<n;i++){p.hp=p.maxhp;G.waveT=99;for(const e of __EN){e.cd=99;if(e.pat&&!window.__hidup)e.pat=null}__IN.hold=hold;__update(1/60)}}'''
def shot(n):g.js('()=>{__X.render(1/60);return 0}');g.pg.screenshot(path=f'/tmp/kgx/{n}.png')
L=[]
for a in sys.argv[3:]:
    nm,ms=a.split(':');ms=[int(x) for x in ms.split(',')];r=g.js(SET,[hero,skin,bg,foe])
    if lite:g.js('n=>{__ev("perfTick=()=>{};LITE="+n)}',int(lite))
    hold=0;t=0
    if nm[0]=='s':g.js('w=>{const p=__pl();p.s1=p.s2=p.s3=p.s4=0;__ev("castSkill(__pl(),"+w+")")}',int(nm[1]))
    elif nm=='u':g.js('()=>{__pl().ki=100;__IN.ult=1}')
    elif nm=='dash':g.js('()=>{__IN.dash=1}')
    elif nm[0]=='a':g.js('i=>{const p=__pl();p.x+=60;p.ci=i;__ev("startStrike(__pl(),STRK["+i+"])")}',int(nm[1])-1)
    elif nm[0]=='c':g.js('i=>{const p=__pl();__ev("chargeRelease(__pl(),"+i+")")}',int(nm[1]))
    elif nm=='trait':g.js('()=>{const p=__pl();p.x=__EN[0].x-70;p.thits=3;__ev("startStrike(__pl(),STRK[0])")}')
    elif nm=='ward':g.js('()=>{const p=__pl();p.s3=0;__ev("castSkill(__pl(),3)")}')
    for m in ms:
        n=round((m-t)/1000*60);t=m;g.js(STEP,[n,hold])
        if nm=='ward' and m<700:g.js('()=>{__ev("hurtPlayer(10,__pl().x+60,100)")}')
        shot(f'{nm}_{m}');L.append(f'{nm}_{m}')
print('galat',g.E[:5],g.js('__errs.slice(0,4)'));g.end()
from PIL import Image,ImageDraw
im=[Image.open(f'/tmp/kgx/{n}.png').convert('RGB').resize((640,360)) for n in L];c=3;r=-(-len(im)//c);S=Image.new('RGB',(c*644,r*364))
for i,x in enumerate(im):ImageDraw.Draw(x).text((6,340),L[i],fill=(255,255,0));S.paste(x,((i%c)*644,(i//c)*364))
S.save('/tmp/kgx/lembar.png');print(S.size)
