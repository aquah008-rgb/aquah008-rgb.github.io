# laririg.py out skin... : 6 fase lari tiap skin, digambar mesin game di latar terang (2x)
import sys,base64,io;sys.path.insert(0,'/home/claude/audit/t')
from glib import *
from PIL import Image
g=G(w=960,h=540,dpr=1,save={**FULL,'own':{h:1 for h in HER}});R=[]
for n in sys.argv[2:]:
    u=g.js('''async n=>{const I=new Image();I.src='assets/rig/'+n+'_g.webp?x='+Math.random();await I.decode();const m=__ev('RIG')[n],w=__ev('rgGait(rgInit(RIG["'+n+'"]),5.4,GSW)');const c=document.createElement('canvas');c.width=6*330;c.height=330;const x=c.getContext('2d');x.fillStyle='#ccd4d8';x.fillRect(0,0,c.width,c.height);window.__cx=x;window.__im=I;window.__w=w;for(let i=0;i<6;i++){x.save();x.translate(150+i*330,322);x.scale(1.02,1.02);__ev('rgDraw(__cx,__im,RIG["'+n+'"],'+(i/6)+',__w,0,.08,8,0)');x.restore()}return c.toDataURL('image/png')}''',n);R.append(Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB'))
S=Image.new('RGB',(R[0].width,sum(r.height+4 for r in R)));y=0
for r in R:S.paste(r,(0,y));y+=r.height+4
S.save(sys.argv[1]);print(S.size,g.E[:3]);g.end()
