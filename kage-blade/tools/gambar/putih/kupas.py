# potong ulang skin dari lembar mentah berlatar hitam: badan utuh, lubang bersih, cahaya pedang lembut
import cv2,numpy as np,json
from PIL import Image
from lembar import src
RAW={'ariask':'aria2','hanask':'hana3','kohsk':'koh3'};LB={**RAW,'yukisk':'yuki3'};PAS=json.load(open('/home/claude/putih/r4.json'));K3=np.ones((3,3),np.uint8);K4=np.array([[0,1,0],[1,1,1],[0,1,0]],np.uint8)
PD={ # pedang: pangkal, ujung, jari-jari cahaya, per pose (koordinat lembar mentah)
'ariask':[[(345,625,380,530,34),(300,705,190,780,20),(375,755,470,777,26)],[(515,510,407,595,40),(690,495,785,548,36)],[(1205,650,1342,588,40)],[(1205,815,1140,895,34),(1480,950,1336,1023,38)],[(1600,655,1478,638,32),(1852,650,1815,600,26)],[(2145,775,2243,852,34)],[(2460,810,2565,843,32)]],
'hanask':[[(125,710,35,760,50),(325,755,422,800,50)],[(480,475,403,548,50),(650,425,742,397,50)],[(880,765,772,785,50),(1255,660,1352,607,50)],[(1435,900,1532,932,48),(1425,1000,1340,1060,30)],[(1505,645,1468,558,50),(1830,685,1913,752,50)],[(1955,780,1863,832,50),(2205,690,2183,778,44)],[(2295,770,2230,710,46)]],
'kohsk':[[(135,725,55,780,48),(330,760,415,803,48)],[(460,500,383,547,48),(645,460,727,415,48)],[(885,780,778,818,48),(1225,670,1322,625,48)],[(1430,875,1508,927,46),(1475,1010,1550,1073,48)],[(1510,650,1420,688,48),(1825,700,1886,762,46)],[(1945,795,1866,855,48),(2200,640,2237,568,48)],[(2285,770,2210,733,48)]]}
PD['yukisk']=[[(360,647,440,733,46),(211,731,96,808,46)],[(507,447,404,533,46),(649,424,763,388,46)],[(896,753,780,800,46),(1220,653,1340,603,46)],[(1460,800,1407,740,40),(1416,973,1293,1071,46)],[(1533,627,1563,543,42),(1829,627,1927,691,46)],[(1913,733,1847,791,44),(2127,747,2217,824,46)],[(2313,800,2427,880,42)]]
GLOW={'ariask':(118,165,60),'hanask':(228,255,70),'kohsk':(6,40,90),'yukisk':(120,168,60)} # rentang warna cahaya (hue), saturasi minimum
PROF={'ariask':[255,166,86,46,34,22,12,7,4,0],'hanask':[255,145,98,87,74,55,36,20,8,0],'kohsk':[255,143,92,72,52,30,13,6,3,0],'yukisk':[255,142,82,68,57,42,26,14,7,0]}
KOTOR={'ariask':[(1250,640,1302,674)],'hanask':[],'kohsk':[],'yukisk':[]} # gumpal gelap sisa latar
GELAP={'ariask':[(1468,910)],'hanask':[],'kohsk':[(1691,860)],'yukisk':[]} # bayangan yang memang gelap, bukan lubang
AMB={'ariask':118,'hanask':150,'kohsk':138}
INTI={'yukisk':[(233,693),(613,640),(980,707),(1333,867),(1720,627),(2060,653),(2393,640)],'ariask':[(200,700),(600,700),(980,720),(1370,850),(1720,680),(2090,760),(2350,700)],'hanask':[(200,720),(600,720),(985,720),(1340,900),(1720,700),(2040,720),(2410,720)],'kohsk':[(230,720),(590,740),(990,740),(1370,840),(1700,700),(2050,740),(2410,740)]}
def seg(sh,p,q):
    yy,xx=np.mgrid[0:sh[0],0:sh[1]].astype(np.float32);d=np.float32([q[0]-p[0],q[1]-p[1]]);t=np.clip(((xx-p[0])*d[0]+(yy-p[1])*d[1])/(d**2).sum(),0,1);return np.hypot(xx-p[0]-t*d[0],yy-p[1]-t*d[1])
def pol(sh,P):m=np.zeros(sh,np.uint8);cv2.fillPoly(m,[np.int32(np.round(np.array(P)*8))],1,shift=3);return m>0
def banjir(benih,boleh):
    # rambatan 4 arah dari benih melalui piksel boleh
    n,l=cv2.connectedComponents((benih|boleh).astype(np.uint8),connectivity=4);ids=np.unique(l[benih]);return np.isin(l,ids[ids>0])
class Lembar:
    def __init__(s,n,T=17,berkas='fight',pd=None,gelap_=(),kotor=()):
        run=berkas!='fight';pd=pd if run else PD[n];gelap_=gelap_ if run else GELAP[n];kotor=kotor if run else KOTOR[n]
        s.n=n;im=cv2.cvtColor(cv2.imread('/home/claude/sheets/'+LB[n]+'/'+berkas+'.jpg'),cv2.COLOR_BGR2RGB);s.im=im;sh=im.shape[:2];s.sh=sh;mx=im.max(2).astype(np.float32);sm=cv2.GaussianBlur(mx,(0,0),.9);h=cv2.cvtColor(cv2.GaussianBlur(im,(0,0),1.1),cv2.COLOR_RGB2HSV_FULL).astype(np.int32);s.mx,s.sm=mx,sm
        gelap=sm<T;k,l,st,_=cv2.connectedComponentsWithStats(gelap.astype(np.uint8),connectivity=4);tepi=set(np.unique(np.concatenate([l[0],l[-1],l[:,0],l[:,-1]])))-{0};bg=np.isin(l,list(tepi))
        # lubang: gumpal hitam pekat di sela badan
        for i in range(1,k):
            if i in tepi or st[i][4]<30:continue
            x,y,w,hh=[int(v) for v in st[i][:4]]
            if any(x-3<=p<=x+w+3 and y-3<=q<=y+hh+3 for p,q in gelap_):continue
            bg|=l==i
        s.bg0=bg.copy()
        zona=np.zeros(sh,bool);s.Z=[];lo,hi,ms=GLOW[n];DX=[0,1.5,2.5,4,6.5,10,14,18,23,28]
        for P in pd:
            z=np.zeros(sh,np.float32)
            for a,b,c,d,r in P:
                sg=seg(sh,(a,b),(c,d));core=((sm>150)&(sg<(40 if run else 20))).astype(np.uint8);k,l,st,_=cv2.connectedComponentsWithStats(core,connectivity=8);L=max([st[q][4] for q in range(1,k)] or [0]);core=np.isin(l,[q for q in range(1,k) if st[q][4]>.12*L]);dd=cv2.distanceTransform((~core).astype(np.uint8),cv2.DIST_L2,5)
                t=((np.mgrid[0:sh[0],0:sh[1]][1]-a)*(c-a)+(np.mgrid[0:sh[0],0:sh[1]][0]-b)*(d-b))/float((c-a)**2+(d-b)**2);dk=(sg<r)&(t>-.12)
                lim=np.minimum(np.interp(dd,DX,PROF[n])*(2.1 if run else 1.35)+(14 if run else 7),120);zona|=dk&(dd<28)&(sm<=lim);z=np.maximum(z,np.where(dk,np.clip((28-dd)/8,0,1),0))
            s.Z.append(z.astype(np.float32))
        cahaya=zona&(((h[...,0]>=lo)&(h[...,0]<=hi)&(h[...,1]>=ms))|(sm<T+8));g=banjir(bg,cahaya|bg);s.glow=(g|bg)&(np.max(s.Z,0)>0);s.bg=bg|g;body=~s.bg
        # buang bintik gelap kecil di sekitar pedang
        z0=np.max(s.Z,0)>0;kc=body&(sm<85)&z0;k,l,st,_=cv2.connectedComponentsWithStats(kc.astype(np.uint8),connectivity=4);dk=cv2.dilate(s.bg.astype(np.uint8),K3)>0
        for i in range(1,k):
            if st[i][4]>=70:continue
            m=l==i
            if (m&dk).sum()>.35*st[i][4]:body[m]=0;s.bg[m]=1;s.glow[m]=1
        for x0,y0,x1,y1 in kotor:
            m=np.zeros(sh,bool);m[y0:y1,x0:x1]=1;m&=sm<95;body[m]=0;s.bg[m]=1;s.glow[m]=1
        k,l,st,_=cv2.connectedComponentsWithStats(body.astype(np.uint8),connectivity=8)
        for i in range(1,k):
            if st[i][4]<26:body[l==i]=0
        s.body=body
    def tutup(s,b):
        """alfa halus di tepi badan"""
        d=cv2.distanceTransform(b.astype(np.uint8),cv2.DIST_L2,5);a=np.where(b,np.clip((d-.2)/1.3,0,1),0);t=np.clip((s.sm-10)/34,0,1);a=np.where((d<2.6)&b,np.minimum(a,np.maximum(t,.25)),a);return a.astype(np.float32)
    def cahayanya(s,i,b,lain=None):
        m=s.glow&~b;al=np.clip((s.mx-7)*1.08,0,225)/255*s.Z[i];al=np.where(m,al,0)
        if lain is not None:
            d=cv2.distanceTransform((~lain).astype(np.uint8),cv2.DIST_L2,5);al=al*np.clip((d-3.5)/5,0,1)
        al=cv2.GaussianBlur(al.astype(np.float32),(0,0),.8);al=np.where(b,0,al);c=s.im.astype(np.float32);c=cv2.GaussianBlur(c,(0,0),1.2);u=c/np.maximum(c.max(2,keepdims=True),1)*255;return al,u
def susun(L,i,b,isi=None,lain=None):
    """premultiplied RGBA (0..1 alfa) ukuran mentah untuk pose i dengan mask badan b"""
    im=(isi if isi is not None else L.im).astype(np.float32);a=L.tutup(b);g,u=L.cahayanya(i,b,lain);A=a+g*(1-a);P=im*a[...,None]+u*(g*(1-a))[...,None];return np.dstack([P,A*255])
def tulis(P,pas,w,h,SS=3,dx=0,dy=0):
    sx,sy,tx,ty=pas[0]/1000,pas[1]/1000,pas[2]-dx,pas[3]-dy
    # titik akhir (x,y) <- mentah ((x+tx+.5)/sx-.5)
    M=np.float32([[1/(sx*SS),0,(tx+.5/SS)/sx-.5],[0,1/(sy*SS),(ty+.5/SS)/sy-.5]]);c=cv2.warpAffine(P,M,(w*SS,h*SS),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP);c=cv2.resize(c,(w,h),interpolation=cv2.INTER_AREA);A=c[...,3:];o=np.where(A>.8,c[...,:3]/np.maximum(A/255,1e-3),0);A=np.where(A<5,0,A);o=np.dstack([np.clip(o,0,255),np.clip(A,0,255)]).round().astype(np.uint8);o[...,:3][o[...,3]==0]=0;return o
C0=[(375,745),(400,758.5),(408,759.5),(414,764),(430,769),(450,773),(472,775.2),(465,778.5),(455,781),(440,782),(425,780.5),(405,777.5),(400,773),(380,765)] # ujung pedang kanan Aria pose 0 (menimpa syal pose 1)
SY=[(431,769),(457,773),(453,782),(450.5,788),(448,781.5),(441,780.5),(437,785),(424,784),(423,776),(431,770)] # syal pose 1 di balik pedang
def syal(im,s):
    # warna syal ditarik dari bagian atas pedang searah lipatan kain
    o=im.copy();ys,xs=np.where(cv2.dilate(s.astype(np.uint8),K3)>0)
    for y,x in zip(ys,xs):
        dy=y-764.0;sx=min(max(x+.45*dy,437),459);o[y,x]=im[int(764-.15*dy),int(round(sx))]
    e=s&~(cv2.erode(s.astype(np.uint8),K4)>0);yy,xx=np.mgrid[0:im.shape[0],0:im.shape[1]];e&=((xx>447)&(yy>772))|(xx<424);o[e]=(o[e]*.35).astype(np.uint8);return np.where(s[...,None],cv2.GaussianBlur(o,(0,0),.55),o)
def pisah(L):
    """mask badan per pose + gambar isi per pose"""
    n=L.n;b=L.body.copy();sh=L.sh;isi=[L.im]*7
    if n=='ariask':
        c=pol(sh,C0);b&=~c
    if n=='kohsk':
        yy,xx=np.mgrid[0:sh[0],0:sh[1]];g=np.zeros(sh,np.uint8);cv2.polylines(g,[np.int32(np.array([(1836,680),(1838,690),(1866,728),(1885,760),(1890,772)])*8)],False,1,1,shift=3);b&=~(g>0)
    k,l,st,ce=cv2.connectedComponentsWithStats(b.astype(np.uint8),connectivity=4);ut=[int(l[y,x]) for x,y in INTI[n]];assert len(set(ut))==7,ut
    M=[l==u for u in ut];D=np.stack([cv2.distanceTransform((~m).astype(np.uint8),cv2.DIST_L2,5) for m in M])
    for i in range(1,k):
        if i in ut or st[i][4]<8:continue
        m=l==i;j=int(np.argmin([d[m].min() for d in D]));M[j]=M[j]|m
    if n=='ariask':
        M[0]=M[0]|(c&L.body);s=pol(sh,SY);im=syal(L.im,s);isi=[L.im]+[im]*6;M[1]=(M[1]&~c)|s
    if n=='kohsk':
        # garis pemisah: kembalikan ke sisi kiri (pedang) atau kanan (rambut)
        q=(g>0)&L.body;M[4]=M[4]|q
    return M,isi
