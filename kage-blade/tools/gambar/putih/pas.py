import cv2,numpy as np,json
from PIL import Image
from scipy.optimize import minimize
from lembar import src
RAW={'ariask':'aria2','hanask':'hana3','kohsk':'koh3'};R0=json.load(open('r3.json'));out={}
AW={'ariask':{4:(.487,719,232),5:(.492,894,261)}}
for n in RAW:
    im=cv2.GaussianBlur(np.array(Image.open('/home/claude/sheets/'+RAW[n]+'/fight.jpg').convert('RGB')),(0,0),.85).astype(np.float32);a=np.array(Image.open('/home/claude/bak174/spr/'+n+'_f.webp').convert('RGBA'));O=[]
    for i,q in enumerate(src(n+'_f')):
        x,w,h=[int(v) for v in q[:3]];f=a[:h,x:x+w];m=cv2.erode((f[...,3]>240).astype(np.uint8),np.ones((3,3)))>0;F=f[...,:3].astype(np.float32);s0=R0[n]['s'];ox,oy=R0[n]['o'][i]
        if i in AW.get(n,{}):s0,ox,oy=AW[n][i]
        def E(p):
            sx,sy,tx,ty=p[0]/1000,p[1]/1000,p[2],p[3];M=np.float32([[1/sx,0,(tx+.5)/sx-.5],[0,1/sy,(ty+.5)/sy-.5]]);c=cv2.warpAffine(im,M,(w,h),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP);return float(np.abs(c-F)[m].mean())
        best=None
        for ds in(0,-3,3):
            r=minimize(E,[s0*1000+ds,s0*1000+ds,ox-ds*ox/(s0*1000)*-1*0,oy],method='Nelder-Mead',options=dict(initial_simplex=[[s0*1000+ds,s0*1000+ds,ox,oy],[s0*1000+ds+4,s0*1000+ds,ox,oy],[s0*1000+ds,s0*1000+ds+4,ox,oy],[s0*1000+ds,s0*1000+ds,ox+3,oy],[s0*1000+ds,s0*1000+ds,ox,oy+3]],xatol=.02,fatol=.005,maxiter=260))
            if best is None or r.fun<best.fun:best=r
        O.append([round(float(v),4) for v in best.x]);print(n,i,round(best.fun,2),O[-1],flush=True)
    out[n]=O
json.dump(out,open('r4.json','w'))
