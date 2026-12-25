from daftar import *
from lembar import src
def petak(n,i,z=4,box=None,base='/home/claude/bak173/',bg=(28,20,40),img=None,step=20):
    if img is None:a,o=garap(n,base)
    else:o=img
    q=src(n)[i];x,w,hh=int(round(q[0])),int(round(q[1])),int(round(q[2]));c=o[:hh,x:x+w];b=box or(0,0,w,hh);im=atas(c,bg).crop(b).resize(((b[2]-b[0])*z,(b[3]-b[1])*z),Image.LANCZOS);d=ImageDraw.Draw(im,'RGBA')
    for X in range((b[0]+step-1)//step*step,b[2],step):d.line([((X-b[0])*z,0),((X-b[0])*z,im.height)],fill=(255,255,0,70 if X%100 else 170));d.text(((X-b[0])*z+2,0),str(X),fill=(255,255,0,255),font=fn,stroke_width=2,stroke_fill=(0,0,0,255))
    for Y in range((b[1]+step-1)//step*step,b[3],step):d.line([(0,(Y-b[1])*z),(im.width,(Y-b[1])*z)],fill=(255,255,0,70 if Y%100 else 170));d.text((2,(Y-b[1])*z),str(Y),fill=(0,255,255,255),font=fn,stroke_width=2,stroke_fill=(0,0,0,255))
    return im.convert('RGB')
