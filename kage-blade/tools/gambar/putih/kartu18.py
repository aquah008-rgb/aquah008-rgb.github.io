# kartu kecil dan gambar toko 18 skin: dirender dari pose siaga yang sama dengan pertarungan
import json,re,sys
from kartu3 import render
from kupas import *
from susun3 import src
import pickle,os
C=json.load(open('/home/claude/putih/r4c18.json'));H=300
def dasar(n):
    f=f'/tmp/pisah_{n}.pkl';L=Lembar(n);M,isi,*_=pickle.load(open(f,'rb'));return susun(L,0,M[0],isi[0],np.any([M[j] for j in range(1,7)],0))
def cincin(W,H,cx,cy,Rin):
    """mahkota gerhana emas dari poster Kuroya (separuh atas, separuh bawah diputar 180 derajat)"""
    im=cv2.cvtColor(cv2.imread('/home/claude/sheets/kur5/full.jpg'),cv2.COLOR_BGR2RGB)[40:1040,360:1362].astype(np.float32);X,Y,R0=857.5-360.,532.5-40.,259.5;h,w=im.shape[:2];yy,xx=np.mgrid[0:h,0:w].astype(np.float32);im=np.where((yy<=Y)[...,None],im,cv2.warpAffine(im,np.float32([[-1,0,2*X],[0,-1,2*Y]]),(w,h),flags=cv2.INTER_LINEAR));r=np.hypot(xx-X,yy-Y);mx=im.max(2);a=np.clip((mx-14)/205,0,1)*np.clip((r-R0*.86)/18,0,1)*np.clip((500-r)/24,0,1);u=im/np.maximum(mx[...,None],1)*255;P=np.dstack([u*a[...,None],a*255]).astype(np.float32);k=Rin/R0;SS=3;M=np.float32([[1/(k*SS),0,X-cx/k+(.5/SS-.5)/k],[0,1/(k*SS),Y-cy/k+(.5/SS-.5)/k]]);c=cv2.warpAffine(P,M,(W*SS,H*SS),flags=cv2.INTER_AREA|cv2.WARP_INVERSE_MAP) if False else cv2.warpAffine(cv2.GaussianBlur(P,(0,0),max(.01,.32/k/SS)),M,(W*SS,H*SS),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP);return cv2.resize(c,(W,H),interpolation=cv2.INTER_AREA)
def buat(n,FCZ,log=True):
    P=dasar(n);q=src(n+'_f')[0];k,tx,ty=C[n];R={'card':render(P,PAS[n][0],k,tx,ty,220,175)}
    # kotak badan pada ukuran strip
    big=render(P,PAS[n][0],1,60,60,int(q[1])+120,int(q[2])+120);y,x=np.where(big[...,3]>24);x0,x1,y0,y1=x.min()-60,x.max()+1-60,y.min()-60,y.max()+1-60;ks=(H-1.5)/(y1-y0);W=int(np.ceil((x1-x0)*ks))+3;sx,sy=1.5-x0*ks,.8-y0*ks;R['shop']=render(P,PAS[n][0],ks,sx,sy,W,H);fx=((FCZ[n][0]-tx)/k*ks+sx)/W
    if n=='kuysk':
        hx,hy=(FCZ[n][0]-tx)/k,(FCZ[n][1]-ty)/k-2;ri=51.;up=ri*480/259.5-hy;ks=(H-2)/(y1+up);sx,sy=1.5-x0*ks,1+up*ks;W=int(np.ceil((x1-x0)*ks))+3;b=render(P,PAS[n][0],ks,sx,sy,W,H).astype(np.float32);g=cincin(W,H,hx*ks+sx,hy*ks+sy,ri*ks);A=b[...,3:]/255;G=g[...,3:]/255;O=A+G*(1-A);c=np.where(O>0,(b[...,:3]*A+g[...,:3]*(1-A))/np.maximum(O,1e-3),0);R['shop']=np.dstack([c,O*255]).round().clip(0,255).astype(np.uint8);R['shop'][R['shop'][...,3]<4]=0;fx=(hx*ks+sx)/W
    if log:print(n,'toko',(W,H),'skala',round(ks,3),'wajah',round(fx,3),flush=True)
    return R,round(float(fx),3)
if __name__=='__main__':
    from daftar import atas
    from zoom import grid
    from semua import SK
    s=open('/home/claude/index_v175.html').read();i=s.index('const FCZ={');FCZ={a:[int(v) for v in b.split(',')] for a,b in re.findall(r'(\w+):\[([\d,]+)\]',s[i:s.index('};',i)])};A=[];B=[];X={}
    for n in(sys.argv[1:] or SK):
        R,X[n]=buat(n,FCZ)
        for d in R:Image.fromarray(R[d]).save(f'/tmp/{d}18_{n}.png')
        a=atas(R['card'],(70,80,100));A.append(a.resize((round(a.width*1.75),round(a.height*1.75)),Image.LANCZOS));b=atas(R['shop'],(70,80,100));B.append(b.resize((round(b.width*1.35),round(b.height*1.35)),Image.LANCZOS))
    json.dump(X,open('/home/claude/putih/afx18.json','w'));grid(A,'/tmp/z2.png',2000);grid(B,'/tmp/z3.png',2000)
