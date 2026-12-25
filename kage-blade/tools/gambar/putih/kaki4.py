# kaki rig lari Arctic Polaris: tepi lengkap dari lembar mentah
from lari3 import *
import numpy.linalg as la
N='yukisk';BAG=dict(q=(239,0,99,109),c=(239,109,76,105),f=(239,214,70,57));X2=99;OF=dict(q=(106,148),c=(149,200),f=(182,263))
def kaki(g):
    L=Lembar(N,berkas='run',pd=PDR[N]);k,l,st,_=cv2.connectedComponentsWithStats(L.body.astype(np.uint8),connectivity=8);x,y=TI[N];M=l==l[y,x];o=tulis(susun(L,0,M),PR[N],350,350);g=g.copy();x0=BAG['q'][0]
    a=g[:,x0:x0+X2].astype(np.float32);b=g[:,x0+X2:x0+2*X2].astype(np.float32);m=(a[...,3]>250)&(b[...,3]>250);C=la.lstsq(np.c_[a[m][:,:3],np.ones(int(m.sum()))],b[m][:,:3],rcond=None)[0]
    for k_ in'qcf':
        x,y,w,h=BAG[k_];t=g[y:y+h,x:x+w].copy();r=o[OF[k_][1]:OF[k_][1]+h,OF[k_][0]:OF[k_][0]+w];yy,xx=np.mgrid[0:h,0:w].astype(np.float32);A=cv2.dilate((t[...,3]>90).astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7)))>0
        if k_=='c':Z=((yy>=30)&(yy<=80)&~((xx<13)&(yy<40)))|((xx>=30)&(yy>=9)&(yy<=80))
        if k_=='f':Z=(yy>=24)|((yy>=15)&(xx>24))
        if k_=='q':Z=pol((h,w),[(60,42),(66,42),(80,46),(88,58),(89,65),(82,68),(74,62),(60,54)])
        n_=np.where((Z&A)[...,None],r,t);n_=np.where((Z&~A)[...,None],0,n_).astype(np.uint8);g[y:y+h,x:x+w]=n_
        d=n_.astype(np.float32);d[...,:3]=np.clip(np.c_[d[...,:3].reshape(-1,3),np.ones(h*w)]@C,0,255).reshape(h,w,3);q=g[y:y+h,x+X2:x+X2+w];q[Z]=d.round().astype(np.uint8)[Z];g[y:y+h,x+X2:x+X2+w]=q
    return g
if __name__=='__main__':
    from daftar import atas
    g=np.array(Image.open('/home/claude/bak175/rig/yukisk_g.webp').convert('RGBA'));k=kaki(g);S=[atas(g[:,234:],(165,180,190)),atas(k[:,234:],(165,180,190))];W=S[0].width;I=Image.new('RGB',(W*2+4,g.shape[0]));I.paste(S[0],(0,0));I.paste(S[1],(W+4,0));I.resize((I.width*4,I.height*4),Image.LANCZOS).save('/tmp/z3.png')
