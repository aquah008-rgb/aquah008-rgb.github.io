# buang pinggiran putih tipis di luar garis
import numpy as np,cv2
from bersih import K8,K4
def tepi(a,rF=3,nz=6,lv=3,ex=None):
    rgb=a[...,:3].astype(np.float32);al=a[...,3].astype(np.float32);d=255-rgb.min(2);out=al<8
    # campur putih: warna pada piksel setengah tembus dianggap sudah termasuk putih
    cur=out.copy();lev=np.where(out,0,1e9).astype(np.float32);band=np.zeros(d.shape,bool);D0=np.where(out,0,d)
    for _ in range(lv):
        mn=cv2.erode(lev,K8);q=(~cur)&(D0>=mn-4)&(mn<1e8)
        if ex is not None:q&=~ex
        band|=q;cur|=q;lev=np.where(q,D0,lev).astype(np.float32)
    dF=cv2.dilate(np.where(al>200,d,0).astype(np.float32),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*rF+1,2*rF+1)))
    aF=np.clip((d-nz)/np.maximum(dF*.92-nz,24),0,1);return rgb,al,d,band,dF,aF
def buang(a,mnF=110,**k):
    rgb,al,d,band,dF,aF=tepi(a,**k);use=band&(dF>=mnF)&(aF<.995);A=np.where(use,aF,1);A3=np.maximum(A,.05)[...,None]
    un=np.clip(255-(255-rgb)/A3,0,255);na=np.where(use,np.minimum(al,255*A),al);na[na<6]=0;o=a.copy();o[...,:3][use]=un[use].round().astype(np.uint8);o[...,3]=na.round().astype(np.uint8);o[...,:3][o[...,3]==0]=0;return o

def bintik(a,mx=12,lt=140,rg=100):
    """titik putih mungil di lekuk rambut/tepi yang tertinggal"""
    rgb=a[...,:3].astype(int);al=a[...,3];mn=rgb.min(2);d=255-mn;out=(al<40).astype(np.uint8);dist=cv2.distanceTransform(1-out,cv2.DIST_L2,3)
    w=((mn>=lt)&(rgb.max(2)-mn<46)&(al>=40)).astype(np.uint8);n,l,st,_=cv2.connectedComponentsWithStats(w,connectivity=8);o=a.copy()
    for i in range(1,n):
        x,y,ww,h,ar=st[i]
        if ar>mx:continue
        y0,y1,x0,x1=max(0,y-2),min(a.shape[0],y+h+2),max(0,x-2),min(a.shape[1],x+ww+2);m=l[y0:y1,x0:x1]==i
        if dist[y0:y1,x0:x1][m].min()>2.3:continue
        r=(cv2.dilate(m.astype(np.uint8),K8,iterations=2)>0)&~m&(al[y0:y1,x0:x1]>120)
        # cincin di sekelilingnya harus benar-benar gelap (bukan kain merah muda)
        if r.sum()<4 or d[y0:y1,x0:x1][r].mean()<rg or np.percentile(rgb[y0:y1,x0:x1].max(2)[r],60)>128:continue
        sub=o[y0:y1,x0:x1];D=d[y0:y1,x0:x1];F=max(D[r].max(),60);A=np.clip((D-12)/(F-12),0,1);c=np.median(sub[...,:3][r&(D>rg)] if (r&(D>rg)).any() else sub[...,:3][r],0)
        sub[...,3][m]=(sub[...,3][m]*A[m]*.8).astype(np.uint8);sub[...,:3][m]=c.astype(np.uint8)
    o[...,:3][o[...,3]==0]=0;return o
