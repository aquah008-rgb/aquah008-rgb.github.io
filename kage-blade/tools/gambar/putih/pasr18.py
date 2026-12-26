# cocokkan badan atas rig lari 18 skin dengan lembar mentah lari (skala dan letak)
import cv2,numpy as np,json,sys
from PIL import Image
from semua import SK
G=json.load(open('/home/claude/putih/rigmeta.json'));F='/home/claude/putih/r4r.json'
def fit(n):
    raw=cv2.cvtColor(cv2.imread(f'/home/claude/sheets/{SK[n]}/run.jpg'),cv2.COLOR_BGR2GRAY).astype(np.float32);g=np.array(Image.open(f'/home/claude/bak176/rig/{n}_g.webp').convert('RGBA'));tx_,ty_,tw,th,ax,ay=G[n]['t'];x0,y0,x1,y1=int(max(0,ax-45)),12,int(min(tw,ax+80)),int(ay+8);t=g[y0:y1,x0:x1];a=(t[...,3]>250);tg=cv2.cvtColor(t[...,:3],cv2.COLOR_RGB2GRAY).astype(np.float32);tg[~a]=0;m=cv2.erode(a.astype(np.uint8),np.ones((3,3),np.uint8)).astype(np.float32);best=None
    for sc in np.arange(.32,.66,.005):
        r=cv2.resize(raw,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA);r=r[:,:int(r.shape[1]*.42)]
        if r.shape[0]<tg.shape[0]+2 or r.shape[1]<tg.shape[1]+2:continue
        q=cv2.matchTemplate(r,tg,cv2.TM_CCOEFF_NORMED,mask=m);q[~np.isfinite(q)]=0;_,v,_,p=cv2.minMaxLoc(q)
        if best is None or v>best[0]:best=(v,sc,p)
    v,sc,p=best;rb=cv2.GaussianBlur(raw,(0,0),.85)
    def err(q):
        sx,sy,tx,ty=q;M=np.float32([[1/sx,0,(tx+.5)/sx-.5],[0,1/sy,(ty+.5)/sy-.5]]);w=cv2.warpAffine(rb,M,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP);d=(w-tg)[m>0];d=d-np.median(d);return float(np.mean(np.minimum(np.abs(d),40)))
    q=[sc,sc,float(p[0]),float(p[1])];e=err(q);st=[.004,.004,1.,1.]
    while max(st[2:])>.004:
        ok=False
        for k in range(4):
            for s in(-1,1):
                z=list(q);z[k]+=s*st[k]
                if k<2:c=[(x1-x0)/2,(y1-y0)/2][k];X=(c+q[2+k])/q[k];z[2+k]=X*z[k]-c
                f=err(z)
                if f<e:q,e,ok=z,f,True
        if not ok:st=[v_*.6 for v_ in st]
    q[2]-=x0;q[3]-=y0;return n,[q[0]*1000,q[1]*1000,q[2],q[3]],round(v,3),round(e,2)
if __name__=='__main__':
    from multiprocessing import Pool
    ns=sys.argv[1:] or list(SK);R=json.load(open(F))
    with Pool(2) as P:
        for n,q,v,e in P.imap(fit,ns):R[n]=q;print(n,[round(z,2) for z in q],'cocok',v,'sisa',e,'mentah x',round(q[2]/q[0]*1000),flush=True)
    json.dump(R,open(F,'w'))
