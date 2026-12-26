# isi bagian badan yang tertutup senjata pose lain: cari bagian yang sama di pose lain (putar/skala), luruskan tepinya, lalu tempel halus
import cv2,numpy as np
K3=np.ones((3,3),np.uint8)
def _put(im,th,sc,W,H,fl=cv2.INTER_LINEAR):
    h,w=im.shape[:2];c,s=np.cos(np.radians(th))*sc,np.sin(np.radians(th))*sc;M=np.float32([[c,-s,0],[s,c,0]]);P=np.float32([[0,0],[w,0],[0,h],[w,h]]);Q=P@M[:,:2].T;mn=Q.min(0);M[:,2]=-mn;sz=np.ceil(Q.max(0)-mn).astype(int);return cv2.warpAffine(im,M,(int(sz[0]),int(sz[1])),flags=fl),M
GM=np.power(np.arange(256)/255.,.6).astype(np.float32)
def fitur(im,m,cocok=False):
    """cocok=True: warna gelap diterangkan supaya garis pada baju hitam ikut menentukan"""
    a=m.astype(np.float32);return np.dstack([(GM[im] if cocok else im.astype(np.float32)/255)*a[...,None],a*.6])
def cari(im,F,know,hole,src,ths,scs,roi,acu=None,bawah=2,beri=3):
    """F: fitur tujuan (raw), know/hole mask raw, src: daftar (fitur,valid,x0,y0,nama). kembali daftar kandidat (biaya,pose,th,sc,matrik raw sumber->tujuan)"""
    x0,y0,x1,y1=roi;f=1/bawah;T=cv2.resize(F[y0:y1,x0:x1],None,fx=f,fy=f,interpolation=cv2.INTER_AREA);k=(cv2.resize(know[y0:y1,x0:x1].astype(np.float32),(T.shape[1],T.shape[0]),interpolation=cv2.INTER_AREA)>.9).astype(np.float32);ho=cv2.resize(hole[y0:y1,x0:x1].astype(np.float32),(T.shape[1],T.shape[0]),interpolation=cv2.INTER_AREA)
    # bobot: dekat lubang lebih penting
    d=cv2.distanceTransform((ho<.5).astype(np.uint8),cv2.DIST_L2,5);w=k*np.exp(-d/(26*f));R=[]
    if w.sum()<20:return R
    m4=np.dstack([w]*4)
    for Fs,V,sx,sy,nm in src:
        if acu is not None: # cukup cari di sekitar letak wajar
            q=acu[1][nm];r=acu[2]+110+max(x1-x0,y1-y0)*.6;h_,w_=Fs.shape[:2];a0,b0,a1,b1=int(max(0,q[0]-r-sx)),int(max(0,q[1]-r-sy)),int(min(w_,q[0]+r-sx)),int(min(h_,q[1]+r-sy));a0-=a0%bawah;b0-=b0%bawah
            if a1-a0<40 or b1-b0<40:continue
            Fs,V,sx,sy=Fs[b0:b1,a0:a1],V[b0:b1,a0:a1],sx+a0,sy+b0
        Fh=cv2.resize(Fs,None,fx=f,fy=f,interpolation=cv2.INTER_AREA);Vh=cv2.resize(V.astype(np.float32),(Fh.shape[1],Fh.shape[0]),interpolation=cv2.INTER_AREA)
        for sc in scs:
            for th in ths:
                G,M=_put(Fh,th,sc,0,0);Vr,_=_put(Vh,th,sc,0,0);p=T.shape[0],T.shape[1];G=cv2.copyMakeBorder(G,p[0]//2,p[0]//2,p[1]//2,p[1]//2,cv2.BORDER_CONSTANT,value=(0,0,0,0));Vr=cv2.copyMakeBorder(Vr,p[0]//2,p[0]//2,p[1]//2,p[1]//2,cv2.BORDER_CONSTANT,value=1)
                if G.shape[0]<p[0] or G.shape[1]<p[1]:continue
                c=cv2.matchTemplate(G,T,cv2.TM_SQDIFF,mask=m4)/w.sum();b=cv2.matchTemplate(1-Vr,(ho+w*.5).astype(np.float32),cv2.TM_CCORR)/max(ho.sum(),1);a=cv2.matchTemplate(G[...,3],ho,cv2.TM_CCORR)/max(ho.sum(),1)/.6;c=c+b*.25
                if acu is not None: # letak wajar terhadap dada
                    (hx,hy),pj,tol,lam=acu;q=pj[nm];u=M[:,:2]@np.float64([(q[0]-sx)*f,(q[1]-sy)*f])+M[:,2]+[p[1]//2,p[0]//2]-[(hx-x0)*f,(hy-y0)*f];yy,xx=np.mgrid[0:c.shape[0],0:c.shape[1]];c=c+(lam*np.maximum(np.hypot(xx-u[0],yy-u[1])/f-tol,0)/100).astype(np.float32)
                for _ in range(beri):
                    v,_,l,_=cv2.minMaxLoc(c);R.append((float(v),nm,th,sc,l[0]-p[1]//2,l[1]-p[0]//2,M,float(a[l[1],l[0]]),sx,sy));cv2.circle(c,l,8,9,-1)
    R.sort(key=lambda q:q[0]);return R[:12]
def matrik(q,roi,s,bawah):
    """matrik raw sumber (koordinat lembar) -> raw tujuan"""
    v,nm,th,sc,lx,ly,M,a,sx,sy=q;A=np.float64([[M[0,0],M[0,1],0],[M[1,0],M[1,1],0],[0,0,1]]);A[0,2]=(M[0,2]-lx)*bawah+roi[0];A[1,2]=(M[1,2]-ly)*bawah+roi[1];B=np.float64([[1,0,-sx],[0,1,-sy],[0,0,1]]);return A@B
def lurus(D,S,know,hole,maks=9,sig=16):
    """geser halus S supaya cocok dengan D di piksel yang diketahui"""
    g=lambda F:np.clip(cv2.cvtColor(F[...,:3],cv2.COLOR_RGB2GRAY)*255*1.6+F[...,3]*30,0,255).astype(np.uint8)
    a,b=g(D),g(S);b2=np.where(know,b,a).astype(np.uint8);dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);dis.setFinestScale(1);fl=dis.calc(a,b2,None);w=(know&(cv2.distanceTransform((~hole).astype(np.uint8),cv2.DIST_L2,5)<46)).astype(np.float32);gx=cv2.Sobel(a,cv2.CV_32F,1,0);gy=cv2.Sobel(a,cv2.CV_32F,0,1);w*=np.clip(np.hypot(gx,gy)/120,0.05,1);n=np.hypot(fl[...,0],fl[...,1]);w*=(n<maks)
    W=cv2.GaussianBlur(w,(0,0),sig)+1e-4;o=np.dstack([cv2.GaussianBlur(fl[...,q]*w,(0,0),sig)/W for q in(0,1)]).astype(np.float32);return o
def tempel(im,al,S,hole,know,halus=2.6):
    """campur S (fitur) ke im,al pada hole; tepi luar lubang dihaluskan"""
    d=cv2.distanceTransform((~hole).astype(np.uint8),cv2.DIST_L2,5);w=np.clip(1-d/halus,0,1);w=np.where(hole,1,np.where(know,w,0)).astype(np.float32);A=np.clip(S[...,3]/.6,0,1);C=np.where(A[...,None]>.02,S[...,:3]/np.maximum(A[...,None],.02),0)*255
    na=al*(1-w)+A*w;P=im.astype(np.float32)*(al*(1-w))[...,None]+C*(A*w)[...,None];nc=np.where(na[...,None]>.02,P/np.maximum(na[...,None],.02),0);return np.where((w>0)[...,None],np.clip(nc,0,255),im).astype(np.uint8),na
def ruas(h,seg):
    """bagi lubang panjang jadi ruas-ruas pendek (diisi berurutan). kembali [(ruas, sisa yang belum terisi termasuk ruas ini)]"""
    if not seg:return [(h,h)]
    ys,xs=np.where(h);P=np.float64([xs,ys]);c=P.mean(1,keepdims=True);u,_,_=np.linalg.svd((P-c)@(P-c).T);t=u[:,0]@(P-c)
    n=max(1,int(np.ceil((t.max()-t.min())/seg)));e=np.linspace(t.min()-1e-6,t.max()+1e-6,n+1);R=[];s=h.copy()
    for k in range(n):
        m=np.zeros(h.shape,bool);q=(t>=e[k])&(t<e[k+1]);m[ys[q],xs[q]]=1;R.append((m,s.copy()));s&=~m
    return R
def halusi(F,kn,hole,s,q,roi,bawah):
    """cari putaran/skala/letak halus di ukuran asli, hanya di sekitar kandidat"""
    Fs,V,sx,sy,nm=s;A=matrik(q,roi,s,bawah);x0,y0,x1,y1=roi;T=F[y0:y1,x0:x1];k=kn[y0:y1,x0:x1]&~hole[y0:y1,x0:x1];d=cv2.distanceTransform((~hole[y0:y1,x0:x1]).astype(np.uint8),cv2.DIST_L2,5);w=(k*np.exp(-d/26)).astype(np.float32);best=None;cx,cy=(x1-x0)/2,(y1-y0)/2;B=np.float64([[1,0,-x0],[0,1,-y0],[0,0,1]])@A@np.float64([[1,0,sx],[0,1,sy],[0,0,1]])
    def nilai(dt,ds,dx,dy):
        c,s_=np.cos(np.radians(dt))*ds,np.sin(np.radians(dt))*ds;R=np.float64([[c,-s_,cx-c*cx+s_*cy+dx],[s_,c,cy-s_*cx-c*cy+dy],[0,0,1]]);G=cv2.warpAffine(Fs,(R@B)[:2].astype(np.float32),(x1-x0,y1-y0),flags=cv2.INTER_LINEAR);return float((((G-T)**2).sum(2)*w).sum()/max(w.sum(),1)),R
    p=[0,1,0,0];v,R=nilai(*p);st=[2,.03,4,4]
    for _ in range(5):
        ch=True;n_=0
        while ch and n_<8:
            ch=False;n_+=1
            for a in range(4):
                for sg in(-1,1):
                    z=list(p);z[a]+=sg*st[a];u,Ru=nilai(*z)
                    if u<v-1e-6:v,R,p,ch=u,Ru,z,True
        st=[e/2 for e in st]
    return (v,nm,q[2]+p[0],q[3]*p[1],R@np.float64([[1,0,-x0],[0,1,-y0],[0,0,1]])@A)
def isi(im,M,V,i,hole,pose=None,ths=range(-24,25,4),scs=(.94,1.,1.06),R=44,bawah=2,pakai=0,acu=None,know=None,flow=True,maks=9,log=True,paksa=None):
    """isi hole pada pose i. M: mask badan per pose, V: mask piksel sah per pose (tidak tertutup senjata lain). kembali (im,alfa) baru + kandidat"""
    sh=im.shape[:2];ys,xs=np.where(hole);roi=(max(0,xs.min()-R),max(0,ys.min()-R),min(sh[1],xs.max()+R+1),min(sh[0],ys.max()+R+1));al=(M[i]&~hole).astype(np.float32);F=fitur(im,M[i]&~hole,True);kn=(V[i]&~hole) if know is None else know&~hole;src=[]
    for j in(pose if pose is not None else range(7)):
        yy,xx=np.where(M[j]);b=(max(0,xx.min()-30),max(0,yy.min()-30),min(sh[1],xx.max()+30),min(sh[0],yy.max()+30));v=V[j]&~(hole if j==i else np.zeros(sh,bool));src.append((fitur(im,M[j]&v,True)[b[1]:b[3],b[0]:b[2]],v[b[1]:b[3],b[0]:b[2]],b[0],b[1],j))
    K=cari(im,F,kn,hole,src,ths,scs,roi,acu,bawah)
    if log:print('  kandidat',[(round(q[0],4),q[1],q[2],q[3],round(q[7],2)) for q in K[:5]])
    q=K[pakai];s=[u for u in src if u[4]==q[1]][0]
    # perhalus: putar dan skala kecil di ukuran asli
    z=halusi(F,kn,hole,s,q,roi,bawah);A=z[4]
    x0,y0,x1,y1=roi;T=A;mm=M[s[4]]&V[s[4]];S=np.clip(cv2.warpAffine(fitur(im,mm),T[:2].astype(np.float32),(x1-x0,y1-y0),flags=cv2.INTER_CUBIC),0,1);Sg=np.clip(cv2.warpAffine(fitur(im,mm,True),T[:2].astype(np.float32),(x1-x0,y1-y0),flags=cv2.INTER_LINEAR),0,1);h=hole[y0:y1,x0:x1];k=kn[y0:y1,x0:x1]
    if flow:
        fl=lurus(F[y0:y1,x0:x1],Sg,k,h,maks);yy,xx=np.mgrid[0:S.shape[0],0:S.shape[1]].astype(np.float32);S=cv2.remap(S,xx+fl[...,0],yy+fl[...,1],cv2.INTER_CUBIC);S=np.clip(S,0,1)
    if log:print('  dipakai pose',z[1],'putar',round(z[2],1),'skala',round(z[3],3),'biaya',round(z[0],4))
    nim,nal=tempel(im[y0:y1,x0:x1],al[y0:y1,x0:x1],S,h,k);o=im.copy();o[y0:y1,x0:x1]=nim;a=al.copy();a[y0:y1,x0:x1]=nal;return o,a,K
def jembatan(im,M,h,u=None,lebar=3,lam=.012,tajam=1.6):
    """isi celah tipis: garis di sisi atas disambung ke garis pasangannya di sisi bawah (DTW). kembali im, alfa"""
    ys,xs=np.where(h);P=np.float64([xs,ys]);c=P.mean(1)
    if u is None:
        w,_,_=np.linalg.svd((P-c[:,None])@(P-c[:,None]).T);u=w[:,0]
    u=np.float64(u);u/=np.hypot(*u);u=u*(1 if u[0]>=0 else -1);v=np.float64([-u[1],u[0]]);s=u@(P-c[:,None]);t=v@(P-c[:,None]);s0,s1=int(np.floor(s.min()))-14,int(np.ceil(s.max()))+14;N=s1-s0+1
    k=np.round(s-s0).astype(int);a0=np.full(N,1e9);a1=np.full(N,-1e9);np.minimum.at(a0,k,t);np.maximum.at(a1,k,t);ok=a1>-1e8;ii=np.arange(N);a0=np.interp(ii,ii[ok],a0[ok]);a1=np.interp(ii,ii[ok],a1[ok]);g=lambda a:np.interp(ii,np.r_[ii],cv2.GaussianBlur(a.reshape(-1,1).astype(np.float32),(1,0+9),2).ravel());a0,a1=g(a0)-.5,g(a1)+.5
    # di luar kedua ujung lubang lebarnya nol: warna atas = bawah
    F=np.dstack([im.astype(np.float32)/255*M[...,None],M.astype(np.float32)]).astype(np.float32)
    def ambil(a,sg):
        R=0
        for q in range(1,lebar+1):
            p=c[:,None]+u[:,None]*(ii+s0)+v[:,None]*(a+sg*q);R=R+cv2.remap(F,p[0].astype(np.float32).reshape(1,-1),p[1].astype(np.float32).reshape(1,-1),cv2.INTER_LINEAR)[0]
        return R/lebar
    U,L=ambil(a0,-1),ambil(a1,1);f=lambda X:np.hstack([np.power(np.clip(X[:,:3],0,1),.6),X[:,3:]*.8]);A,B=f(U),f(L);D=((A[:,None]-B[None])**2).sum(2);W=int(np.max(a1-a0)*1.5)+4
    for i in range(N):
        j0=max(0,i-W);D[i,:j0]=9;D[i,min(N,i+W+1):]=9
    C=np.full((N,N),1e9);C[0,0]=D[0,0];T=np.zeros((N,N),np.int8)
    for i in range(N):
        for j in range(max(0,i-W),min(N,i+W+1)):
            if i==j==0:continue
            z=[(C[i-1,j-1] if i and j else 1e9)+2*D[i,j],(C[i-1,j] if i else 1e9)+D[i,j]+lam,(C[i,j-1] if j else 1e9)+D[i,j]+lam];q=int(np.argmin(z));C[i,j]=z[q];T[i,j]=q
    i=j=N-1;R=[(i,j)]
    while i or j:
        q=T[i,j];i,j=(i-1,j-1) if q==0 else (i-1,j) if q==1 else (i,j-1);R.append((max(i,0),max(j,0)))
    R=np.float64(R[::-1]);sm=lambda a:cv2.GaussianBlur(a.reshape(-1,1).astype(np.float32),(1,9),2.2).ravel();iu,il=np.maximum.accumulate(sm(R[:,0])),np.maximum.accumulate(sm(R[:,1]))
    kk=s-s0;ta=np.interp(kk,ii,a0);tb=np.interp(kk,ii,a1);q=np.clip((t-ta)/np.maximum(tb-ta,1e-3),0,1);out=np.zeros((len(kk),4),np.float32);bins=np.clip((q*24).round().astype(int),0,24)
    for b in range(25):
        m=bins==b
        if not m.any():continue
        e=b/24;pos=(1-e)*iu+e*il+np.arange(len(iu))*1e-6;n=np.interp(kk[m],pos,np.arange(len(iu)));su=np.interp(n,np.arange(len(iu)),iu);sl=np.interp(n,np.arange(len(il)),il);cu=np.stack([np.interp(su,ii,U[:,z]) for z in range(4)],1);cl=np.stack([np.interp(sl,ii,L[:,z]) for z in range(4)],1);qq=q[m,None];w=qq**tajam/(qq**tajam+(1-qq)**tajam+1e-9);out[m]=cu*(1-w)+cl*w
    o=im.copy();a=M.astype(np.float32).copy();a[ys,xs]=out[:,3];o[ys,xs]=np.clip(np.where(out[:,3:]>.02,out[:,:3]/np.maximum(out[:,3:],.02),0)*255,0,255).astype(np.uint8);return o,a
def searah(im,M,h,d,sisi='dua',maks=140,halus=0):
    """isi lubang dengan menarik warna sepanjang arah d (bilah pedang, kain, betis). sisi: dua | maju | mundur"""
    d=np.float64(d);d/=np.hypot(*d);ys,xs=np.where(h);F=np.dstack([im.astype(np.float32)/255*M[...,None],M.astype(np.float32)]).astype(np.float32);hf=h.astype(np.float32)
    def jalan(sg):
        x=xs.astype(np.float32).copy();y=ys.astype(np.float32).copy();L=np.zeros(len(xs),np.float32);on=np.ones(len(xs),bool)
        for _ in range(maks):
            v=cv2.remap(hf,x.reshape(1,-1),y.reshape(1,-1),cv2.INTER_LINEAR)[0]>.02;on&=v
            if not on.any():break
            x[on]+=sg*d[0];y[on]+=sg*d[1];L[on]+=1
        x+=sg*d[0]*.6;y+=sg*d[1]*.6;return cv2.remap(F,x.reshape(1,-1),y.reshape(1,-1),cv2.INTER_LINEAR)[0],L
    A,la=jalan(-1);B,lb=jalan(1);t=(la/np.maximum(la+lb,1e-3))[:,None];t=t*t*(3-2*t)
    out=A*(1-t)+B*t if sisi=='dua' else (B if sisi=='maju' else A)
    if sisi=='dua': # siluet: salah satu sisi kosong -> tetap tegas
        a=(A[:,3]>.5)&(B[:,3]>.5);out=np.where(a[:,None],out,np.where((t<.5),A,B))
    o=im.copy();a=M.astype(np.float32).copy();a[ys,xs]=out[:,3];o[ys,xs]=np.clip(np.where(out[:,3:]>.02,out[:,:3]/np.maximum(out[:,3:],.02),0)*255,0,255).astype(np.uint8);return o,a
