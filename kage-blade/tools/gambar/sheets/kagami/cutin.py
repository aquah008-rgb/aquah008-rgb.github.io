# potret pamungkas 210x284: latar biru muda berpola ombak, cermin di belakang, dari poster pengguna
import numpy as np,cv2,math
from PIL import Image,ImageDraw,ImageFilter
K=3;W,H=210*K,284*K;g=np.linspace(0,1,H)[:,None,None];bg=(np.array([238,248,252])*(1-g)+np.array([186,220,236])*g).repeat(W,1).astype(np.uint8);im=Image.fromarray(bg).convert('RGBA');d=Image.new('RGBA',(W,H));D=ImageDraw.Draw(d)
r=26*K
for j,y in enumerate(range(-r,H+r,r//2)):
    for x in range(-r+(j%2)*r,W+r,2*r):
        for q in(r,r*.72,r*.44):D.ellipse([x-q,y-q,x+q,y+q],outline=(90,160,196,34),width=K)
cx,cy=128*K,92*K
for R,c,w in((86*K,(255,255,255,150),10*K),(92*K,(120,170,196,120),2*K),(76*K,(120,170,196,120),2*K)):D.ellipse([cx-R,cy-R,cx+R,cy+R],outline=c,width=w)
D.ellipse([cx-76*K,cy-76*K,cx+76*K,cy+76*K],fill=(214,240,250,120))
im.alpha_composite(d)
p=Image.open('cut.png');s=284*K/650;q=p.resize((round(p.width*s),round(p.height*s)),Image.LANCZOS);im.alpha_composite(q.crop((0,round(48*s),q.width,round(48*s)+H)).crop((round(12*s),0,round(12*s)+W,H)),(0,0))
im=im.convert('RGB').resize((210,284),Image.LANCZOS);im.save('/home/claude/kageblade/assets/art/cut_kagami.webp',quality=90,method=6);im.resize((420,568)).save('/tmp/cutk.png')
