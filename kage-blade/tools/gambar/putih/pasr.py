# cocokkan badan atas rig lari dengan lembar mentah lari
import cv2,numpy as np,json,sys
from PIL import Image
RAW={'ariask':'aria2','hanask':'hana3','kohsk':'koh3','yukisk':'yuki3'}
if len(sys.argv)>1:RAW={k:RAW[k] for k in sys.argv[1:]}
REG={'ariask':(125,15,245,190),'hanask':(95,20,215,190),'kohsk':(95,25,215,185),'yukisk':(105,25,215,180)}  # daerah dada-kepala di rig
R=json.load(open('/home/claude/putih/r4r.json'))
for n in RAW:
    raw=cv2.cvtColor(cv2.imread(f'/home/claude/sheets/{RAW[n]}/run.jpg'),cv2.COLOR_BGR2GRAY).astype(np.float32);g=np.array(Image.open(f'/home/claude/bak174/rig/{n}_g.webp').convert('RGBA'));x0,y0,x1,y1=REG[n];t=g[y0:y1,x0:x1];a=(t[...,3]>250);tg=cv2.cvtColor(t[...,:3],cv2.COLOR_RGB2GRAY).astype(np.float32);tg[~a]=0;m=cv2.erode(a.astype(np.uint8),np.ones((3,3),np.uint8)).astype(np.float32);best=None
    for sc in np.arange(.34,.44,.0025):
        r=cv2.resize(raw,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA);q=cv2.matchTemplate(r,tg,cv2.TM_CCOEFF_NORMED,mask=m);q[~np.isfinite(q)]=0;_,v,_,p=cv2.minMaxLoc(q)
        if best is None or v>best[0]:best=(v,sc,p)
    v,sc,p=best;print(n,'awal',round(v,4),round(sc,3),p,'mentah x',p[0]/sc)
    rb=cv2.GaussianBlur(raw,(0,0),.85)
    # penyempurnaan: X_mentah=(x+tx+.5)/sx-.5
    from itertools import product
    def err(q):
        sx,sy,tx,ty=q;M=np.float32([[1/sx,0,(tx+.5)/sx-.5],[0,1/sy,(ty+.5)/sy-.5]]);w=cv2.warpAffine(rb,M,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP);d=(w-tg)[m>0];d=d-np.median(d);return float(np.mean(np.minimum(np.abs(d),40)))
    q=[sc,sc,float(p[0]),float(p[1])];e=err(q);st=[.004,.004,1.,1.]
    while max(st[2:])>.004:
        ok=False
        for k in range(4):
            for s in(-1,1):
                z=list(q);z[k]+=s*st[k]
                if k<2: # jaga pusat tetap
                    c=[(x1-x0)/2,(y1-y0)/2][k];X=(c+q[2+k])/q[k];z[2+k]=X*z[k]-c
                f=err(z)
                if f<e:q,e,ok=z,f,True
        if not ok:st=[v*.6 for v in st]
    q[2]-=x0;q[3]-=y0;R[n]=[q[0]*1000,q[1]*1000,q[2],q[3]];print('   ',[round(v,3) for v in R[n]],'sisa',round(e,2))
json.dump(R,open('/home/claude/putih/r4r.json','w'))
