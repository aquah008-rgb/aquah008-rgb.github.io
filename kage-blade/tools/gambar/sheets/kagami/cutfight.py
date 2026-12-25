# potong lembar tarung Kagami pada resolusi 4x, dua mata tombak yang menimpa pose sebelah dipisah dengan poligon
import numpy as np,cv2
from PIL import Image
K=4;src=cv2.imread('fight.png');H,W=src.shape[:2]
A=np.array([(577,473),(580,474.5),(590,474.6),(600,482.6),(612,490.4),(622,496.4),(629.4,499.8),(634,504.6),(638,509.6),(639.6,512.4),(630,511.4),(619,509.6),(611,503.6),(603,498.6),(590,490.6),(580.6,488.6),(577,481)],float)   # mata tombak pose 3
B=np.array([(820,366.6),(824,366.4),(829,362.6),(832,358.8),(838,359.8),(850,357.6),(860,355.6),(871,352.8),(886,352.8),(895.4,354.6),(894,357),(889,360),(880,363.8),(870,366),(860,367),(850,369),(842,371),(836,375),(832,372.2),(820,372)],float) # mata tombak pose 4
def pm(P,sh,g=0):
    m=np.zeros(sh,np.uint8);cv2.fillPoly(m,[np.round((P+.0)*K).astype(np.int32)],255)
    if g:m=cv2.dilate(m,np.ones((g,g),np.uint8))
    return m>0
def lean(U,P,dr,grow=1.2):
    """isi poligon P (4x) dengan menarik warna dari dua ujung sepanjang arah dr"""
    m=np.zeros(U.shape[:2],np.uint8);cv2.fillPoly(m,[np.round(P*K).astype(np.int32)],255);g=int(grow*K)|1;m=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(g,g)));ys,xs=np.where(m>0);d=np.array(dr,float);d/=np.hypot(*d);o=U.copy();S=cv2.GaussianBlur(U,(3,3),0);H4,W4=m.shape
    def walk(sg):
        x=xs.astype(float);y=ys.astype(float);t=np.zeros(len(xs));act=np.ones(len(xs),bool)
        for _ in range(40*K):
            x[act]+=d[0]*sg*.5;y[act]+=d[1]*sg*.5;t[act]+=.5;xi=np.clip(np.round(x).astype(int),0,W4-1);yi=np.clip(np.round(y).astype(int),0,H4-1);act&=m[yi,xi]>0
            if not act.any():break
        x+=d[0]*sg*2;y+=d[1]*sg*2;return S[np.clip(np.round(y).astype(int),0,H4-1),np.clip(np.round(x).astype(int),0,W4-1)].astype(float),t+1e-3
    c1,t1=walk(-1);c2,t2=walk(1);w=(t2/(t1+t2))[:,None];w=w*w*(3-2*w);o[ys,xs]=np.clip(c1*w+c2*(1-w),0,255).astype(np.uint8);return o
def matte(im):
    U=cv2.resize(im,(W*K,H*K),interpolation=cv2.INTER_LANCZOS4);mx=cv2.GaussianBlur(U,(5,5),0).max(2);near=(mx<27).astype(np.uint8)
    n,lab,st,_=cv2.connectedComponentsWithStats(near,connectivity=4);bd=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])));bg=np.isin(lab,list(bd))&(near>0)
    for i in range(1,n):
        if i in bd or st[i][4]<60*K*K/4:continue
        x,y,w,h=st[i][:4];m=lab[y:y+h,x:x+w]==i;d=cv2.distanceTransform(np.pad(m.astype(np.uint8),1),cv2.DIST_L2,3).max()
        if d>2.2*K and mx[y:y+h,x:x+w][m].mean()<11:bg[y:y+h,x:x+w]|=m
    return U,(~bg)
U,F=matte(src)
A2=np.array([(626.6,497.4),(629.4,499.4),(634,504),(638.8,509),(640.4,513),(630,512.4),(619,511),(616.6,509),(621,503)],float)  # bagian betis yang tertutup
B2=np.array([(857,355.4),(860,355),(871,352),(886,352),(896,354.4),(894.6,357.6),(889,361),(880,364.8),(870,367),(857,368)],float)  # rok dan paha yang tertutup
U4=lean(U,A2,(-33,48))
B2b=np.array([(876,351.6),(886,352),(896,354.4),(894.6,357.6),(889,361),(880,364.8),(876,366)],float);B2a=np.array([(855.6,355.6),(860,354.8),(871,352),(877,351.4),(877,366),(870,367),(855.6,368.4)],float)
U5=lean(U,B2b,(.12,1));U5=lean(U5,B2a,(-1,.8),.8)
# sisi kiri rok di bawah cermin: warna diambil dari kain di sebelah kanannya
B2c=np.array([(856.6,355),(867,353.6),(867.4,367.4),(854.8,369.4)],float);m=np.zeros(F.shape,np.uint8);cv2.fillPoly(m,[np.round(B2c*K).astype(np.int32)],255)
for y in np.where(m.any(1))[0]:
    x=np.where(m[y]>0)[0];c=U5[y,int(867.6*K):int(870*K)].astype(float).mean(0);k=np.clip((x-x.min())/(10.*K),0,1)[:,None];U5[y,x]=(c*(.86+.14*k)).astype(np.uint8)
cv2.line(U5,(int(857.2*K),int(356*K)),(int(854.6*K),int(369.6*K)),(34,24,20),int(1.1*K),cv2.LINE_AA)
# bingkai cermin pinggang pose 5 ditutup lagi
cv2.ellipse(U5,(int(865.6*K),int(345.2*K)),(int(10.2*K),int(10*K)),-20,38,150,(30,26,24),int(3.4*K),cv2.LINE_AA);cv2.ellipse(U5,(int(865.6*K),int(345.2*K)),(int(9.4*K),int(9.2*K)),-20,34,154,(128,122,118),int(2*K),cv2.LINE_AA)
def fgof(X):
    mx=cv2.GaussianBlur(X,(5,5),0).max(2);near=(mx<27).astype(np.uint8);n,lab=cv2.connectedComponents(near,connectivity=4);bd=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])));return ~(np.isin(lab,list(bd))&(near>0))
PA=pm(A,F.shape);PB=pm(B,F.shape)
def comp(M,pt,ex=None):
    n,lab=cv2.connectedComponents(M.astype(np.uint8),connectivity=8);x,y=pt;v=lab[int(y*K),int(x*K)];assert v>0,pt;return lab==v
def bits(M,core):
    # serpihan yang nyaris menempel ikut; tetes air lepas dibuang
    n,lab,st,_=cv2.connectedComponentsWithStats((M&~core).astype(np.uint8),connectivity=8);D=cv2.distanceTransform((~core).astype(np.uint8),cv2.DIST_L2,3);o=core.copy()
    for i in range(1,n):
        if 34*K*K<st[i][4]<200*K*K:
            m=lab==i
            if D[m].min()<4*K:o|=m;print('  serpihan',st[i][:5]//np.array([K,K,K,K,K*K]))
    return o
P4=lambda L:pm(np.array(L,float),F.shape)
base=F&~PA&~PB
PAx=cv2.dilate(PA.astype(np.uint8),np.ones((9,9),np.uint8)).astype(bool)&~P4([(626.6,496.4),(660,480),(660,540),(612,540),(617.4,509.6)])
c4=comp((base|(P4(A2)&F))&~PAx&~P4([(380,470),(577,470),(590,473.6),(613,491),(622,497),(617,510.6),(600,503),(576,494),(380,494)]),(715,390))
c5=comp((base|(P4(B2)&F))&~c4&~P4([(700,356.6),(822,340),(853.4,357.6),(853.4,366.6),(822,376),(700,376)]),(920,290))
c3=comp(base&~cv2.dilate(c4.astype(np.uint8),np.ones((3,3),np.uint8)).astype(bool),(495,390))
C={1:comp(base,(110,350)),2:comp(base,(300,370)),3:c3|PA,4:c4|(PB&F),5:c5,6:comp(base,(1068,360)),7:comp(base,(1245,470))}
allc=np.zeros(F.shape,np.uint8)
for i in C:allc[C[i]]=i
fr=[]
for i in range(1,8):
    IM={4:U4.copy(),5:U5}.get(i,U)
    if i==4:IM[PB]=U[PB]
    ys,xs=np.where(C[i]);lim=np.zeros(F.shape,bool);lim[max(0,ys.min()-24):ys.max()+24,max(0,xs.min()-24):xs.max()+24]=True
    M=bits(F&lim&((allc==0)|(allc==i)),C[i]);ys,xs=np.where(M);X0,X1,Y0,Y1=max(0,xs.min()-8),xs.max()+9,ys.min()-8,ys.max()+9
    a=cv2.GaussianBlur((M[Y0:Y1,X0:X1]*255).astype(np.uint8),(7,7),0);R=np.dstack([IM[Y0:Y1,X0:X1][...,::-1],a]);fr.append((R,X0/K,Y0/K));print(i,R.shape,round(X0/K,1),round(Y0/K,1),round(X1/K,1),round(Y1/K,1))
import pickle;pickle.dump(fr,open('fight4x.pkl','wb'))
S=[];h=max(f[0].shape[0] for f in fr)//2
for c in[(70,110,130),(200,205,210)]:
    row=[]
    for R,_,_ in fr:
        q=Image.fromarray(R);q=q.resize((q.width//2,q.height//2),Image.LANCZOS);b=Image.new('RGBA',(q.width+8,h),c+(255,));b.alpha_composite(q,(4,h-q.height));row.append(np.array(b.convert('RGB')))
    S.append(np.hstack(row))
cv2.imwrite('/tmp/kg_f.png',np.vstack(S)[...,::-1]);print(np.vstack(S).shape)
