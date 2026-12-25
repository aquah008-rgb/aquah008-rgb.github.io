# kaki rig lari Sakura Mandala: tepi lengkap dari lembar mentah
from lari3 import *
import numpy.linalg as la
BAG=dict(q=(233,0,93,102),c=(233,102,67,97),f=(233,199,64,55));X2=93;OF=dict(q=(106,145),c=(150,199),f=(180,260))
def kaki(g):
    n='hanask';L=Lembar(n,berkas='run',pd=PDR[n]);k,l,st,_=cv2.connectedComponentsWithStats(L.body.astype(np.uint8),connectivity=8);x,y=TI[n];M=l==l[y,x];o=tulis(susun(L,0,M),PR[n],330,340);g=g.copy()
    a=g[:,233:233+X2].astype(np.float32);b=g[:,233+X2:233+2*X2].astype(np.float32);m=(a[...,3]>250)&(b[...,3]>250);C=la.lstsq(np.c_[a[m][:,:3],np.ones(int(m.sum()))],b[m][:,:3],rcond=None)[0]
    for k_ in'qcf':
        x,y,w,h=BAG[k_];t=g[y:y+h,x:x+w].copy();r=o[OF[k_][1]:OF[k_][1]+h,OF[k_][0]:OF[k_][0]+w];yy,xx=np.mgrid[0:h,0:w].astype(np.float32);A=cv2.dilate((t[...,3]>90).astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7)))>0
        if k_=='c':Z=(yy>=23)&(yy<=76)&~((xx<12)&(yy<34))
        if k_=='f':Z=(yy>=17)|((yy>=13)&(xx>19))
        if k_=='q':Z=pol((h,w),[(52,54),(60,51.5),(67,50),(84,60),(84,66),(72,70),(66,80),(58,90),(50,90),(47,83),(47.5,73),(52,66)])
        # tepi lama yang bergerigi dibuang dulu di zona ini, lalu diisi potongan mentah
        n_=np.where((Z&A)[...,None],r,t);n_=np.where((Z&~A)[...,None],0,n_).astype(np.uint8);g[y:y+h,x:x+w]=n_
        d=n_.astype(np.float32);d[...,:3]=np.clip(np.c_[d[...,:3].reshape(-1,3),np.ones(h*w)]@C,0,255).reshape(h,w,3);q=g[y:y+h,x+X2:x+X2+w];q[Z]=d.round().astype(np.uint8)[Z];g[y:y+h,x+X2:x+X2+w]=q
    return g
if __name__=='__main__':
    from daftar import atas
    g=np.array(Image.open('/home/claude/bak174/rig/hanask_g.webp').convert('RGBA'));k=kaki(g);S=[atas(g[:,228:],(165,180,190)),atas(k[:,228:],(165,180,190))];W=S[0].width;I=Image.new('RGB',(W*2+4,g.shape[0]));I.paste(S[0],(0,0));I.paste(S[1],(W+4,0));I.resize((I.width*4,I.height*4),Image.LANCZOS).save('/tmp/z3.png')
