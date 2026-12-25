from hero0 import *
WJ={'ren':(138,44),'aria':(112,50),'hana':(110,42),'taro':(133,38),'yuki':(168,40),'daiki':(125,42),'kasumi':(126,50),'rai':(127,44),'kohaku':(124,54),'kage':(140,48),'hayate':(138,44)}
def ubah(a,s,tx,ty,W,H):
    p=a.astype(np.float32);al=p[...,3:]/255;p[...,:3]*=al;M=np.float32([[s,0,tx],[0,s,ty]]);o=cv2.warpAffine(p,M,(W,H),flags=cv2.INTER_CUBIC);A=np.clip(o[...,3:],0,255);c=np.where(A>2,o[...,:3]/np.maximum(A/255,.01),0);return np.concatenate([np.clip(c,0,255),A],-1).astype(np.uint8)
def tajam(a,k=.35):
    b=cv2.GaussianBlur(a[...,:3].astype(np.float32),(0,0),1.1);o=a.copy();e=cv2.erode((a[...,3]>200).astype(np.uint8),np.ones((3,3),np.uint8))>0;c=np.clip(a[...,:3]+(a[...,:3]-b)*k,0,255);o[...,:3][e]=c[e].astype(np.uint8);return o
def kartu(h,s=1.2,fx=122):
    c=berdiri(h);x,y=WJ[h];ty=min(3.,58-y*s) if h not in('kohaku',) else 2.;o=tajam(ubah(c,s,fx-x*s,ty,220,175));return o,(fx,y*s+ty)
def simpan(a,p,q=92):
    Image.fromarray(a).save(p,'WEBP',quality=q,method=6,alpha_quality=100,exact=False)
if __name__=='__main__':
    from zoom import grid
    L=[]
    for h in H11:o,f=kartu(h);print(h,f);im=atas(o,(60,46,84));d=ImageDraw.Draw(im);d.text((3,3),h,fill=(255,255,0),font=fn);L.append(im.resize((440,350),Image.LANCZOS))
    grid(L,'/tmp/z1.png',1800)
