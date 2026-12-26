# kaki rig lari 18 skin: tepi diambil dari lembar mentah (bersih), bagian yang tertutup badan/pedang dan sendi bundar tetap yang lama
import sys
from lari18 import *
import numpy.linalg as la
def cocok(o,t):
    m=(t[...,3]>250).astype(np.float32);m=cv2.erode(m,np.ones((3,3)));a=o[...,3:].astype(np.float32)/255;O=(o[...,:3].astype(np.float32)*a);T=t[...,:3].astype(np.float32)*m[...,None];c=cv2.matchTemplate(O,T,cv2.TM_SQDIFF,mask=np.dstack([m]*3))/max(m.sum()*3,1);v,_,l,_=cv2.minMaxLoc(c);return v**.5,l
def kaki(n,g,o,torso,log=True):
    """g: rig lama RGBA; o: pose utuh (berpad) dari lembar mentah; torso: hasil badan (berpad)"""
    g=g.copy();R=G[n];x2=int(R['x2']);rk,ra=R['rk'],R['ra'];x0=int(R['q'][0]);a=g[:,x0:x0+x2].astype(np.float32);b=g[:,x0+x2:x0+2*x2].astype(np.float32);w_=min(a.shape[1],b.shape[1]);a,b=a[:,:w_],b[:,:w_];m=(a[...,3]>250)&(b[...,3]>250);C=la.lstsq(np.c_[a[m][:,:3],np.ones(int(m.sum()))],b[m][:,:3],rcond=None)[0];Q=[]
    P=0;O=o;TO=np.zeros_like(o);TO[:torso.shape[0],:torso.shape[1]]=torso;t_,q_,c_,f_=R['t'],R['q'],R['c'],R['f'];Oq=(t_[4]-q_[4],t_[5]-q_[5]);Oc=(Oq[0]+q_[6]-c_[4],Oq[1]+q_[7]-c_[5]);Of=(Oc[0]+c_[6]-f_[4],Oc[1]+c_[7]-f_[5]);OF=dict(q=Oq,c=Oc,f=Of)
    for k_ in'qcf':
        q=R[k_];x,y,w,h=[int(v) for v in q[:4]];t=g[y:y+h,x:x+w].copy();ox,oy=[int(round(v))+PAD for v in OF[k_]];r=O[oy:oy+h,ox:ox+w];mm=(t[...,3]>250)&(r[...,3]>250);v=float(np.sqrt(np.mean((t[mm][:,:3].astype(np.float32)-r[mm][:,:3])**2)));s_=TO[oy:oy+h,ox:ox+w];Q.append((k_,round(float(v),1),(ox-PAD,oy-PAD)));yy,xx=np.mgrid[0:h,0:w].astype(np.float32);A=t[...,3]>90;E5=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7));A2=cv2.dilate(A.astype(np.uint8),E5)>0;I=cv2.erode(A.astype(np.uint8),E5)>0;d=lambda i:np.hypot(xx-q[i],yy-q[i+1])
        Z=A2&~I&~(cv2.dilate((s_[...,3]>40).astype(np.uint8),np.ones((3,3),np.uint8))>0)
        jauh=lambda i,rr:np.where(A,d(i)>rr+1.5,d(i)>rr+7.5)
        if k_=='q':Z&=False
        if k_=='c':Z&=jauh(4,rk)&jauh(6,ra)
        if k_=='f':Z&=jauh(4,ra)
        nt=np.where(Z[...,None],r,t).astype(np.uint8);aa=nt[...,3].astype(np.float32);gb=cv2.GaussianBlur(aa,(0,0),.9);nt[...,3]=np.where(aa>0,np.minimum(aa,np.clip((gb-60)*1.75,0,255)),0).astype(np.uint8) if k_=='q' else nt[...,3];k,l,st,_=cv2.connectedComponentsWithStats((nt[...,3]>40).astype(np.uint8),connectivity=8)
        if k>2:
            ut=1+int(np.argmax(st[1:,4]));nt[(l>0)&(l!=ut)]=0
        if n=='ginsk' and k_=='c':nt[(d(4)>24.3)&(yy<50.5)&(xx>31)]=0 # sudut lutut membulat
        g[y:y+h,x:x+w]=nt;e=nt.astype(np.float32);e[...,:3]=np.clip(np.c_[e[...,:3].reshape(-1,3),np.ones(h*w)]@C,0,255).reshape(h,w,3);f=g[y:y+h,x+x2:x+x2+w].copy();u=Z[:f.shape[0],:f.shape[1]];f[u]=e.round().astype(np.uint8)[:f.shape[0],:f.shape[1]][u];f[...,3]=np.minimum(f[...,3],nt[:f.shape[0],:f.shape[1],3]) if k_=='q' else f[...,3];f[nt[:f.shape[0],:f.shape[1],3]==0]=0;g[y:y+h,x+x2:x+x2+w]=f
    if log:print(n,Q,flush=True)
    return g
def utuh(n,W,H):
    """pose lari 0 utuh pada kanvas lebih besar (untuk betis dan telapak)"""
    L=Lembar(n,berkas='run',pd=[PDR[n]] if n in PDR else [[]],gelap_=GELAPR.get(n,()));k,l,st,_=cv2.connectedComponentsWithStats(L.body.astype(np.uint8),connectivity=8);sx,sy,tx,ty=PR[n][0]/1000,PR[n][1]/1000,PR[n][2],PR[n][3];t=G[n]['t'];x,y=int((t[4]+10+tx)/sx),int((t[5]-40+ty)/sy);P=susun(L,0,l==l[y,x]);return tulis(P,PR[n],W,H,dx=PAD,dy=PAD)
def rig(n):
    import pickle,os
    f=f'/tmp/lb_{n}.pkl'
    if not os.path.exists(f):L,old,o=badan(n);pickle.dump((old,o),open(f,'wb'))
    old,o=pickle.load(open(f,'rb'));s=selesai(n,old,o);O2=utuh(n,s.shape[1]+90,s.shape[0]+90);g=np.array(Image.open(f'/home/claude/bak176/rig/{n}_g.webp').convert('RGBA'));t=G[n]['t'];w,h=int(t[2]),int(t[3]);k=kaki(n,g,O2,s);k[:h,:w]=s[PAD:PAD+h,PAD:PAD+w];return g,k
if __name__=='__main__':
    from daftar import atas
    from zoom import grid
    L=[];z=float(sys.argv[2])
    for n in sys.argv[3:]:
        g,k=rig(n);x0=int(G[n]['q'][0])
        for i in(g,k):v=atas(i[:,x0:x0+int(G[n]['x2'])],(196,204,208));L.append(v.resize((round(v.width*z),round(v.height*z)),Image.LANCZOS))
    grid(L,sys.argv[1],2000)
