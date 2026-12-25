# kartu kecil dan gambar toko tiga skin, dirender langsung dari lembar mentah (tajam) + warna rambut baru
from susun3 import *
SET={'yukisk':dict(card=(1.066,4,.05,220,175),shop=(1.003,2,.11,202,300)),'ariask':dict(card=(.941,15,0,220,175),shop=(1.073,2.6,.26,240,300)),'hanask':dict(card=(1.141,9.19,.06,220,175),shop=(1.075,2,.12,193,300)),'kohsk':dict(card=(1.069,7.98,.13,220,175),shop=(1.006,2,.08,195,300))}
def render(P,pas,k,tx,ty,W,H,SS=3):
    sx,sy,ax,ay=pas[0]/1000,pas[1]/1000,pas[2],pas[3];g=lambda s,k,t,a:(1/(SS*k*s),((.5/SS-.5-t)/k+a+.5)/s-.5);mx,bx=g(sx,k,tx,ax);my,by=g(sy,k,ty,ay)
    c=cv2.warpAffine(P,np.float32([[mx,0,bx],[0,my,by]]),(W*SS,H*SS),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP);c=cv2.resize(c,(W,H),interpolation=cv2.INTER_AREA);A=c[...,3:];o=np.where(A>.8,c[...,:3]/np.maximum(A/255,1e-3),0);A=np.where(A<4,0,A);o=np.dstack([np.clip(o,0,255),np.clip(A,0,255)]).round().astype(np.uint8);o[o[...,3]==0]=0;return o
def buat(n):
    s=Lembar(n);M,isi=pisah(s);P=susun(s,0,M[0],isi[0],np.any([M[j] for j in range(1,7)],0));T,m=ubin(n);q=m[0]
    if n not in MOD:return {d:render(P,PAS[n][0],k,tx,ty,w,h) for d,(k,tx,ty,w,h) in SET[n].items()}
    _,W=rambut3(n,0,T[0].copy(),q);al=T[0][...,3]>0;W=np.where(al,W,cv2.dilate(np.where(al,W,0).astype(np.float32),np.ones((5,5),np.uint8))).astype(np.float32);R={}
    for d,(k,tx,ty,w,h) in SET[n].items():
        o=render(P,PAS[n][0],k,tx,ty,w,h);Z=cv2.warpAffine(W,np.float32([[k,0,tx-PAD*k],[0,k,ty-PAD*k]]),(w,h),flags=cv2.INTER_LINEAR);R[d]=warnai(o,np.clip(Z,0,1),getattr(MOD[n],'T_',MOD[n].T))
    return R
if __name__=='__main__':
    from daftar import atas
    from zoom import grid
    L=[]
    for n in RAW:
        R=buat(n)
        for d in('card','shop'):
            Image.fromarray(R[d]).save(f'/tmp/{d}_{n}.png');z=2.6 if d=='card' else 1.9;im=atas(R[d],(70,80,100));L.append(im.resize((round(im.width*z),round(im.height*z)),Image.LANCZOS))
    grid(L,'/tmp/z1.png',2000)
