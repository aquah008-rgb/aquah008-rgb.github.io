# alat potong lembar pose pada resolusi 4x
import numpy as np,cv2
K=4
def load(f):
    src=cv2.imread(f);H,W=src.shape[:2];return cv2.resize(src,(W*K,H*K),interpolation=cv2.INTER_LANCZOS4)
def fgmask(U,pocket=2.2,glow=None):
    mx=cv2.GaussianBlur(U,(5,5),0).max(2);near=(mx<27).astype(np.uint8);n,lab,st,_=cv2.connectedComponentsWithStats(near,connectivity=4)
    bd=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])));bg=np.isin(lab,list(bd))&(near>0)
    for i in range(1,n):
        if i in bd or st[i][4]<15*K*K:continue
        x,y,w,h=st[i][:4];m=lab[y:y+h,x:x+w]==i;d=cv2.distanceTransform(np.pad(m.astype(np.uint8),1),cv2.DIST_L2,3).max()
        if d>pocket*K and mx[y:y+h,x:x+w][m].mean()<11:bg[y:y+h,x:x+w]|=m
    if glow:
        # sinar redup di sekitar bilah: gelap dan menempel tepi
        V=cv2.GaussianBlur(U,(5,5),0);Vm=V.max(2).astype(int);gz=np.zeros(bg.shape,bool)
        for x0,y0,x1,y1 in glow:gz[y0*K:y1*K,x0*K:x1*K]=True
        ed=cv2.dilate(bg.astype(np.uint8),np.ones((3,3),np.uint8))>0;cand=((~bg)&gz&(Vm<74)).astype(np.uint8);nl,lb,sg,_=cv2.connectedComponentsWithStats(cand,connectivity=8)
        for i in np.unique(lb[ed&(cand>0)]):
            if i and sg[i][4]>5*K*K:
                x,y,w,h=sg[i][:4];m=lb[y:y+h,x:x+w]==i
                if cv2.distanceTransform(np.pad(m.astype(np.uint8),1),cv2.DIST_L2,3).max()>1.0*K:bg[y:y+h,x:x+w]|=cv2.erode(m.astype(np.uint8),np.ones((3,3),np.uint8))>0
    F=(~bg).astype(np.uint8);return cv2.morphologyEx(F,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5)))>0
def pm(P,sh,g=0):
    m=np.zeros(sh,np.uint8);cv2.fillPoly(m,[np.round(np.array(P,float)*K).astype(np.int32)],255)
    if g:m=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(g,g)))
    return m>0
def comp(M,pt):
    n,lab=cv2.connectedComponents(M.astype(np.uint8),connectivity=8);v=lab[int(pt[1]*K),int(pt[0]*K)];assert v>0,pt;return lab==v
def lean(U,P,dr,grow=1.2,smooth=1):
    m=pm(P,U.shape[:2],int(grow*K)|1);ys,xs=np.where(m);d=np.array(dr,float);d/=np.hypot(*d);o=U.copy();S=cv2.GaussianBlur(U,(3,3),0);H4,W4=m.shape
    def walk(sg):
        x=xs.astype(float);y=ys.astype(float);t=np.zeros(len(xs));act=np.ones(len(xs),bool)
        for _ in range(80*K):
            x[act]+=d[0]*sg*.5;y[act]+=d[1]*sg*.5;t[act]+=.5;xi=np.clip(np.round(x).astype(int),0,W4-1);yi=np.clip(np.round(y).astype(int),0,H4-1);act&=m[yi,xi]
            if not act.any():break
        x+=d[0]*sg*2;y+=d[1]*sg*2;return S[np.clip(np.round(y).astype(int),0,H4-1),np.clip(np.round(x).astype(int),0,W4-1)].astype(float),t+1e-3
    c1,t1=walk(-1);c2,t2=walk(1);w=(t2/(t1+t2))[:,None];w=w*w*(3-2*w);o[ys,xs]=np.clip(c1*w+c2*(1-w),0,255).astype(np.uint8);return o
def poly(U,P,c):cv2.fillPoly(U,[np.round(np.array(P,float)*K).astype(np.int32)],c[::-1],cv2.LINE_AA)
def line(U,P,c,w):cv2.polylines(U,[np.round(np.array(P,float)*K).astype(np.int32)],False,c[::-1],max(1,int(round(w*K))),cv2.LINE_AA)
def crop(IM,M):
    ys,xs=np.where(M);X0,X1,Y0,Y1=max(0,xs.min()-8),xs.max()+9,max(0,ys.min()-8),ys.max()+9;a=cv2.GaussianBlur((M[Y0:Y1,X0:X1]*255).astype(np.uint8),(7,7),0);return np.dstack([IM[Y0:Y1,X0:X1][...,::-1],a]),X0/K,Y0/K
def bits(F,core,al,i,mn=34,near=4):
    M=F&((al==0)|(al==i));ys,xs=np.where(core);lim=np.zeros(F.shape,bool);lim[max(0,ys.min()-24):ys.max()+24,max(0,xs.min()-24):xs.max()+24]=True;M&=lim
    n,lab,st,_=cv2.connectedComponentsWithStats((M&~core).astype(np.uint8),connectivity=8);D=cv2.distanceTransform((~core).astype(np.uint8),cv2.DIST_L2,3);o=core.copy()
    for q in range(1,n):
        if mn*K*K<st[q][4]<200*K*K:
            m=lab==q
            if D[m].min()<near*K:o|=m
    return o
def sheet(fr,out,cols=((70,110,130),(200,205,210))):
    from PIL import Image
    S=[];h=max(f[0].shape[0] for f in fr)//2
    for c in cols:
        row=[]
        for R,_,_ in fr:
            q=Image.fromarray(R);q=q.resize((q.width//2,q.height//2),Image.LANCZOS);b=Image.new('RGBA',(q.width+8,h),c+(255,));b.alpha_composite(q,(4,h-q.height));row.append(np.array(b.convert('RGB')))
        S.append(np.hstack(row))
    cv2.imwrite(out,np.vstack(S)[...,::-1])
