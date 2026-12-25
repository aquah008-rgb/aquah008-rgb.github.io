# cocokkan 7 pose strip lama dengan lembar mentah (umum): python3 pas4.py yukisk yuki3
import cv2,numpy as np,json,sys
from PIL import Image
from scipy.optimize import minimize
from lembar import src
n,d=sys.argv[1:3];im0=np.array(Image.open(f'/home/claude/sheets/{d}/fight.jpg').convert('RGB'));im=cv2.GaussianBlur(im0,(0,0),.85).astype(np.float32);a=np.array(Image.open(f'/home/claude/bak175/spr/{n}_f.webp').convert('RGBA'));O=[]
F0=src(n+'_f');sk=None
for i,q in enumerate(F0):
    x,w,h=[int(v) for v in q[:3]];f=a[:h,x:x+w];m=(cv2.erode((f[...,3]>240).astype(np.uint8),np.ones((3,3)))>0);F=f[...,:3].astype(np.float32)
    # tebakan awal: cocokkan setengah atas badan pada beberapa skala
    ys,xs=np.where(m);yb=int(ys.min()+(ys.max()-ys.min())*.55);c=[int(np.percentile(xs[ys<yb],8)),int(ys.min()),int(np.percentile(xs[ys<yb],92)),yb];t=F[c[1]:c[3],c[0]:c[2]];tm=np.repeat(m[c[1]:c[3],c[0]:c[2],None],3,2).astype(np.float32);best=None
    for sc in (np.arange(.36,.66,.01) if sk is None else np.arange(sk-.012,sk+.0121,.004)):
        r=cv2.resize(im0,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA).astype(np.float32);v=cv2.matchTemplate(r,t*tm,cv2.TM_SQDIFF,mask=tm);v[~np.isfinite(v)]=1e18;mn,_,p,_=cv2.minMaxLoc(v)
        if best is None or mn<best[0]:best=(mn,sc,p[0]-c[0],p[1]-c[1])
    _,s0,ox,oy=best;sk=s0
    def E(p):
        sx,sy,tx,ty=p[0]/1000,p[1]/1000,p[2],p[3];M=np.float32([[1/sx,0,(tx+.5)/sx-.5],[0,1/sy,(ty+.5)/sy-.5]]);z=cv2.warpAffine(im,M,(w,h),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP);return float(np.abs(z-F)[m].mean())
    b=None
    for ds in(0,-3,3):
        r=minimize(E,[s0*1000+ds,s0*1000+ds,ox,oy],method='Nelder-Mead',options=dict(initial_simplex=[[s0*1000+ds,s0*1000+ds,ox,oy],[s0*1000+ds+4,s0*1000+ds,ox,oy],[s0*1000+ds,s0*1000+ds+4,ox,oy],[s0*1000+ds,s0*1000+ds,ox+3,oy],[s0*1000+ds,s0*1000+ds,ox,oy+3]],xatol=.02,fatol=.005,maxiter=260))
        if b is None or r.fun<b.fun:b=r
    O.append([round(float(v),4) for v in b.x]);print(i,'awal',round(s0,3),ox,oy,'sisa',round(b.fun,2),O[-1],flush=True)
J=json.load(open('r4.json'));J[n]=O;json.dump(J,open('r4.json','w'))
