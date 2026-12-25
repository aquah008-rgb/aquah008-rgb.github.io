# samakan ukuran 4 pose lari dengan Kagami biru (tinggi tanpa mahkota 300 px) lalu simpan strip + meta
import pickle,json
from PIL import Image
K=4;fr=pickle.load(open('run4x.pkl','rb'))
#    sumber: puncak rambut y, sol y, jangkar x
P=[(157.5,666.4,215),(159.5,667.4,541),(158,667,841),(164.5,668,1152)]
SC=300/(P[0][1]-P[0][0]);ims=[];meta=[];x=0
for (R,ox,oy),(t,b,ax) in zip(fr,P):
    im=Image.fromarray(R);bb=im.getchannel('A').point(lambda v:255 if v>40 else 0).getbbox();im=im.crop(bb);w,h=round(im.width/K*SC),round(im.height/K*SC);im=im.resize((w,h),Image.LANCZOS);ims.append(im)
    meta.append([x,w,h,round(float((ax-ox-bb[0]/K)*SC),1),round(float((b-oy-bb[1]/K)*SC),1)]);x+=w+2
S=Image.new('RGBA',(x,max(m[2] for m in meta)))
for im,m in zip(ims,meta):S.alpha_composite(im,(m[0],0))
S.save('kagsk_r.webp',lossless=True);json.dump(meta,open('run_meta0.json','w'));print(round(SC,4),S.size,meta)
