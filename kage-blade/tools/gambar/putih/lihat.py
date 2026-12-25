import numpy as np,cv2,os,sys
from PIL import Image,ImageDraw,ImageFont
D='/home/claude/kageblade/assets/';fn=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',15) if os.path.exists('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf') else ImageFont.load_default()
P=lambda h,k:{'f':f'spr/{h}_f.webp','u':f'spr/{h}_u.webp','g':f'rig/{h}_g.webp','shop':f'shop/{h}.webp'}[k]
def cal(a,mn=244,ar=14):
    rgb,al=a[...,:3].astype(int),a[...,3];w=((rgb.min(2)>=mn)&(al>150)).astype(np.uint8);n,lb,st,ct=cv2.connectedComponentsWithStats(w,connectivity=4);return[(i,st[i],lb) for i in range(1,n) if st[i][4]>=ar],lb
def strip(h,k,z=1.6,mn=244,ar=14):
    a=np.array(Image.open(D+P(h,k)).convert('RGBA'));C,lb=cal(a,mn,ar);b=Image.new('RGBA',(a.shape[1],a.shape[0]),(70,40,110,255));b.alpha_composite(Image.fromarray(a));b=b.convert('RGB').resize((round(a.shape[1]*z),round(a.shape[0]*z)),Image.LANCZOS);d=ImageDraw.Draw(b)
    for j,(i,s,_) in enumerate(C):
        x,y,w,hh=[v*z for v in s[:4]];d.rectangle([x-2,y-2,x+w+2,y+hh+2],outline=(255,0,200),width=2);d.text((x+w+3,y-6),str(j),fill=(255,255,0),font=fn,stroke_width=2,stroke_fill=(0,0,0))
    d.text((4,2),h+' '+k,fill=(0,255,255),font=fn);return b
if __name__=='__main__':
    L=[strip(*q.split(':')) for q in sys.argv[2:]];S=Image.new('RGB',(max(i.width for i in L),sum(i.height+6 for i in L)));y=0
    for i in L:S.paste(i,(0,y));y+=i.height+6
    S.save(sys.argv[1]);print(S.size)
