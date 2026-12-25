# susun 7 pose tarung jadi satu strip: urutan game 0 siaga,1 angkat,2 tusuk,3 rendah,4 lompat,5 kena,6 berlutut
import pickle,json,sys
from PIL import Image
SF=float(sys.argv[1]) if len(sys.argv)>1 else 1.055;K=4;fr=pickle.load(open('fight4x.pkl','rb'))
#           sumber, jangkar x, garis kaki y, genggam, ujung tombak
P=[(0,108,561.4,(157,354),(232,287)),(1,290,561.4,(273,248),(187,203)),(3,690,561.0,(791,376),(894,355)),(2,484,561.6,(547,459),(638,511)),(4,902,480.6,(921,331),(1001,393)),(5,1069,560.8,(1013,430),(940,511)),(6,1243,559.4,(1302,410),(1296,287))]
ims=[];meta=[];x=0
for i,ax,gy,g,t in P:
    R,ox,oy=fr[i];im=Image.fromarray(R);w,h=round(im.width/K*SF),round(im.height/K*SF);im=im.resize((w,h),Image.LANCZOS);ims.append(im)
    q=lambda p:[round((p[0]-ox)*SF,1),round((p[1]-oy)*SF,1)]
    meta.append([x,w,h,round((ax-ox)*SF,1),round((gy-oy)*SF,1)]+q(g)+q(t));x+=w+2
H=max(m[2] for m in meta);S=Image.new('RGBA',(x,H))
for im,m in zip(ims,meta):S.alpha_composite(im,(m[0],0))
S.save('/home/claude/kageblade/assets/spr/kagami_f.webp',quality=90,method=6);json.dump(meta,open('fight_meta.json','w'));print(S.size,meta)
