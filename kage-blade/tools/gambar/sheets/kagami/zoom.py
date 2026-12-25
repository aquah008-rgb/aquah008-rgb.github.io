import sys
from PIL import Image,ImageDraw
f,x0,y0,x1,y1,k,out=sys.argv[1],*map(int,sys.argv[2:7]),sys.argv[7]
im=Image.open(f).convert('RGB').crop((x0,y0,x1,y1)).resize(((x1-x0)*k,(y1-y0)*k),Image.NEAREST);d=ImageDraw.Draw(im)
s=int(sys.argv[8]) if len(sys.argv)>8 else 10
for x in range(-(-x0//s)*s,x1,s):d.line([((x-x0)*k,0),((x-x0)*k,im.height)],fill=(90,90,0));d.text(((x-x0)*k+2,1),str(x),fill=(255,255,0))
for y in range(-(-y0//s)*s,y1,s):d.line([(0,(y-y0)*k),(im.width,(y-y0)*k)],fill=(90,90,0));d.text((1,(y-y0)*k+1),str(y),fill=(255,255,0))
im.save(out)
