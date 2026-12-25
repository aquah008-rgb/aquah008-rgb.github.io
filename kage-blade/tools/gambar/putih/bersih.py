# pembersih sisa latar putih: warna putih dipisah dari tepi gambar, ukuran gambar tidak berubah
import numpy as np,cv2
from PIL import Image
K8=np.ones((3,3),np.uint8);K4=np.array([[0,1,0],[1,1,1],[0,1,0]],np.uint8)
def tumbuh(m,boleh,n):
    m=m.copy()
    for _ in range(n):
        b=(cv2.dilate(m.astype(np.uint8),K4)>0)&boleh
        if (b|m).sum()==m.sum():break
        m|=b
    return m
def hapus(a,seed,mode='g',T=90,R=14,rF=3,nz=8):
    """a RGBA uint8, seed mask bool. mode g: tepi bergaris, k: cahaya/efek"""
    rgb=a[...,:3].astype(np.float32);al=a[...,3].astype(np.float32);d=255-rgb.min(2);d[al<8]=0
    if mode=='g':
        inti=tumbuh(seed,(d<=17)&(al>8),4);w=np.ones(d.shape,np.float32);reg=inti;aT=np.zeros(d.shape,np.float32)
    else:
        boleh=(d<T)&(al>8);dist=cv2.distanceTransform((~seed).astype(np.uint8),cv2.DIST_L2,5);reg=tumbuh(seed,boleh&(dist<=R),R*2);w=np.clip((R-dist)/(R*.4),0,1).astype(np.float32);aT=np.clip((d-3)/(T-3),0,1)
    # jalur tepi: naik terus menuju garis
    band=np.zeros(d.shape,bool);cur=reg.copy();lev=np.where(reg,d,1e9).astype(np.float32)
    for _ in range(3 if mode=='g' else 2):
        mn=cv2.erode(lev,K8);q=(~cur)&(al>8)&(d>=mn-5)&(mn<1e8);
        band|=q;cur|=q;lev=np.where(q,d,lev).astype(np.float32)
    dF=cv2.dilate(np.where(al>8,d,0).astype(np.float32),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*rF+1,2*rF+1)))
    aF=np.clip((d-nz)/np.maximum(dF-nz,24),0,1)
    A=np.ones(d.shape,np.float32)
    if mode=='g':A[reg]=np.where(d[reg]<=17,0,aF[reg]);A[band]=aF[band]
    else:
        A[reg]=np.minimum(aT[reg],np.maximum(aF[reg],aT[reg]*.85));A[band]=np.maximum(aF[band],0);A=1-(1-A)*np.where(cur,w,0)
    ch=cur&(A<.995);A3=np.maximum(A,.02)[...,None];un=np.clip(255-(255-rgb)/A3,0,255)
    o=a.copy();o[...,:3][ch]=un[ch].round().astype(np.uint8);na=al*A;na[na<6]=0;o[...,3]=np.where(ch,na,al).round().astype(np.uint8)
    o[...,:3][o[...,3]==0]=0
    return o
