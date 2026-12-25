import numpy as np,cv2,json,os,sys
from PIL import Image
import cut as C
from cut import poly,disc,half,unit,widthAt,heal
D='/home/claude/kageblade/assets/duel/'
B={}
B['oni']=dict(src=('oni_base',507,0,222,423),H=(124,258),K=(146,324),A=(160,390),T=(206,403),E=(150,419),
 hem=[(0,292),(46,292),(62,284),(68,290),(78,281),(96,284),(112,284),(122,278),(127,275),(166,274),(170,266),(222,262)],
 L=[(152,236),(156,262),(160,290),(168,310),(171,330),(169,345),(171,370),(175,386),(205,390),(211,404),(153,423),(144,414),(144,392),(136,372),(124,346),(118,334),(116,323),(107,319),(98,302),(93,280),(94,258),(108,238)],
 arm=[(40,136),(84,150),(80,158),(73,168),(73,182),(70,200),(68,214),(72,221),(78,230),(77,238),(88,248),(93,248),(103,252),(113,258),(123,263),(126,258),(129,265),(134,268),(141,261),(142,271),(148,276),(151,277),(158,271),(159,283),(165,284),(175,279),(176,293),(184,297),(193,291),(194,304),(202,308),(211,302),(212,316),(217,319),(222,326),(222,337),(214,346),(206,351),(199,351),(195,348),(183,352),(183,337),(178,335),(165,338),(165,324),(159,320),(150,325),(149,314),(145,311),(138,308),(130,312),(130,302),(121,297),(112,300),(112,288),(104,282),(96,287),(96,278),(91,274),(85,267),(81,259),(76,253),(70,247),(70,255),(62,257),(53,251),(47,246),(42,239),(41,234),(33,228),(26,222),(20,217),(13,219),(4,215),(-1,205),(1,195),(8,190),(16,189),(24,194),(28,203),(37,210),(43,215),(42,205),(37,192),(34,176),(37,160),(39,148)],
 armx=[(46,120),(88,122),(92,138),(84,152),(40,146)],pad=[(36,74),(70,76),(101,88),(110,108),(100,130),(84,151),(78,153),(38,143),(43,110)],far=[(154,170),(164,164),(174,172),(185,195),(192,212),(198,235),(192,250),(172,249),(164,230),(168,215),(156,196)],
 parm=(66,128),pfar=(161,176),ts=[(78,196),(100,196),(170,200),(172,262),(164,276),(126,278),(112,286),(96,286),(78,283),(68,292),(62,286),(46,292),(50,270),(55,256),(64,236),(72,214)])
B['mukuro']=dict(src=('mukuro_base',793,0,323,537),H=(188,328),K=(214,402),A=(229,490),T=(288,503),E=(224,528),
 hem=[(0,374),(34,374),(50,345),(56,376),(64,387),(76,382),(104,352),(106,366),(165,378),(170,368),(177,350),(185,347),(200,353),(229,351),(234,345),(238,373),(247,369),(252,340),(323,330)],
 L=[(224,306),(232,345),(240,360),(238,390),(238,415),(241,440),(247,470),(256,487),(285,491),(294,505),(226,533),(215,526),(214,499),(210,482),(195,456),(188,431),(187,421),(174,413),(170,399),(164,386),(157,360),(157,330),(168,310)],
 arm=[(92,202),(139,206),(140,222),(133,238),(133,246),(131,262),(128,285),(130,297),(137,305),(142,307),(148,310),(147,321),(172,336),(200,352),(228,369),(250,382),(280,396),(300,404),(318,414),(318,424),(298,425),(285,423),(262,412),(240,400),(215,386),(190,370),(165,354),(148,342),(140,335),(134,342),(122,343),(110,339),(103,327),(101,313),(92,306),(78,295),(68,287),(68,274),(78,271),(88,278),(100,289),(105,295),(103,284),(99,262),(93,246),(91,232),(93,218)],
 armx=[(98,176),(140,180),(142,212),(92,208)],pad=[(116,113),(150,112),(174,140),(169,160),(151,180),(141,208),(85,200),(99,160),(114,134)],far=[(226,236),(232,230),(250,230),(264,262),(270,284),(281,296),(276,316),(250,318),(242,300),(245,285),(235,262),(224,248)],
 parm=(126,176),pfar=(238,238),ts=[(94,206),(150,206),(186,238),(232,300),(234,346),(229,352),(200,354),(177,351),(165,378),(106,366),(100,340),(72,338),(58,300),(60,262),(88,224)])
def cutB(id,PAD=30):
    q=B[id];n,X,Y,w0,h0=q['src'];im=np.array(Image.open(D+n+'.webp').convert('RGBA').crop((X,Y,X+w0,Y+h0))).astype(np.float32)
    im=np.pad(im,((PAD,PAD),(PAD,PAD),(0,0)));im=heal(im);h,w=im.shape[:2];sh=(h,w);o=np.array([PAD,PAD],float);P=lambda L:[(x+PAD,y+PAD) for x,y in L]
    al=im[...,3]/255;rgb=np.clip(im[...,:3],0,255).astype(np.uint8)
    hem=P(q['hem']);T=poly(sh,[(-5,-5),(-5,hem[0][1])]+hem+[(w+5,hem[-1][1]),(w+5,-5)])
    AR=poly(sh,P(q['arm']));AX=poly(sh,P(q['armx']));PD=poly(sh,P(q['pad']));FA=poly(sh,P(q['far']));TS=poly(sh,P(q['ts']))
    def inp(vis,box,r=6):
        ys,xs=np.where(box>.02);y0,y1,x0,x1=max(0,ys.min()-8),min(h,ys.max()+9),max(0,xs.min()-8),min(w,xs.max()+9);u=(~vis).astype(np.uint8);f=rgb.copy();f[y0:y1,x0:x1]=cv2.inpaint(rgb[y0:y1,x0:x1],u[y0:y1,x0:x1],r,cv2.INPAINT_TELEA);return f
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32);R={}
    # --- lengan dekat + senjata
    armA=np.maximum(AR*(1-PD),0)*al;pv=al>.75
    f=inp((AR>.6)&(PD<.2)&pv,AX);hid=np.maximum(AX,0)*(1-(AR>.5)*(PD<.2));ax=np.maximum(armA,AX*(PD>.05))
    col=np.where((((AX>.3)&(PD>.05)))[...,None],f,rgb).astype(np.float32);R['a']=[np.dstack([col,255*np.clip(ax,0,1)]),np.array(q['parm'],float)+o]
    # --- pelindung bahu
    R['s']=[np.dstack([rgb.astype(np.float32),255*PD*al]),np.array(q['parm'],float)+o]
    # --- lengan jauh
    R['b']=[np.dstack([rgb.astype(np.float32),255*FA*al]),np.array(q['pfar'],float)+o]
    # --- badan: isi bekas lengan
    occ=(AR>.25)|(FA>.5);occD=cv2.dilate(occ.astype(np.uint8),np.ones((5,5),np.uint8))>0
    vis=(T>.6)&(al>.75)&(~occD);f=inp(vis,TS,7);bl=cv2.GaussianBlur(f,(0,0),1.6)
    tA=T*al*(1-np.clip(AR+FA,0,1));fillA=TS*(AR>.02)*T;tA2=np.maximum(tA,fillA);col=np.where((occD&(TS>.2)&(AR>.02))[...,None],bl,rgb).astype(np.float32)
    ins=(tA2>.5).astype(np.uint8);dt=cv2.distanceTransform(ins,cv2.DIST_L2,5);out=np.percentile(rgb[vis],4,axis=0);k=np.clip((3.2-dt)/1.6,0,1)*(occD&(TS>.2)&(AR>.02));col=col*(1-k[...,None])+out*k[...,None]
    # kepala bahu ikut badan juga (di bawah bantalan)
    R['t']=[np.dstack([col,255*np.clip(tA2,0,1)]),None]
    # --- kaki
    Lm=poly(sh,P(q['L']));H,K,A,TO,E=[np.array(q[k],float)+o for k in'HKATE']
    oc=((T>.35)|(AR>.25));ocD=cv2.dilate(oc.astype(np.uint8),np.ones((5,5),np.uint8))>0;Lb=(Lm>.5).astype(np.uint8);Lin=np.clip(cv2.distanceTransform(Lb,cv2.DIST_L2,5)-3+.5,0,1);lm=np.where(ocD,Lin,Lm*al);cl=cv2.morphologyEx((lm>.5).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9),np.uint8));lm=np.maximum(lm,(cl*(Lm>.5)).astype(np.float32)*(lm<.5));ocD=ocD|((cl>0)&(al<.6)&(Lm>.5))
    vis=(Lm>.6)&(al>.75)&(~ocD);f=inp(vis,Lm,7);bl=cv2.GaussianBlur(f,(0,0),2.4);hid=ocD&(lm>.3);col=np.where(hid[...,None],bl,f).astype(np.float32)
    dt=cv2.distanceTransform((lm>.5).astype(np.uint8),cv2.DIST_L2,5);out=np.percentile(rgb[vis],4,axis=0);k=np.clip((3.4-dt)/1.6,0,1)*hid;col=col*(1-k[...,None])+out*k[...,None]
    d1,d2=unit(K-H),unit(A-K)
    def center(c,n,ex):
        a,b=widthAt(lm,c,n,ex);return c+n*(a+b)/2,(a-b)/2
    nk=unit(d1+d2);K2,rk=center(K,np.array([-nk[1],nk[0]]),46);A2,ra=center(A,np.array([-d2[1],d2[0]]),32);H2,rh=center(H,np.array([-d1[1],d1[0]]),44)
    if np.hypot(*(K2-K))>12:K2=K+(K2-K)*12/np.hypot(*(K2-K))
    rk=min(rk,40);ra=min(ra,24);rh=min(max(rh,20),40);d1,d2=unit(K2-H2),unit(A2-K2);nk=unit(d1+d2);na=unit(d2+np.array([0,.6]))
    kn=half(sh,K2,nk);th=lm*np.maximum(1-kn,disc(sh,K2,rk))*np.maximum(half(sh,H2,d1),disc(sh,H2,rh));dk=np.hypot(xx+.5-K2[0],yy+.5-K2[1]);ring=np.clip((dk-(rk-3))/1.4,0,1)*(kn>.3);thc=col*(1-ring[...,None])+out*ring[...,None]
    an=half(sh,A2,na);sn=lm*np.maximum(kn,disc(sh,K2,rk-2.2))*np.maximum(1-an,disc(sh,A2,ra));da=np.hypot(xx+.5-A2[0],yy+.5-A2[1]);ring=np.clip((da-(ra-2.6))/1.4,0,1)*(an>.3);snc=col*(1-ring[...,None])+out*ring[...,None]
    ft=lm*np.maximum(an,disc(sh,A2,max(4,ra-1.6)))
    R['q']=[np.dstack([thc,255*th]),H2,K2];R['c']=[np.dstack([snc,255*sn]),K2,A2];R['f']=[np.dstack([col,255*ft]),A2,TO,E];R['t'][1]=H2
    print(id,'rk',round(rk,1),'ra',round(ra,1),'rh',round(rh,1),'L1',round(np.hypot(*(K2-H2))),'L2',round(np.hypot(*(A2-K2))),'H',H2-o,'K',K2-o,'A',A2-o)
    G=3;O={}
    for k,v in R.items():
        I=v[0];mk=(I[...,3]>40).astype(np.uint8);n_,lb,st,_=cv2.connectedComponentsWithStats(mk,connectivity=8);big=st[1:,4].max()
        for i in range(1,n_):
            if st[i,4]<60 and st[i,4]<big:I[...,3]=np.where(cv2.dilate((lb==i).astype(np.uint8),np.ones((3,3),np.uint8))>0,0,I[...,3])
        ys,xs=np.where(I[...,3]>10);x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1;J=np.zeros((y1-y0+2*G,x1-x0+2*G,4),np.float32);J[G:-G,G:-G]=I[y0:y1,x0:x1];off=np.array([x0-G,y0-G],float);O[k]=[J]+[np.array(p)-off for p in v[1:]]
    hip=H2;at={k:[float(v) for v in(R[k][1]-hip)] for k in'asb'}
    return O,at,h0
def packB(O):
    far={}
    for k in'qcf':
        J=O[k][0].copy();c=J[...,:3];L=c.mean(axis=2,keepdims=True)/255;J[...,:3]=c*(.58+.14*L)*np.array([.98,.98,1.06]);far[k+'2']=[J]
    J=O['b'][0].copy();J[...,:3]*=.86;O['b'][0]=J
    items=[(k,O[k][0]) for k in O]+[(k,far[k][0]) for k in far];items.sort(key=lambda t:-t[1].shape[0])
    W=max(520,max(i[1].shape[1] for i in items));x=y=0;rowh=0;pos={}
    # susun rak
    for k,J in items:
        hh,ww=J.shape[:2]
        if x+ww>W:x=0;y+=rowh;rowh=0
        pos[k]=[x,y,ww,hh];x+=ww;rowh=max(rowh,hh)
    A=np.zeros((y+rowh,W,4),np.float32)
    for k,J in items:p=pos[k];A[p[1]:p[1]+p[3],p[0]:p[0]+p[2]]=J
    return A,pos
def buildB(ids):
    f=C.OUT+'metab.json';M=json.load(open(f)) if os.path.exists(f) else {}
    r1=lambda v:round(float(v),1)
    for id in ids:
        O,at,h0=cutB(id);A,pos=packB(O);Image.fromarray(np.clip(A,0,255).astype(np.uint8),'RGBA').save(C.OUT+id+'_b.webp',quality=91,method=6,exact=True)
        m={'h':h0}
        for k in O:m[k]=pos[k]+[r1(v) for p in O[k][1:] for v in p]
        for k in'qcf':m[k+'2']=pos[k+'2'][:2]
        m['at']={k:[r1(v) for v in at[k]] for k in at};M[id]=m;print(A.shape,os.path.getsize(C.OUT+id+'_b.webp')//1024,'KB')
    json.dump(M,open(f,'w'))
if __name__=='__main__':buildB(sys.argv[1:] or list(B))
