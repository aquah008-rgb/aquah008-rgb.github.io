import json,sys
from lihat import *
from zoom import grid
M=json.load(open('/home/claude/putih/metaall.json'))
def src(n):
    h,k=n.rsplit('_',1);return M['SPF' if k=='f' else 'SPU'].get(h) or M['EF'][h][k]
def fr(n,i,z=1.35,bg=(118,140,150),base=None,img=None):
    q=src(n)[i];a=img or Image.open((base or D)+f'spr/{n}.webp').convert('RGBA');x,w,hh=int(round(q[0])),int(round(q[1])),int(round(q[2]));c=a.crop((x,0,x+w,hh));b=Image.new('RGBA',(w+8,hh+8),(20,60,40,255));p=Image.new('RGBA',(w,hh),bg+(255,));p.alpha_composite(c);b.paste(p,(4,4));b=b.convert('RGB').resize((round((w+8)*z),round((hh+8)*z)),Image.LANCZOS);d=ImageDraw.Draw(b);d.text((4,2),f'{n} {i}',fill=(255,255,0),font=fn,stroke_width=2,stroke_fill=(0,0,0));return b
def sheet(ns,out,z=1.35,W=2300,**k):
    L=[]
    for n in ns:
        for i in range(len(src(n))):L.append(fr(n,i,z,**k))
    grid(L,out,W)
if __name__=='__main__':sheet(sys.argv[3:],sys.argv[1],float(sys.argv[2]))
