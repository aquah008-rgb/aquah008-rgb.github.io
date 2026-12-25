# badan atas rig lari tiga skin: potong ulang dari lembar mentah lari (pose 0)
import json
from kupas import *
PR=json.load(open('/home/claude/putih/r4r.json'))
PDR={'yukisk':[[(200,700,64,589,72),(560,752,498,782,44)]],'ariask':[[(236,738,64,582,64)]],'hanask':[[(186,706,60,580,74),(552,756,480,818,48)]],'kohsk':[[(198,674,82,584,70),(548,756,498,786,34)]]}
TW={'yukisk':239,'ariask':246,'hanask':233,'kohsk':232};TI={'yukisk':(480,640),'ariask':(490,650),'hanask':(460,640),'kohsk':(470,640)}
def badan(n,pad=14):
    g=np.array(Image.open(f'/home/claude/bak174/rig/{n}_g.webp').convert('RGBA'));w,h=TW[n],g.shape[0];old=np.zeros((h+2*pad,w+2*pad,4),np.uint8);old[pad:pad+h,pad:pad+w]=g[:,:w]
    L=Lembar(n,berkas='run',pd=PDR[n]);k,l,st,_=cv2.connectedComponentsWithStats(L.body.astype(np.uint8),connectivity=8);x,y=TI[n];u=l[y,x];assert u>0
    M=l==u;D=cv2.distanceTransform((~M).astype(np.uint8),cv2.DIST_L2,5)
    for i in range(1,k):
        if i!=u and st[i][4]>=8 and st[i][0]<700 and D[l==i].min()<12:M|=l==i
    lain=L.body&~M;P=susun(L,0,M,lain=lain if lain.any() else None);o=tulis(P,PR[n],w+2*pad,h+2*pad,dx=pad,dy=pad)
    return L,old,o
def buang_kaki(old,o,ymin):
    """hapus kaki: gumpal besar yang tidak ada di badan lama"""
    A=old[...,3]>30;N=o[...,3]>60;lu=N&~(cv2.dilate(A.astype(np.uint8),np.ones((5,5),np.uint8))>0);k,l,st,_=cv2.connectedComponentsWithStats(lu.astype(np.uint8),connectivity=4);K=np.zeros(A.shape,bool)
    for i in range(1,k):
        if st[i][4]>120 and st[i][1]+st[i][3]>ymin:K|=l==i
    return K
def rapikan(old,o,ymin=150):
    """buang kaki dan pakai tepi potongan lama di perbatasan"""
    K=buang_kaki(old,o,ymin);A=old[...,3]>30;o=o.copy();D=cv2.dilate(K.astype(np.uint8),np.ones((9,9),np.uint8))>0;al=o[...,3].astype(np.int32);al=np.where(D,np.minimum(al,old[...,3]),al);al[K]=0
    k,l,st,_=cv2.connectedComponentsWithStats((al>10).astype(np.uint8),connectivity=8)
    for i in range(1,k):
        if st[i][4]<14:al[l==i]=0
    # piksel badan lama di perbatasan kaki yang hilang di potongan baru
    B=D&(old[...,3]>al)&~K;o[...,:3]=np.where(B[...,None],old[...,:3],o[...,:3]);al=np.where(B,old[...,3],al);o[...,3]=al;o[al==0]=0;return o
if __name__=='__main__':
    from daftar import atas
    S=[]
    for n in RAW:
        L,old,o=badan(n);K=buang_kaki(old,o,150);v=np.array(atas(o,(165,180,190)));v[K]=(v[K]*.4+np.array([255,0,0])*.6).astype(np.uint8);S+=[np.array(atas(old,(165,180,190))),v];print(n,old.shape,int(K.sum()))
    H=max(i.shape[0] for i in S);W=max(i.shape[1] for i in S);C=np.zeros((H*2,W*3,3),np.uint8)
    for k,i in enumerate(S):C[(k%2)*H:(k%2)*H+i.shape[0],(k//2)*W:(k//2)*W+i.shape[1]]=i
    Image.fromarray(C).resize((W*3*2,H*2*2),Image.LANCZOS).save('/tmp/z2.png')
