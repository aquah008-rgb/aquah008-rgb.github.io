# badan atas rig lari 18 skin: potong ulang dari lembar mentah lari (pose 0), kaki dibuang mengikuti batas lama
import json,sys
from kupas import *
import lari3
from semua import SK
PR=json.load(open('/home/claude/putih/r4r.json'));G=json.load(open('/home/claude/putih/rigmeta.json'));PAD=14
PDR={'kuyev':[(235,713,608,954,50)],'hayev':[(300,786,664,1001,66)],'ginsk':[(237,597,649,801,60)],'ginev':[(280,760,663,908,66),(516,779,516,779,74)],'rensk':[(255,740,425,885,62),(550,750,496,787,56)],'renev':[(222,575,434,719,36),(559,518,651,621,36)],'yukiev':[(200,570,633,804,70)],'hanaev':[(181,630,92,667,40),(520,354,643,473,40)],'kasev':[(184,701,63,643,44),(598,760,512,844,44)],'ariev':[(196,696,110,629,40),(594,791,511,867,40)]}
BUANG={} # potongan lepas yang dibuang (koordinat rig), JAGA: potongan lepas yang dipertahankan
GELAPR={'tarosk':[(343,845),(385,882),(330,828),(356,862),(526,528),(530,538)]} # bayangan gelap di antara bilah dan jubah, bukan lubang
def badan(n):
    g=np.array(Image.open(f'/home/claude/bak176/rig/{n}_g.webp').convert('RGBA'));t=G[n]['t'];w,h=int(t[2]),int(max(t[3],1));H=g.shape[0];old=np.zeros((H+2*PAD,w+2*PAD,4),np.uint8);old[PAD:PAD+h,PAD:PAD+w]=g[:h,:w]
    L=Lembar(n,berkas='run',pd=[PDR[n]] if n in PDR else [[]],gelap_=GELAPR.get(n,()));k,l,st,_=cv2.connectedComponentsWithStats(L.body.astype(np.uint8),connectivity=8);sx,sy,tx,ty=PR[n][0]/1000,PR[n][1]/1000,PR[n][2],PR[n][3];x,y=int((t[4]+10+tx)/sx),int((t[5]-40+ty)/sy);u=l[y,x];assert u>0,(n,x,y)
    M=l==u;D=cv2.distanceTransform((~M).astype(np.uint8),cv2.DIST_L2,5);xm=(tx+w+6)/sx
    for i in range(1,k):
        if i!=u and st[i][4]>=8 and st[i][0]<xm and D[l==i].min()<_S_JAUH.get(n,2.5):M|=l==i
    lain=L.body&~M&(D>6);P=susun(L,0,M,lain=lain if lain.any() else None);o=tulis(P,PR[n],w+2*PAD,H+2*PAD,dx=PAD,dy=PAD);return L,old,o
_S_JAUH={}
from lari18b import BILAH,SISA,KULIT
def halus(sh,P,SS=4):
    m=np.zeros((sh[0]*SS,sh[1]*SS),np.uint8);cv2.fillPoly(m,[np.int32(np.round((np.array(P,float)+PAD+.5)*SS))],255);return cv2.resize(m,(sh[1],sh[0]),interpolation=cv2.INTER_AREA).astype(np.float32)/255
def bilah2(r):
    """Kasumi: pedang kedua terhalang paha di lembar asli; bagian yang tertutup disambung"""
    import tambal as T
    n='kassk';im=cv2.cvtColor(cv2.imread('/home/claude/sheets/'+SK[n]+'/run.jpg'),cv2.COLOR_BGR2RGB)[:1100,:760];sx,sy,tx,ty=PR[n][0]/1000,PR[n][1]/1000,PR[n][2],PR[n][3];q=lambda P:[((x+tx+.5)/sx-.5,(y+ty+.5)/sy-.5) for x,y in P];sh=im.shape[:2]
    U=[(206.5,179.2),(196,189.2),(188,196.4),(180,202.9),(174.5,206.4)];W=[(208.5,187.3),(198,196.7),(190,203.1),(182,209),(177,212.3)];ka=pol(sh,q([(228,160),U[0],W[0],(231.5,166)]));uj=pol(sh,q([U[4],(172,208.2),(163,213.6),(153,220),(153.5,222.2),(160,222.2),(170,219),W[4]]));h=pol(sh,q(U+W[::-1]))
    o,a=T.searah(im,ka|uj,h,(-.765,.644));o=np.where(h[...,None],o,im);m=(ka|uj|h).astype(np.float32);sm=cv2.GaussianBlur(im.max(2).astype(np.float32),(0,0),.9);m=np.where(uj&~h,np.clip((sm-14)/30,0,1),m);m=cv2.GaussianBlur(m,(0,0),.7);P=np.dstack([o.astype(np.float32)*m[...,None],m*255]);b=tulis(P,PR[n],r.shape[1],r.shape[0],dx=PAD,dy=PAD).astype(np.float32);A=r[...,3:]/255;B=b[...,3:]/255;O=A+B*(1-A);c=np.where(O>0,(r[...,:3]*A+b[...,:3]*B*(1-A))/np.maximum(O,1e-3),0);return np.dstack([c,O[...,0]*255])
def selesai(n,old,o):
    r=lari3.rapikan(old,o).astype(np.float32);sh=r.shape[:2];B=np.zeros(sh,np.float32)
    if n in BILAH:
        u,l=BILAH[n];B=halus(sh,list(u)+list(l)[::-1]);r=o.astype(np.float32)*B[...,None]+r*(1-B[...,None])*1. if False else np.where(B[...,None]>.5,o.astype(np.float32),r)
    al=r[...,3]
    for P in SISA.get(n,[]):al=al*np.maximum(1-halus(sh,P),B)
    for x0,y0,x1,y1 in KULIT.get(n,[]):
        c=r[y0+PAD:y1+PAD,x0+PAD:x1+PAD];m=(c[...,0]>165)&(c[...,0]>c[...,2]+22);m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5),np.uint8));m=cv2.dilate(m,np.array([[0,1,0],[1,1,1],[0,1,0]],np.uint8))*(c[...,0]>90);al[y0+PAD:y1+PAD,x0+PAD:x1+PAD]*=1-np.clip(cv2.GaussianBlur(m.astype(np.float32),(0,0),.8)*1.25,0,1)
    r[...,3]=al
    if n=='kassk':r=bilah2(r)
    al=r[...,3];k,l,st,_=cv2.connectedComponentsWithStats((al>40).astype(np.uint8),connectivity=8);ut=1+int(np.argmax(st[1:,4]));D=cv2.distanceTransform((l!=ut).astype(np.uint8),cv2.DIST_L2,5)
    for i in range(1,k):
        if i!=ut and (st[i][4]<30 or D[l==i].min()>3.2) and n not in TETAP:r[l==i,3]=0
    r=r.round().clip(0,255).astype(np.uint8);r[r[...,3]==0]=0;return r
TETAP=()
if __name__=='__main__':
    from daftar import atas
    from zoom import grid
    from PIL import ImageDraw
    S=[];z=float(sys.argv[2])
    for n in sys.argv[3:]:
        L,old,o=badan(n);K=lari3.buang_kaki(old,o,150);v=np.array(atas(o,(196,204,208)));v[K]=(v[K]*.45+np.array([255,0,0])*.55).astype(np.uint8);v=Image.fromarray(v);S.append(v.resize((round(v.width*z),round(v.height*z)),Image.LANCZOS));print(n,old.shape,int(K.sum()),flush=True)
    grid(S,sys.argv[1],2000)
