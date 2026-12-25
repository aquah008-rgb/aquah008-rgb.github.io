import sys;sys.path.insert(0,'/home/claude/sheets')
import numpy as np,cv2
from PIL import Image
im=np.array(Image.open('poster.webp').convert('RGB'));H,W=im.shape[:2]
mx=im.max(2);near=(mx<24).astype(np.uint8)
n,lab,st,_=cv2.connectedComponentsWithStats(near,connectivity=4)
bd=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])))
# latar = hitam yang tersambung ke tepi + kantong hitam besar yang tertutup (sela kaki, sela lengan)
bg=np.isin(lab,list(bd))&(near>0)
for i in range(1,n):
    if i in bd:continue
    if st[i][4]>220:
        m=lab==i;d=cv2.distanceTransform(m.astype(np.uint8),cv2.DIST_L2,3).max();print('kantong',i,st[i][:4],st[i][4],'tebal',round(d,1),'terang',round(float(mx[m].mean()),1))
        if d>5 and mx[m].mean()<12:bg|=m
fg=(~bg).astype(np.uint8)
fg=cv2.morphologyEx(fg,cv2.MORPH_OPEN,np.ones((2,2),np.uint8))
# cahaya lembut di sekitar mata tombak: jadikan tembus pandang
dist=cv2.distanceTransform(fg,cv2.DIST_L2,3);V=mx.astype(float);S=V-im.min(2)
cand=((V<70)&(S<30)&(fg>0)).astype(np.uint8);nl,lb,ss,_=cv2.connectedComponentsWithStats(cand,8);edge=cv2.dilate((fg==0).astype(np.uint8),np.ones((3,3),np.uint8))>0
gl=np.zeros((H,W),bool)
for i in np.unique(lb[edge&(cand>0)]):
    if i and ss[i][4]>150 and ss[i][0]<260:gl|=(lb==i)&(np.arange(H)[:,None]<300)
print('cahaya',gl.sum())
core=(fg>0)&~gl;nl,lb,ss,_=cv2.connectedComponentsWithStats(core.astype(np.uint8),8)
big=1+int(np.argmax(ss[1:,4]));keep=[i for i in range(1,nl) if i==big or ss[i][4]>45];core=np.isin(lb,keep)
# garis tepi gelap asli: lebarkan 2 px ke arah hitam
a=cv2.dilate(core.astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5)))*255
a=cv2.GaussianBlur(a,(3,3),0);rgb=im.astype(float)
al=a.astype(float)
R=np.dstack([rgb,al]).astype(np.uint8);ys,xs=np.where(R[...,3]>30);R=R[ys.min():ys.max()+1,xs.min():xs.max()+1];Image.fromarray(R).save('cut.png');print('potong',R.shape,xs.min(),ys.min())
