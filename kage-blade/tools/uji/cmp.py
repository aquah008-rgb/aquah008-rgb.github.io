# bandingkan gambar lama vs baru pada keadaan sama (acak dikunci)
import sys,io,base64
from PIL import Image
import glib
from glib import *
RNG="(()=>{let s=12345;window.__seed=v=>{s=v};Math.random=()=>{s=(s*1103515245+12345)&0x7fffffff;return s/0x7fffffff}})()"
def run(d,jobs):
    glib.serve.__defaults__=(d,);g=G(save=FULL,init=RNG);g.js('window.__noloop=1');out=[]
    for h,k,sk,fr in jobs:
        r=g.js('''async([h,k,nm,fr])=>{__seed(777);const v=__save();v.own[h]=1;v.lvl[h]=20;v.sel=h;v.skins=v.skins||{};v.skin=v.skin||{};if(k)v.skins[k]=1;v.skin[h]=k||null;v.sk={[h]:[0,5,5,5,5]};__start(3,false);const G=__G;for(let i=0;i<30;i++)__update(1/60);const p=__pl();G.zi=0;G.lock=true;G.zones[0].waves=[];G.wave=9;G.spq=[];p.x=G.zones[0].x+400;G.cam=p.x-420;__EN.length=0;for(let i=0;i<4;i++){const e=__spawn(['grunt','thrower','shield','archer'][i%4],p.x+110+i*60,false);e.hp=e.maxhp=1e6}
          p.ki=100;if(nm==='tenaga'){__IN.atk=1;__IN.hold=1}else if(nm!=='diam'){p[nm]=0;__IN[nm]=1}const o=[];const mx=Math.max(...fr);for(let i=0;i<=mx;i++){p.hp=p.maxhp;G.waveT=99;__update(1/60);if(fr.includes(i)){for(let q=0;q<1;q++)__X.render(1/60);o.push(document.getElementById('cv').toDataURL('image/jpeg',.9))}if(i%20===0)await new Promise(r=>setTimeout(r,0))}__IN.hold=0;return o}''',[h,k,sk,fr])
        out.append([Image.open(io.BytesIO(base64.b64decode(x.split(',')[1]))).convert('RGB') for x in r])
    e=g.E[:4]+g.js('__errs.slice(0,4)');g.end();return out,e
jobs=[]
for a in sys.argv[2:]:
    q=a.split(':');h,k=(q[0].split('/')+[''])[:2];jobs.append((h,k,q[1],[int(x) for x in q[2].split(',')]))
A,ea=run('/tmp/ag_old',jobs);B,eb=run('/tmp/ag',jobs);print('E',ea,eb)
n=max(len(x) for x in A);w,h=480,270;c=Image.new('RGB',(w*n,h*2*len(jobs)))
for j,(x,y) in enumerate(zip(A,B)):
    for i,im in enumerate(x):c.paste(im.resize((w,h)),(i*w,j*2*h))
    for i,im in enumerate(y):c.paste(im.resize((w,h)),(i*w,(j*2+1)*h))
c.save(sys.argv[1],quality=88);print(c.size)
