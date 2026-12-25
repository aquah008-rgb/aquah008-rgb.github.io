# cocokkan kartu & gambar toko lama dengan pose 0 strip lama (skala, geser)
import cv2,numpy as np,json,sys
from PIL import Image
from lembar import src
R=json.load(open('/home/claude/putih/r4c.json'))
B=sys.argv[1] if len(sys.argv)>1 else '/home/claude/bak174/'
def atas0(a):return (a[...,:3]*(a[...,3:]/255.)).astype(np.float32)
for n in(sys.argv[2:] or ('ariask','hanask','kohsk')):
    s=np.array(Image.open(B+f'spr/{n}_f.webp').convert('RGBA'));q=src(n+'_f')[0];c=s[:int(q[2]),int(q[0]):int(q[0]+q[1])];g=cv2.cvtColor(atas0(c),cv2.COLOR_RGB2GRAY);R[n]={}
    for d in('card','shop'):
        t=np.array(Image.open(B+f'{d}/{n}.webp').convert('RGBA'));tg=cv2.cvtColor(atas0(t),cv2.COLOR_RGB2GRAY);H,W=tg.shape;best=None
        def err(z):
            k,tx,ty=z;M=np.float32([[k,0,tx],[0,k,ty]]);w=cv2.warpAffine(g,M,(W,H),flags=cv2.INTER_LINEAR);return float(np.minimum(np.abs(w-tg),60).mean())
        y,x=np.where(t[...,3]>40);y0,x0=y.min(),x.min();cy,cx=np.where(c[...,3]>40);C=[]
        for k in np.arange(1.0,1.6,.01):
            for tx in range(-30,60,3):
                C.append((err((k,tx,y0-cy.min()*k)),k,tx,y0-cy.min()*k))
        e,*z=min(C);st=[.006,1.,1.]
        while st[1]>.01:
            ok=False
            for i in range(3):
                for sg in(-1,1):
                    w=list(z);w[i]+=sg*st[i];f=err(w)
                    if f<e:z,e,ok=w,f,True
            if not ok:st=[v*.6 for v in st]
        R[n][d]=[float(v) for v in z]+[W,H];print(n,d,[round(float(v),3) for v in z],(W,H),'sisa',round(e,2))
json.dump(R,open('/home/claude/putih/r4c.json','w'))
