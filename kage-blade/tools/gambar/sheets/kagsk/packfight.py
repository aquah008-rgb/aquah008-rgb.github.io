# susun 7 pose tarung jadi satu strip: urutan game 0 siaga,1 angkat,2 tusuk,3 rendah,4 lompat,5 kena,6 berlutut
import pickle,json,sys
from PIL import Image
SF=float(sys.argv[1]) if len(sys.argv)>1 else .87;K=4;fr=pickle.load(open('/home/claude/sheets/kagsk/fight4x.pkl','rb'))
#           sumber, jangkar x, garis kaki y, genggam, ujung tombak
P=[(0,116,638.4,(170,372),(250,259)),(1,298,638.4,(289,304),(431,194)),(3,712,636,(813,417),(951,376)),(2,492,638,(562,512),(712,588)),(4,920,556.6,(980,273),(1065.5,163)),(-5,1078,636.6,(1011,453),(901,570)),(6,1232,634,(1305,463),(1291,272))]
ims=[];meta=[];x=0
for i,ax,gy,g,t in P:
    fl=i<0;i=abs(i);R,ox,oy=fr[i];im=Image.fromarray(R)
    # pose kena pukul dicermin supaya badannya terdorong ke belakang
    if fl:im=im.transpose(Image.FLIP_LEFT_RIGHT);m_=lambda v:2*ox+R.shape[1]/K-v;ax,g,t=m_(ax),(m_(g[0]),g[1]),(m_(t[0]),t[1])
    w,h=round(im.width/K*SF),round(im.height/K*SF);im=im.resize((w,h),Image.LANCZOS);ims.append(im)
    q=lambda p:[round(float(p[0]-ox)*SF,1),round(float(p[1]-oy)*SF,1)]
    meta.append([x,w,h,round(float(ax-ox)*SF,1),round(float(gy-oy)*SF,1)]+q(g)+q(t));x+=w+2
H=max(m[2] for m in meta);S=Image.new('RGBA',(x,H))
for im,m in zip(ims,meta):S.alpha_composite(im,(m[0],0))
S.save('/home/claude/kageblade/assets/spr/kagsk_f.webp',quality=90,method=6);json.dump(meta,open('/home/claude/sheets/kagsk/fight_meta.json','w'));print(S.size,meta)
