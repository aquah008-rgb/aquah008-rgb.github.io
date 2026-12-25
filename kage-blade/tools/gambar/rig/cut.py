import numpy as np,cv2,json,sys,os
from PIL import Image
from view import crop,RN
from ann import ANN
OUT='/home/claude/kageblade/assets/rig/';os.makedirs(OUT,exist_ok=True)
SS=4
def poly(sh,pts):
    m=np.zeros((sh[0]*SS,sh[1]*SS),np.uint8);p=np.round((np.array(pts,float))*SS).astype(np.int32);cv2.fillPoly(m,[p],255);return cv2.resize(m,(sh[1],sh[0]),interpolation=cv2.INTER_AREA).astype(np.float32)/255
def disc(sh,c,r,soft=.8):
    y,x=np.mgrid[0:sh[0],0:sh[1]].astype(np.float32);d=np.hypot(x+.5-c[0],y+.5-c[1]);return np.clip((r-d)/soft+.5,0,1)
def half(sh,c,n,soft=.8):
    y,x=np.mgrid[0:sh[0],0:sh[1]].astype(np.float32);d=(x+.5-c[0])*n[0]+(y+.5-c[1])*n[1];return np.clip(d/soft+.5,0,1)
def unit(v):v=np.array(v,float);return v/np.hypot(*v)
def widthAt(mask,c,n,mx=60):
    # tepi siluet pada garis lewat c searah n
    r=[]
    for s in(1,-1):
        k=0
        while k<mx:
            x,y=c[0]+n[0]*s*k,c[1]+n[1]*s*k;xi,yi=int(x),int(y)
            if yi<0 or xi<0 or yi>=mask.shape[0] or xi>=mask.shape[1] or mask[yi,xi]<.5:break
            k+=.5
        r.append(k*s)
    return r
def heal(im):
    a=im[...,3];M=(a>128).astype(np.uint8);h,w=M.shape
    # lubang tembus pandang di dalam gambar
    lo=(a<215).astype(np.uint8);n,lb=cv2.connectedComponents(lo,connectivity=4);bd=set(np.unique(np.concatenate([lb[0],lb[-1],lb[:,0],lb[:,-1]])))
    add=np.zeros((h,w),np.uint8);dt=cv2.distanceTransform(1-M,cv2.DIST_L2,3)
    for i in range(1,n):
        if i in bd:continue
        r=lb==i
        if a[r].mean()>38 and np.percentile(a[r],4)>26:im[...,3][r]=255;continue
        if dt[r].max()<=3.4:add[r]=1
    M=(im[...,3]>128).astype(np.uint8);cl=cv2.morphologyEx(M,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5)));add|=((cl==1)&(M==0)).astype(np.uint8)
    if add.any():
        m=(add|((im[...,3]<200)&(cv2.dilate(add,np.ones((3,3),np.uint8))>0)).astype(np.uint8));rgb=np.clip(im[...,:3],0,255).astype(np.uint8);im[...,:3]=np.where(m[...,None]>0,cv2.inpaint(rgb,m,3,cv2.INPAINT_TELEA),rgb);im[...,3]=np.where(m>0,255,im[...,3])
    return im
def cut(id,PAD=24):
    q=ANN[id];im=np.array(crop(id,0) if 'src' not in q else Image.open('/home/claude/kageblade/assets/duel/'+q['src'][0]+'.webp').convert('RGBA').crop((q['src'][1],q['src'][2],q['src'][1]+q['src'][3],q['src'][2]+q['src'][4]))).astype(np.float32);h0,w0=im.shape[:2]
    im=np.pad(im,((PAD,PAD),(PAD,PAD),(0,0)));im=heal(im);h,w=im.shape[:2];sh=(h,w);o=np.array([PAD,PAD],float)
    P=lambda L:[(x+PAD,y+PAD) for x,y in L]
    al=im[...,3]/255
    hem=P(q['hem']);T=poly(sh,[(-5,-5),(-5,hem[0][1])]+hem+[(w+5,hem[-1][1]),(w+5,-5)])
    for p in q['P']:T=np.maximum(T,poly(sh,P(p)))
    for p in q.get('N',[]):T=T*(1-poly(sh,P(p)));al=al*(1-poly(sh,P(p)))
    Lm=poly(sh,P(q['L']))
    H,K,A,TO,E=[np.array(q[k],float)+o for k in'HKATE']
    # badan
    tor=im.copy();tor[...,3]=255*al*T
    # kaki: siluet
    occ=(T>.35);occD=cv2.dilate(occ.astype(np.uint8),np.ones((5,5),np.uint8))>0
    Lb=(Lm>.5).astype(np.uint8);Lin=np.clip(cv2.distanceTransform(Lb,cv2.DIST_L2,5)-2.6+.5,0,1);legA=np.where(occD,Lin,Lm*al);cl=cv2.morphologyEx((legA>.5).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((7,7),np.uint8));legA=np.maximum(legA,(cl*(Lm>.5)).astype(np.float32)*(legA<.5));occD=occD|((cl>0)&(al<.6)&(Lm>.5))
    vis=(Lm>.6)&(al>.75)&(~occD)
    unk=(~vis).astype(np.uint8)
    rgb=np.clip(im[...,:3],0,255).astype(np.uint8)
    ys,xs=np.where(Lm>0);y0,y1,x0,x1=max(0,ys.min()-6),ys.max()+7,max(0,xs.min()-6),xs.max()+7
    sub=cv2.inpaint(rgb[y0:y1,x0:x1],unk[y0:y1,x0:x1],5,cv2.INPAINT_TELEA)
    fill=rgb.copy();fill[y0:y1,x0:x1]=sub
    # daerah tersembunyi: haluskan sedikit + garis tepi gelap
    hid=(occD&(legA>.3))
    bl=cv2.GaussianBlur(fill,(0,0),2.2);col=np.where(hid[...,None],bl,fill).astype(np.float32)
    inside=(legA>.5).astype(np.uint8);dt=cv2.distanceTransform(inside,cv2.DIST_L2,5)
    out=np.percentile(rgb[vis],4,axis=0) if vis.sum()>50 else np.array([20,16,20])
    k=np.clip((2.6-dt)/1.4,0,1)*hid;col=col*(1-k[...,None])+out*k[...,None]
    leg=np.dstack([col,255*legA]);lm=legA
    d1,d2=unit(K-H),unit(A-K);ftd=unit((TO+E)/2-A)
    # pusatkan lutut, pergelangan, pinggul pada lebar kaki
    def center(c,n,ex=40):
        a,b=widthAt(lm,c,n,ex);return c+n*(a+b)/2,(a-b)/2
    nk=unit(d1+d2);pk=np.array([-nk[1],nk[0]]);K2,rk=center(K,pk,q.get('kx',40))
    pa=np.array([-d2[1],d2[0]]);A2,ra=center(A,pa,26)
    ph=np.array([-d1[1],d1[0]]);H2,rh=center(H,ph,34)
    if np.hypot(*(K2-K))>9:K2=K+(K2-K)*9/np.hypot(*(K2-K))
    if 'K2' in q:K2=np.array(q['K2'],float)+o;rk=q['rk']
    if 'H2' in q:H2=np.array(q['H2'],float)+o
    rk=min(rk,q.get('rm',30));ra=min(ra,17);rh=min(max(rh,14),q.get('rm',30))
    d1,d2=unit(K2-H2),unit(A2-K2);nk=unit(d1+d2)
    na=unit(d2+np.array([.0,1.])*.6)
    # paha
    cap=poly(sh,P(q['cap'])) if 'cap' in q else 0*lm
    kn=half(sh,K2,nk);th=(np.where(np.arange(h)[:,None]>q['Qy']+PAD,poly(sh,P(q['Q'])),lm) if 'Q' in q else lm)*np.maximum(1-kn,disc(sh,K2,rk))
    th=th*np.maximum(half(sh,H2,d1),disc(sh,H2,rh))
    thc=col.copy()
    if 'cap' in q:
        cm=cv2.dilate((poly(sh,P(q.get('capx',q['cap'])))>.02).astype(np.uint8),np.ones((3,3),np.uint8));cx=np.clip(col,0,255).astype(np.uint8);thc=np.where(cm[...,None]>0,cv2.GaussianBlur(cv2.inpaint(cx,cm,5,cv2.INPAINT_TELEA),(0,0),1.2),cx).astype(np.float32)
        # garis tepi paha yang baru
        dq=cv2.distanceTransform((th>.5).astype(np.uint8),cv2.DIST_L2,5);kq=np.clip((2.4-dq)/1.3,0,1)*(cm>0)*(th>.02);thc=thc*(1-kq[...,None])+out*kq[...,None]
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32);dk=np.hypot(xx+.5-K2[0],yy+.5-K2[1])
    ring=np.clip((dk-(rk-2.6))/1.2,0,1)*(kn>.3);thc=thc*(1-ring[...,None])+out*ring[...,None]
    # betis
    an=half(sh,A2,na);sn=lm*np.maximum(np.maximum(kn,disc(sh,K2,max(4,rk-q.get('kd',1.8)))),cap)*np.maximum(1-an,disc(sh,A2,ra))
    snc=col.copy();da=np.hypot(xx+.5-A2[0],yy+.5-A2[1]);ring=np.clip((da-(ra-2.2))/1.2,0,1)*(an>.3);snc=snc*(1-ring[...,None])+out*ring[...,None]
    ft=lm*np.maximum(an,disc(sh,A2,max(3,ra-1.2)))
    parts={'t':(tor,H2,H2),'q':(np.dstack([thc,255*th]),H2,K2),'c':(np.dstack([snc,255*sn]),K2,A2),'f':(np.dstack([col,255*ft]),A2,TO)}
    # buang serpihan kecil
    for k in parts:
        I=parts[k][0];mk=(I[...,3]>40).astype(np.uint8);n,lb,st,_=cv2.connectedComponentsWithStats(mk,connectivity=8)
        if n>2:
            big=st[1:,4].max()
            for i in range(1,n):
                if st[i,4]<(70 if k!='t' else 7) and st[i,4]<big:I[...,3]=np.where(cv2.dilate((lb==i).astype(np.uint8),np.ones((3,3),np.uint8))>0,0,I[...,3])
    # potong ke bbox + bantalan 9 px utk pendar
    G=9;R={}
    for k,(I,pv,en) in parts.items():
        a=I[...,3];ys,xs=np.where(a>10);X0,X1,Y0,Y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
        J=np.zeros((Y1-Y0+2*G,X1-X0+2*G,4),np.float32);J[G:-G,G:-G]=I[Y0:Y1,X0:X1];off=np.array([X0-G,Y0-G],float)
        R[k]=[J,pv-off,en-off]
        if k=='f':R[k].append(E-off)
    # sol: titik terbawah kaki relatif pergelangan pada pose telapak datar
    sole=unit(TO-E);tilt=np.degrees(np.arctan2(sole[1],sole[0]))
    base=RN[id][0][4] if 'src' not in q else h0-10
    meta={'h':h0,'by':float(base),'rk':float(rk),'ra':float(ra),'rh':float(rh),'sole':float(tilt),'HK':[*(K2-H2)],'KA':[*(A2-K2)],'AT':[*(TO-A2)],'AE':[*(E-A2)],'H':[*(H2-o)]}
    return R,meta
def pack(R):
    # badan kiri; kaki dekat & jauh di kanan
    far={}
    for k in'qcf':
        J=R[k][0].copy();c=J[...,:3];L=c.mean(axis=2,keepdims=True)/255;warm=((c[...,:1]>c[...,1:2]+8)&(c[...,1:2]>=c[...,2:3]-4)&(c[...,:1]-c[...,2:3]>26)&(L>.42)).astype(np.float32)
        warm=cv2.GaussianBlur(warm,(0,0),3)[...,None] if warm.ndim==3 else warm
        cool=c*(.60+.16*L)*np.array([.98,.98,1.06]);wm=c*np.array([.86,.74,.72]);J[...,:3]=cool*(1-warm)+wm*warm;far[k]=J
    tw,tH=R['t'][0].shape[1],R['t'][0].shape[0];rects={};items=[('t',R['t'][0])]+[(k,R[k][0]) for k in'qcf']+[(k+'2',far[k]) for k in'qcf']
    # dua kolom kaki
    cw=max(R[k][0].shape[1] for k in'qcf');hh=sum(R[k][0].shape[0] for k in'qcf')
    fh=R['f'][0].shape[0];below=0
    W=tw+cw*2;Hh=max(tH,hh)
    A=np.zeros((Hh,W,4),np.float32);A[:tH,:tw]=R['t'][0];rects['t']=[0,0,tw,tH]
    for ci,(suf,src) in enumerate((('',{k:R[k][0] for k in'qcf'}),('2',far))):
        y=0
        for k in'qcf':
            J=src[k];A[y:y+J.shape[0],tw+cw*ci:tw+cw*ci+J.shape[1]]=J;rects[k+suf]=[tw+cw*ci,y,J.shape[1],J.shape[0]];y+=J.shape[0]
    return A,rects
def build(ids):
    M={}
    if os.path.exists(OUT+'meta.json'):M=json.load(open(OUT+'meta.json'))
    for id in ids:
        R,m=cut(id);A,rc=pack(R);r1=lambda v:round(float(v),1)
        # premultiply bleed: warna di piksel transparan ikut tetangga supaya tepi tidak gelap
        Image.fromarray(np.clip(A,0,255).astype(np.uint8),'RGBA').save(OUT+id+'_g.webp',quality=90,method=6,exact=True)
        M[id]=dict(s=[A.shape[1],A.shape[0]],h=m['h'],by=r1(m['by']),t=rc['t']+[r1(R['t'][1][0]),r1(R['t'][1][1])],q=rc['q']+[r1(v) for v in(*R['q'][1],*R['q'][2])],c=rc['c']+[r1(v) for v in(*R['c'][1],*R['c'][2])],f=rc['f']+[r1(v) for v in(*R['f'][1],*R['f'][2],*R['f'][3])],x2=rc['q2'][0]-rc['q'][0],rk=r1(m['rk']),ra=r1(m['ra']),H=[r1(v) for v in m['H']])
        print(id,A.shape[1],A.shape[0],'rk',M[id]['rk'],'ra',M[id]['ra'],'L1',round(np.hypot(*m['HK'])),'L2',round(np.hypot(*m['KA'])),'sole',round(m['sole']),os.path.getsize(OUT+id+'_g.webp')//1024,'KB')
    json.dump(M,open(OUT+'meta.json','w'))
if __name__=='__main__':build(sys.argv[1:] or list(ANN))
