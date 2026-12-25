# perbaiki tangan Kohaku & pedang Jenderal yang terpotong ke bingkai sebelah
from kotak import *
from petir import pol,seg
def sel(o,q):x,w,h=int(round(q[0])),int(round(q[1])),int(round(q[2]));return o[:h,x:x+w].copy()
def susun(fr):
    W=sum(f.shape[1]+2 for f in fr)-2;H=max(f.shape[0] for f in fr);o=np.zeros((H,W,4),np.uint8);x=0;X=[]
    for f in fr:o[:f.shape[0],x:x+f.shape[1]]=f;X.append(x);x+=f.shape[1]+2
    return o,X
def kohaku(o):
    M_=src('kohaku_f');F=[sel(o,q) for q in M_];a,b=F[2],F[3]
    H_,W_=b.shape[:2];yy,xx=np.mgrid[0:H_,0:W_].astype(np.float32)
    cin=np.hypot(xx-24.3,yy-102.3)<=4.9;fist=pol(b.shape[:2],[(0,96),(5,96),(11,97),(15,101),(19,104),(19,107),(16,111),(11,115),(0,116)])|cin
    n=np.zeros((a.shape[0],a.shape[1]+30,4),np.uint8);n[:,:a.shape[1]]=a;m=np.zeros_like(b);m[fist]=b[fist]
    dx,dy=209,2;hh=min(b.shape[0],n.shape[0]-dy);p=m[:hh,:30];r=n[dy:dy+hh,dx:dx+30];al=p[...,3:]/255.;r[...,:3]=(p[...,:3]*al+r[...,:3]*(1-al)).astype(np.uint8);r[...,3]=np.maximum(r[...,3],p[...,3])
    # ekor di balik tangan: isi dari kanan, garis tepi disambung dari atas ke bawah
    z=pol(b.shape[:2],[(0,91),(30,91),(31,108),(26,110),(22,117),(14,121),(0,121)]);b2=b.copy();b2[z]=0
    tepi=lambda y:int(np.argmax(b[y,:60,3]>140));y0,y1=88,122;x0,x1=tepi(y0),tepi(y1);gar=b[y1,x1:x1+2,:3].min(0)
    print('tepi ekor',x0,x1)
    for y in range(89,122):
        t=(y-y0)/(y1-y0);xl=x0+(x1-x0)*t+1.2*np.sin(np.pi*t);xs=np.where(z[y])[0]
        if not len(xs):continue
        xr=xs.max()+1
        for x in xs:
            if x<xl-1:continue
            u=(x/5.5+.3)%1;yz=int(np.clip(round(y+(abs(u-.5)*4-1)*5.5),88,122));zr=np.where(z[yz])[0];xq=(zr.max()+1) if len(zr) else xr;c=b[yz,xq:xq+3,:3].mean(0)
            f=np.clip((x-xl+1),0,1);g=np.clip((x-xl-1.2)/1.2,0,1);sh=.86+.14*np.clip((x-xl)/12,0,1);b2[y,x,:3]=np.clip(gar*(1-g)+c*sh*g,0,255);b2[y,x,3]=int(255*f)
    q=b2.copy();q[...,:3]=cv2.GaussianBlur(b2[...,:3],(3,3),0);zi=z&(xx>16);b2[zi]=np.where((b2[...,3:]>250),q,b2)[zi]
    F[2],F[3]=n,b2
    return susun(F),F
def jenderal(o):
    M_=src('gen_f');F=[sel(o,q) for q in M_];a,b=F[0],F[1]
    bl=pol(b.shape[:2],[(0,222),(10,229),(30,241),(50,254),(60,260),(70,266),(80,271),(90,277),(100,282),(110,287),(120,291),(128,294),(140,296),(140,303),(130,305),(120,304),(110,300),(100,296),(90,291),(80,286),(70,281),(60,275),(50,269),(40,263),(30,257),(20,251),(10,244),(0,238)])
    n=np.zeros((max(a.shape[0],298),a.shape[1]+141,4),np.uint8);n[:a.shape[0],:a.shape[1]]=a;m=np.zeros_like(b);m[bl]=b[bl]
    # singkirkan bagian kaki yang ikut: hanya piksel abu/perak/emas pucat
    dx,dy=a.shape[1],-36;ys,xs=np.where(bl&(m[...,3]>20)&(np.arange(b.shape[1])[None]<141));n[ys+dy,xs+dx]=m[ys,xs]
    kaki=pol(b.shape[:2],[(63,250),(94,268),(89,276),(87,292),(87,298),(71,298),(69,284),(66,268)]);b2=b.copy();b2[bl]=0;t=(bl&kaki).astype(np.uint8)
    f=cv2.inpaint(cv2.cvtColor(b[...,:3],cv2.COLOR_RGB2BGR),((bl|((b[...,3]<90)))&kaki).astype(np.uint8),5,cv2.INPAINT_TELEA);f=cv2.cvtColor(f,cv2.COLOR_BGR2RGB);yk=np.arange(b.shape[0])[:,None]*np.ones((1,b.shape[1]));dk=np.stack([np.clip(30+(yk-262)*.35,26,42)]*3,-1);mix=np.minimum(f,58)*.35+dk*.65;b2[t>0,:3]=mix[t>0].astype(np.uint8);b2[t>0,3]=255
    F[0],F[1]=n,b2;return susun(F),F
def raja(o):
    q=src('king_f')[4];x,w,h=int(round(q[0])),int(round(q[1])),int(round(q[2]));o=o.copy();c=o[:h,x:x+w];n,l,st,_=cv2.connectedComponentsWithStats((c[...,3]>12).astype(np.uint8),connectivity=8)
    for i in range(1,n):
        if st[i][1]>300 and st[i][4]<900 and st[i][0]<70:c[l==i]=0
    return o
if __name__=='__main__':
    from zoom import grid
    _,o=garap('kohaku_f','/home/claude/bak173/');(s,X),F=kohaku(o);print(s.shape,X)
    L=[]
    for f in F[2:4]:im=atas(f,(28,20,40));L.append(im.resize((im.width*3,im.height*3),Image.LANCZOS))
    grid(L,'/tmp/z1.png',1600)
