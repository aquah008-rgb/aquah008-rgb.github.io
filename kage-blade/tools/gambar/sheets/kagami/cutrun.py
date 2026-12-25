# potong 4 pose lari pada 4x
import numpy as np,cv2,pickle
from PIL import Image
K=4;src=cv2.cvtColor(np.array(Image.open('run_src.webp').convert('RGB')),cv2.COLOR_RGB2BGR);H,W=src.shape[:2];print(W,H)
U=cv2.resize(src,(W*K,H*K),interpolation=cv2.INTER_LANCZOS4);mx=cv2.GaussianBlur(U,(5,5),0).max(2);near=(mx<27).astype(np.uint8)
n,lab,st,_=cv2.connectedComponentsWithStats(near,connectivity=4);bd=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])));bg=np.isin(lab,list(bd))&(near>0)
for i in range(1,n):
    if i in bd or st[i][4]<15*K*K:continue
    x,y,w,h=st[i][:4];m=lab[y:y+h,x:x+w]==i;d=cv2.distanceTransform(np.pad(m.astype(np.uint8),1),cv2.DIST_L2,3).max()
    if d>2.2*K and mx[y:y+h,x:x+w][m].mean()<11:bg[y:y+h,x:x+w]|=m;print('kantong',x//K,y//K,w//K,h//K)
# sinar redup di sekitar mata tombak dibuang: gelap, tidak berwarna, menempel tepi, dan jauh dari badan
V=cv2.GaussianBlur(U,(5,5),0);Vm=V.max(2).astype(int);Sa=Vm-V.min(2);F0=~bg;ed=cv2.dilate(bg.astype(np.uint8),np.ones((3,3),np.uint8))>0
gz=np.zeros(F0.shape,bool)
for x0,y0,x1,y1 in[(280,385,380,440),(590,385,692,440),(905,390,1010,440),(1228,390,1334,440)]:gz[y0*K:y1*K,x0*K:x1*K]=True
cand=(F0&gz&(Vm<92)&(Sa<30)).astype(np.uint8);nl,lb,sg,_=cv2.connectedComponentsWithStats(cand,connectivity=8)
for i in np.unique(lb[ed&(cand>0)]):
    if i and sg[i][4]>20*K*K/4:
        m=lb==i;d=cv2.distanceTransform(m[sg[i][1]:sg[i][1]+sg[i][3],sg[i][0]:sg[i][0]+sg[i][2]].astype(np.uint8),cv2.DIST_L2,3).max()
        if d>1.1*K:bg|=cv2.erode(m.astype(np.uint8),np.ones((3,3),np.uint8))>0
F=~bg;F=cv2.morphologyEx(F.astype(np.uint8),cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7)))>0
n,lab=cv2.connectedComponents(F.astype(np.uint8),connectivity=8);fr=[]
for i,(x,y) in enumerate([(230,300),(530,300),(860,300),(1180,300)]):
    v=lab[y*K,x*K];M=lab==v
    # pose bersentuhan? cek lebar
    ys,xs=np.where(M);X0,X1,Y0,Y1=max(0,xs.min()-8),xs.max()+9,ys.min()-8,ys.max()+9;a=cv2.GaussianBlur((M[Y0:Y1,X0:X1]*255).astype(np.uint8),(7,7),0)
    fr.append((np.dstack([U[Y0:Y1,X0:X1][...,::-1],a]),X0/K,Y0/K));print(i,fr[-1][0].shape,X0/K,Y0/K,X1/K,Y1/K)
pickle.dump(fr,open('run4x.pkl','wb'));h=max(f[0].shape[0] for f in fr)//2;row=[]
for R,_,_ in fr:
    q=Image.fromarray(R);q=q.resize((q.width//2,q.height//2),Image.LANCZOS);b=Image.new('RGBA',(q.width+8,h),(110,130,140,255));b.alpha_composite(q,(4,h-q.height));row.append(np.array(b.convert('RGB')))
cv2.imwrite('/tmp/kg_r.png',np.hstack(row)[...,::-1])
