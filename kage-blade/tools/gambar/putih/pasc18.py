# cocokkan kartu lama 18 skin dengan pose 0 strip lama (skala, geser) supaya kartu baru sama komposisinya
import cv2,numpy as np,json,sys
from PIL import Image
from lembar import src
from semua import SK
B='/home/claude/bak176/';F='/home/claude/putih/r4c18.json'
def atas0(a):return (a[...,:3]*(a[...,3:]/255.)).astype(np.float32)
def fit(n):
    s=np.array(Image.open(B+f'spr/{n}_f.webp').convert('RGBA'));q=src(n+'_f')[0];c=s[:int(q[2]),int(q[0]):int(q[0]+q[1])];g=cv2.cvtColor(atas0(c),cv2.COLOR_RGB2GRAY);t=np.array(Image.open(B+f'card/{n}.webp').convert('RGBA'));tg=cv2.cvtColor(atas0(t),cv2.COLOR_RGB2GRAY);H,W=tg.shape
    def err(z,h=1):
        k,tx,ty=z;w=cv2.warpAffine(g,np.float32([[k,0,tx],[0,k,ty]]),(W,H),flags=cv2.INTER_LINEAR);return float(np.minimum(np.abs(w-tg),60).mean())
    C=[]
    for k in np.arange(.9,1.75,.0125):
        r=cv2.resize(g,None,fx=k,fy=k);P=cv2.copyMakeBorder(r,12,H,70,W,cv2.BORDER_CONSTANT)[:170,:W+160];m=cv2.matchTemplate(P,tg[:150],cv2.TM_CCOEFF_NORMED);m[~np.isfinite(m)|(m>1.001)]=-1;_,v,_,l=cv2.minMaxLoc(m);C.append((-v,k,float(70-l[0]),float(12-l[1])))
    _,*z=min(C);e=err(z);st=[.006,1.,1.]
    while st[1]>.01:
        ok=False
        for i in range(3):
            for sg in(-1,1):
                w=list(z);w[i]+=sg*st[i];f=err(w)
                if f<e:z,e,ok=w,f,True
        if not ok:st=[v*.6 for v in st]
    return n,[float(v) for v in z],round(e,2)
if __name__=='__main__':
    from multiprocessing import Pool
    R={}
    with Pool(2) as P:
        for n,z,e in P.imap(fit,list(SK)):R[n]=z;print(n,[round(v,3) for v in z],'sisa',e,flush=True)
    json.dump(R,open(F,'w'))
