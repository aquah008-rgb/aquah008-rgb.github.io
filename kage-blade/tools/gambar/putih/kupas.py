# potong ulang skin dari lembar mentah berlatar hitam: badan utuh, lubang bersih, cahaya pedang lembut
import cv2,numpy as np,json
from PIL import Image
from lembar import src
RAW={'ariask':'aria2','hanask':'hana3','kohsk':'koh3'};from semua import SK
LB={**RAW,'yukisk':'yuki3',**SK};PAS=json.load(open('/home/claude/putih/r4.json'));K3=np.ones((3,3),np.uint8);K4=np.array([[0,1,0],[1,1,1],[0,1,0]],np.uint8)
PD={ # pedang: pangkal, ujung, jari-jari cahaya, per pose (koordinat lembar mentah)
'ariask':[[(345,625,380,530,34),(300,705,190,780,20),(375,755,470,777,26)],[(515,510,407,595,40),(690,495,785,548,36)],[(1205,650,1342,588,40)],[(1205,815,1140,895,34),(1480,950,1336,1023,38)],[(1600,655,1478,638,32),(1852,650,1815,600,26)],[(2145,775,2243,852,34)],[(2460,810,2565,843,32)]],
'hanask':[[(125,710,35,760,50),(325,755,422,800,50)],[(480,475,403,548,50),(650,425,742,397,50)],[(880,765,772,785,50),(1255,660,1352,607,50)],[(1435,900,1532,932,48),(1425,1000,1340,1060,30)],[(1505,645,1468,558,50),(1830,685,1913,752,50)],[(1955,780,1863,832,50),(2205,690,2183,778,44)],[(2295,770,2230,710,46)]],
'kohsk':[[(135,725,55,780,48),(330,760,415,803,48)],[(460,500,383,547,48),(645,460,727,415,48)],[(885,780,778,818,48),(1225,670,1322,625,48)],[(1430,875,1508,927,46),(1475,1010,1550,1073,48)],[(1510,650,1420,688,48),(1825,700,1886,762,46)],[(1945,795,1866,855,48),(2200,640,2237,568,48)],[(2285,770,2210,733,48)]]}
PD['yukisk']=[[(360,647,440,733,46),(211,731,96,808,46)],[(507,447,404,533,46),(649,424,763,388,46)],[(896,753,780,800,46),(1220,653,1340,603,46)],[(1460,800,1407,740,40),(1416,973,1293,1071,46)],[(1533,627,1563,543,42),(1829,627,1927,691,46)],[(1913,733,1847,791,44),(2127,747,2217,824,46)],[(2313,800,2427,880,42)]]
GLOW={'ariask':(118,165,60),'hanask':(228,255,70),'kohsk':(6,40,90),'yukisk':(120,168,60)} # rentang warna cahaya (hue), saturasi minimum
PROF={'ariask':[255,166,86,46,34,22,12,7,4,0],'hanask':[255,145,98,87,74,55,36,20,8,0],'kohsk':[255,143,92,72,52,30,13,6,3,0],'yukisk':[255,142,82,68,57,42,26,14,7,0]}
KOTOR={'ariask':[(1250,640,1302,674)],'hanask':[],'kohsk':[],'yukisk':[]} # gumpal gelap sisa latar
import semua as _S
for _n in _S.SK:
    PD[_n]=_S.pd(_n) if _n in _S.PROF else [[]]*7
GLOW.update(_S.GLOW);PROF.update(_S.PROF)
AURA={'hayev':(112,152,62,80,25)} # selubung cahaya badan: (hue min, hue maks, terang maks, jenuh min, batas hitam)
GELAP={'ariask':[(1468,910)],'hanask':[],'kohsk':[(1691,860)],'yukisk':[]} # bayangan yang memang gelap, bukan lubang
AMB={'ariask':118,'hanask':150,'kohsk':138}
INTI={'yukisk':[(233,693),(613,640),(980,707),(1333,867),(1720,627),(2060,653),(2393,640)],'ariask':[(200,700),(600,700),(980,720),(1370,850),(1720,680),(2090,760),(2350,700)],'hanask':[(200,720),(600,720),(985,720),(1340,900),(1720,700),(2040,720),(2410,720)],'kohsk':[(230,720),(590,740),(990,740),(1370,840),(1700,700),(2050,740),(2410,740)]}
def seg(sh,p,q):
    yy,xx=np.mgrid[0:sh[0],0:sh[1]].astype(np.float32);d=np.float32([q[0]-p[0],q[1]-p[1]]);t=np.clip(((xx-p[0])*d[0]+(yy-p[1])*d[1])/max(1.,(d**2).sum()),0,1);return np.hypot(xx-p[0]-t*d[0],yy-p[1]-t*d[1])
def pol(sh,P):m=np.zeros(sh,np.uint8);cv2.fillPoly(m,[np.int32(np.round(np.array(P)*8))],1,shift=3);return m>0
def banjir(benih,boleh):
    # rambatan 4 arah dari benih melalui piksel boleh
    n,l=cv2.connectedComponents((benih|boleh).astype(np.uint8),connectivity=4);ids=np.unique(l[benih]);return np.isin(l,ids[ids>0])
class Lembar:
    def __init__(s,n,T=17,berkas='fight',pd=None,gelap_=(),kotor=()):
        run=berkas!='fight';pd=pd if run else PD.get(n,[[]]*7);gelap_=gelap_ if run else GELAP.get(n,());kotor=kotor if run else KOTOR.get(n,())
        s.n=n;im=cv2.cvtColor(cv2.imread('/home/claude/sheets/'+LB[n]+'/'+berkas+'.jpg'),cv2.COLOR_BGR2RGB);im=__import__('pelat').polos(im,run) if n=='tarosk' else im;s.im=im;sh=im.shape[:2];s.sh=sh;mx=im.max(2).astype(np.float32);sm=cv2.GaussianBlur(mx,(0,0),.9);h=cv2.cvtColor(cv2.GaussianBlur(im,(0,0),1.1),cv2.COLOR_RGB2HSV_FULL).astype(np.int32);s.mx,s.sm=mx,sm
        gelap=sm<T
        if n in AURA: # selubung cahaya di sekitar badan ikut dianggap latar
            al,ah,av,as_,tg=AURA[n];gelap=(sm<tg)|((sm<av)&(h[...,0]>=al)&(h[...,0]<=ah)&(h[...,1]>=as_))
        if n in _S.KETAT:
            # skin baru: latar asli selalu punya inti hitam pekat (<5); lipatan baju gelap tidak
            hitam=sm<7;k,l,st,_=cv2.connectedComponentsWithStats(hitam.astype(np.uint8),connectivity=4);tepi=set(np.unique(np.concatenate([l[0],l[-1],l[:,0],l[:,-1]])))-{0};bg=np.isin(l,list(tepi));pk=np.bincount(l.ravel(),weights=(sm<4).ravel().astype(np.float64),minlength=k);s.calon=[]
            for i in range(1,k):
                if i in tepi or st[i][4]<14:continue
                x,y,w,hh=[int(v) for v in st[i][:4]];ya=pk[i]/st[i][4]>.4 and st[i][4]>=24
                if any(x-3<=p<=x+w+3 and y-3<=q<=y+hh+3 for p,q in gelap_):ya=False
                s.calon.append((int(st[i][4]),x,y,w,hh,round(float(pk[i]/st[i][4]),2),ya))
                if ya:bg|=l==i
            for _ in range(3):bg=((cv2.dilate(bg.astype(np.uint8),K4)>0)&gelap)|bg
            if _S.LUB.get(n+('_r' if run else '')): # lubang asli yang ditunjuk dengan titik
                k,l=cv2.connectedComponents((gelap&~bg).astype(np.uint8),connectivity=4)
                for x,y in _S.LUB[n+('_r' if run else '')]:
                    u=l[y,x]
                    if u:bg|=l==u
                    else:print('  LUB kosong',n,(x,y),round(float(sm[y,x]),1),bool(bg[y,x]))
        else:
            k,l,st,_=cv2.connectedComponentsWithStats(gelap.astype(np.uint8),connectivity=4);tepi=set(np.unique(np.concatenate([l[0],l[-1],l[:,0],l[:,-1]])))-{0};bg=np.isin(l,list(tepi))
            # lubang: gumpal hitam pekat di sela badan
            for i in range(1,k):
                if i in tepi or st[i][4]<30:continue
                if n in AURA and (st[i][4]<150 or float(sm[l==i].mean())>21):continue
                x,y,w,hh=[int(v) for v in st[i][:4]]
                if any(x-3<=p<=x+w+3 and y-3<=q<=y+hh+3 for p,q in gelap_):continue
                bg|=l==i
        if n in AURA: # celah gelap sempit (garis tepi baju) bukan latar
            E=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7));o=cv2.morphologyEx(cv2.copyMakeBorder(bg.astype(np.uint8),9,9,9,9,cv2.BORDER_REPLICATE),cv2.MORPH_OPEN,E)[9:-9,9:-9]>0
            for _ in range(3):o=((cv2.dilate(o.astype(np.uint8),K4)>0)&bg)|o
            bg=o
        lo,hi,ms=GLOW.get(n,(0,255,40));hu=((h[...,0]>=lo)&(h[...,0]<=hi)) if lo<=hi else ((h[...,0]>=lo)|(h[...,0]<=hi))
        if n in _S.REDUP: # cahaya sangat redup yang jauh dari pedang
            v_,s_=_S.REDUP[n];bg=banjir(bg,((sm<v_)&hu&(h[...,1]>=s_))|bg)
        s.bg0=bg.copy()
        zona=np.zeros(sh,bool);s.Z=[];jaga=np.zeros(sh,bool);DX=[0,1.5,2.5,4,6.5,10,14,18,23,28]
        for P in pd:
            z=np.zeros(sh,np.float32)
            for a,b,c,d,r in P:
                sg=seg(sh,(a,b),(c,d));core=((sm>150)&(sg<(40 if run else 20))).astype(np.uint8);k,l,st,_=cv2.connectedComponentsWithStats(core,connectivity=8);L=max([st[q][4] for q in range(1,k)] or [0]);core=np.isin(l,[q for q in range(1,k) if st[q][4]>.12*L]);dd=cv2.distanceTransform((~core).astype(np.uint8),cv2.DIST_L2,5)
                if n in _S.JAGA: # isi bilah (termasuk urat gelapnya) tidak ikut jadi cahaya
                    v0,s0,rr,kk=_S.JAGA[n];q_=((sm>v0)&((h[...,1]<s0)|(sm>135))&(sg<rr)).astype(np.uint8);q_=cv2.morphologyEx(q_,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(kk,kk)));jaga|=(q_>0)&(sg<rr)
                t=((np.mgrid[0:sh[0],0:sh[1]][1]-a)*(c-a)+(np.mgrid[0:sh[0],0:sh[1]][0]-b)*(d-b))/max(1.,float((c-a)**2+(d-b)**2));dk=(sg<r)&(t>-.12)
                if abs(c-a)+abs(d-b)<=1: # labu: cahaya hanya di sisi luar (atas sampai kanan)
                    an=np.degrees(np.arctan2(np.mgrid[0:sh[0],0:sh[1]][0]-b,np.mgrid[0:sh[0],0:sh[1]][1]-a));dk&=(an>-112)&(an<18)
                lim=np.minimum(np.interp(dd,DX,PROF.get(n,PROF['ariask']) if abs(c-a)+abs(d-b)>1 else [255,105,96,84,68,50,36,26,16,8])*(2.1 if run else 1.35)+(14 if run else 7),120);zona|=dk&(dd<28)&(sm<=lim);z=np.maximum(z,np.where(dk,np.clip((28-dd)/8,0,1),0))
            s.Z.append(z.astype(np.float32))
        for q in _S.LINDUNG.get(n,()) if not run else ():jaga|=pol(sh,q)
        bg&=~jaga;cahaya=zona&~jaga&((hu&(h[...,1]>=ms))|(sm<T+8));g=banjir(bg,cahaya|bg);s.glow=(g|bg)&(np.max(s.Z,0)>0);s.bg=bg|g;body=~s.bg
        if n in _S.PROF: # celah sempit antara bilah dan baju gelap: itu badan yang tersinari, bukan latar
            k,l,st,_=cv2.connectedComponentsWithStats(body.astype(np.uint8),connectivity=8);b_=np.isin(l,[i for i in range(1,k) if st[i][4]>400]);q=(cv2.morphologyEx(b_.astype(np.uint8),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,11)))>0)&s.glow&~s.bg0&~body&(sm>=17)
            for P in pd:
                for a,b,c,d,r in P:
                    if abs(c-a)+abs(d-b)<=1:q&=~(seg(sh,(a,b),(c,d))<60)
            body|=q;s.bg&=~q;s.glow&=~q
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
        for i,q in enumerate(_S.API.get(n+('_r' if run else ''),())): # api ungu: terang jadi cahaya, gelapnya tembus
            for x0,y0,x1,y1 in q or ():
                m=np.zeros(sh,bool);m[y0:y1,x0:x1]=1;m&=((h[...,0]>=170)&(h[...,0]<=208)&(h[...,1]>=95))|(sm<22);m=banjir(m&(s.bg|(sm<22)),m);body[m]=0;s.bg[m]=1;s.glow[m]=1;s.Z[i]=np.where(m,1,s.Z[i]).astype(np.float32)
                if run: # serpih gelap yang tertinggal di dalam api
                    k,l,st,_=cv2.connectedComponentsWithStats(body.astype(np.uint8),connectivity=4)
                    for u in range(1,k):
                        a_,b_,w_,h_,c_=st[u]
                        if c_<420 and a_>=x0 and b_>=y0 and a_+w_<=x1 and b_+h_<=y1:m=l==u;body[m]=0;s.bg[m]=1;s.glow[m]=1;s.Z[i]=np.where(m,1,s.Z[i]).astype(np.float32)
        # kembang api kecil (cahaya murni): kegelapan di sekitarnya tembus, sinarnya jadi cahaya
        for i,q in enumerate(_S.KILAU.get(n+('_r' if run else ''),())):
            if not q:continue
            m=pol(sh,q);body[m]=0;s.bg[m]=1;s.glow[m]=1;s.Z[i]=np.where(m,1,s.Z[i]).astype(np.float32)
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
def lepas(b,inti,tambah=(),log=False):
    """dua pose yang bersentuhan tipis dipisah di bagian tersempit (kikis lalu tumbuhkan lagi)"""
    b=b.copy();TT=[(x,y,i) for i,(x,y) in enumerate(inti)]+[tuple(t) for t in tambah]
    for _ in range(12):
        k,l=cv2.connectedComponents(b.astype(np.uint8),connectivity=4);g={}
        for x,y,i in TT:g.setdefault(int(l[y,x]),set()).add(i)
        c=[u for u,v in g.items() if u and len(v)>1]
        if not c:return b
        u=c[0];m=l==u;ys,xs=np.where(m);x0,y0,x1,y1=xs.min(),ys.min(),xs.max()+1,ys.max()+1;m=m[y0:y1,x0:x1];S=[(x-x0,y-y0,i) for x,y,i in TT if l[y,x]==u];P=cv2.copyMakeBorder(m.astype(np.uint8),1,1,1,1,cv2.BORDER_CONSTANT);dt=cv2.distanceTransform(P,cv2.DIST_L2,5)[1:-1,1:-1];ok=False
        for r in np.arange(1,16,.5):
            e=dt>r;kk,ll=cv2.connectedComponents(e.astype(np.uint8),connectivity=4);v=[int(ll[y,x]) for x,y,i in S]
            if 0 in v:continue
            h={}
            for q,(x,y,i) in zip(v,S):h.setdefault(q,set()).add(i)
            if all(len(z)==1 for z in h.values()):ok=True;break
            if len(h)>1:ok=True;break
        assert ok,('tidak bisa dipisah',S,(x0,y0))
        # tumbuhkan kembali label di dalam badan
        lab=np.zeros(m.shape,np.int32)
        for q in h:lab[ll==q]=q
        K=np.array([[0,1,0],[1,1,1],[0,1,0]],np.uint8);ids=list(h)
        for it in range(4000):
            ch=0;kos=m&(lab==0)
            if not kos.any():break
            for q in ids:
                d=(cv2.dilate((lab==q).astype(np.uint8),K if it%2 else np.ones((3,3),np.uint8))>0)&kos&(lab==0)
                if d.any():lab[d]=q;ch=1
            if not ch:break
        bd=np.zeros(m.shape,bool)
        for q in ids:o=np.isin(lab,[z for z in ids if z!=q]);bd|=(lab==q)&(cv2.dilate(o.astype(np.uint8),K)>0)&(np.array(q)>0)
        # cukup satu sisi yang dikosongkan
        first=ids[0];bd2=np.zeros(m.shape,bool)
        for a,q in enumerate(ids):o=np.isin(lab,ids[a+1:]);bd2|=(lab==q)&(cv2.dilate(o.astype(np.uint8),K)>0)
        yy,xx=np.where(bd2)
        if log:print('  dipisah otomatis r',r,'pose',[sorted(z) for z in h.values()],'garis',(int(xx.min()+x0),int(yy.min()+y0),int(xx.max()+x0),int(yy.max()+y0)),'panjang',len(xx))
        w=b[y0:y1,x0:x1];w[bd2]=0
    return b
def pisah2(L,isi_=True,log=False):
    """skin lain: pisahkan senjata yang menimpa pose sebelah, lalu isi bagian badan yang tertutup"""
    import tambal as T
    n=L.n;b=L.body.copy();sh=L.sh;ov=_S.TIMPA.get(n,[]);W=[];RG=[];E5=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5))
    for q in ov:
        p=pol(sh,q['p']);W.append(p);r=(cv2.dilate(p.astype(np.uint8),E5)>0)&~p;RG.append(r);b&=~(p|r)
    for p in _S.POTONG.get(n,[]): # garis pemisah dua pose yang bersentuhan
        g=np.zeros(sh,np.uint8);cv2.polylines(g,[np.int32(np.array(p)*8)],False,1,1,shift=3);b&=~(g>0)
    for p in _S.HAPUS.get(n,[]):b&=~pol(sh,p) # sampah
    b=lepas(b,_S.INTI[n],_S.SERPIH.get(n,()),log)
    k,l,st,ce=cv2.connectedComponentsWithStats(b.astype(np.uint8),connectivity=4);ut=[int(l[y,x]) for x,y in _S.INTI[n]];assert 0 not in ut and len(set(ut))==7,(n,ut,[int(st[u][4]) for u in ut])
    M=[l==u for u in ut];L.serpih=[]
    for x,y,j in _S.SERPIH.get(n,()): # potongan badan yang terpisah oleh senjata: titik -> pose
        u=int(l[y,x]);assert u and u not in ut[:7],(n,x,y,u,int(st[u][4]));M[j]=M[j]|(l==u);ut.append(u)
    WD=cv2.distanceTransform((~np.any(W,0)).astype(np.uint8),cv2.DIST_L2,5) if W else np.full(sh,99,np.float32);D=np.stack([cv2.distanceTransform((~m).astype(np.uint8),cv2.DIST_L2,5) for m in M])
    for i in range(1,k):
        if i in ut or st[i][4]<8:continue
        x,y,w,h=[int(v) for v in st[i][:4]];m=l==i
        if st[i][4]<90 and WD[m].min()<5:continue
        if WD[m].min()<4.5: # potongan badan yang terpotong pedang pose lain
            c=[(int((m&(cv2.dilate(p.astype(np.uint8),np.ones((9,9),np.uint8))>0)).sum()),q['b']) for q,p in zip(ov,W) if q['b'] is not None]
            if c:
                j=max(c)[1];M[j]=M[j]|m;L.sambung=getattr(L,'sambung',[])+[(int(st[i][4]),x,y,w,h,j)];continue
        dm=[float(d[m].min()) for d in D];j=int(np.argmin(dm))
        if dm[j]>_S.JAUH.get(n,3.2):L.serpih.append((int(st[i][4]),x,y,w,h,j,round(dm[j],1)));continue
        M[j]=M[j]|m
    for q,p,r in zip(ov,W,RG):
        own=cv2.dilate(M[q['a']].astype(np.uint8),E5)>0;M[q['a']]=M[q['a']]|(p&L.body)|(r&own&L.body)
    g=L.body&~np.any(M,0) # garis pemisah: kembalikan ke pose terdekat
    if n in _S.POTONG:
        D=np.stack([cv2.distanceTransform((~m).astype(np.uint8),cv2.DIST_L2,5) for m in M]);j=D.argmin(0);z=np.zeros(sh,np.uint8)
        for p in _S.POTONG[n]:cv2.polylines(z,[np.int32(np.array(p)*8)],False,1,1,shift=3)
        for i in range(7):M[i]=M[i]|(g&(z>0)&(j==i)&(WD>3))
    isi=[L.im]*7;al=[None]*7
    if isi_ and ov:
        hl=[]
        for q,p in zip(ov,W):r=q.get('l',4);hl.append(cv2.dilate((pol(sh,q['h']) if 'h' in q else p).astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,)*2))>0)
        V=[]
        for i in range(7):
            v=~(L.glow&~M[i])
            for q,h in zip(ov,hl):
                if q['b']==i:v&=~h
            V.append(v)
        M0=[m.copy() for m in M]
        for q,h,p in zip(ov,hl,W):
            i=q['b']
            if i is None:continue
            if log:print(n,'pose',i,'tertutup pose',q['a'],'luas',int(h.sum()))
            kw={k_:q[k_] for k_ in('pose','ths','scs','R','pakai','flow','maks') if k_ in q}
            if q.get('kosong'):M[i]&=~h;continue
            M[i]&=~h&~(cv2.dilate(p.astype(np.uint8),E5)>0)
            cr=q.get('cara','tempel')
            if cr in('jbt','arah'):
                o,a=T.jembatan(isi[i],M[i],h,q.get('u')) if cr=='jbt' else T.searah(isi[i],M[i],h,q['d'],q.get('sisi','dua'));isi[i]=o;M[i]=(M[i]&~h)|(h&(a>.5));continue
            for hs,sisa in T.ruas(h,q.get('seg',0)):
                VV=list(V);VV[i]=V[i]|(h&~sisa);yh,xh=np.where(hs);ch=(xh.mean(),yh.mean());I=_S.INTI[n];ac=(ch,[(I[j][0]+ch[0]-I[i][0],I[j][1]+ch[1]-I[i][1]) for j in range(7)],q.get('tol',70),q.get('lam',.03)) if q.get('lam',.03) else None;o,a,_=T.isi(isi[i],[M[i] if j==i else M0[j] for j in range(7)],VV,i,hs,know=VV[i]&~sisa,log=log,acu=ac,**kw);isi[i]=o;M[i]=(M[i]&~hs)|(hs&(a>.5))
    # buang serpih kecil sisa tepi pedang
    for i in {q['b'] for q in ov if q['b'] is not None}:
        k,l,st,_=cv2.connectedComponentsWithStats(M[i].astype(np.uint8),connectivity=8)
        for u in range(1,k):
            if st[u][4]<120 and (np.any(hl,0)&(l==u)).any():M[i][l==u]=0
    L.al=al;return M,isi
def pisah(L):
    """mask badan per pose + gambar isi per pose"""
    if L.n in _S.SK:return pisah2(L)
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
