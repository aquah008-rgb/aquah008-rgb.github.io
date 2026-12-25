# python3 zoom.py out.png hero:kind x0 y0 x1 y1 z [hero:kind ...]
import sys,numpy as np
from PIL import Image,ImageDraw
from lihat import D,P,cal,fn
def z(h,k,b,s,bg=(70,40,110),kotak=True,base=None):
    a=Image.open((base or D)+P(h,k)).convert('RGBA');C,lb=cal(np.array(a));c=a.crop(b);o=Image.new('RGBA',c.size,bg+(255,));o.alpha_composite(c);o=o.convert('RGB').resize((c.width*s,c.height*s),Image.NEAREST);d=ImageDraw.Draw(o)
    if kotak:
        for j,(i,st,_) in enumerate(C):
            x,y,w,hh=st[:4]
            if x+w<b[0] or x>b[2] or y+hh<b[1] or y>b[3]:continue
            d.rectangle([(x-b[0])*s-1,(y-b[1])*s-1,(x+w-b[0])*s,(y+hh-b[1])*s],outline=(255,0,200));d.text(((x+w-b[0])*s+2,(y-b[1])*s-4),str(j),fill=(255,255,0),font=fn,stroke_width=2,stroke_fill=(0,0,0))
    d.text((3,3),f'{h} {k} {b}',fill=(0,255,255),font=fn,stroke_width=2,stroke_fill=(0,0,0));return o
def grid(L,out,W=1900):
    R=[];x=y=mh=0
    for i in L:
        if x+i.width>W and x>0:x=0;y+=mh+6;mh=0
        R.append((i,x,y));x+=i.width+6;mh=max(mh,i.height)
    S=Image.new('RGB',(W,y+mh));[S.paste(i,(x,y)) for i,x,y in R];S.save(out);print(S.size)
