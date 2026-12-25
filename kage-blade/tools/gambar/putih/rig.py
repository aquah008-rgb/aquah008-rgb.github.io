# bersihkan potongan badan lari (_g)
from daftar import *
G={'ren':[0],'aria':[],'hana':[1,2,3],'taro':[],'yuki':[10,14],'daiki':[],'kasumi':[0],'rai':[],'kohaku':[3],'kage':[],'hayate':[11,14,18,19],'foeT':[0],'foeR':[],'sam':[],'oni':[0],'gen':[0],'hanz':[],'kuro':[0,6,9,12]}
def _ren(o):
    # rambut lari disamakan dengan rambut saat bertarung (merah tua)
    f=np.array(Image.open('/home/claude/bak173/spr/ren_f.webp').convert('RGBA'))[:288,:248];yy,xx=np.mgrid[0:o.shape[0],0:o.shape[1]]
    def rb(a,box):
        h=cv2.cvtColor(a[...,:3],cv2.COLOR_RGB2HSV_FULL).astype(int);m=np.zeros(a.shape[:2],bool);m[box[1]:box[3],box[0]:box[2]]=1;return m&(a[...,3]>30)&(h[...,2]<150)&((h[...,0]<34)|(h[...,0]>245))
    mg=rb(o,(118,0,202,62))&~((yy>44)&(xx<140))&~((yy>52)&(xx<150));mf=rb(f,(96,0,172,46));A=cv2.cvtColor(o[...,:3],cv2.COLOR_RGB2LAB).astype(np.float32);B=cv2.cvtColor(f[...,:3],cv2.COLOR_RGB2LAB).astype(np.float32)
    ma,sa,mb,sb=A[mg].mean(0),A[mg].std(0),B[mf].mean(0),B[mf].std(0);C=A.copy();C[mg]=(A[mg]-ma)*np.clip(sb/np.maximum(sa,1),.7,1.6)+mb;n=cv2.cvtColor(np.clip(C,0,255).astype(np.uint8),cv2.COLOR_LAB2RGB);o=o.copy();o[...,:3][mg]=n[mg];return o
def _aria(o):
    # hijau lari disamakan dengan hijau toska saat bertarung
    h=cv2.cvtColor(o[...,:3],cv2.COLOR_RGB2HSV_FULL).astype(np.float32);m=(o[...,3]>8)&(h[...,0]>58)&(h[...,0]<150)&(h[...,1]>34);w=np.clip((h[...,1]-34)/24,0,1)*m
    H=h.copy();H[...,0]=h[...,0]*(1-w)+w*(123+(h[...,0]-107)*.45);H[...,1]=h[...,1]*(1-w)+w*np.minimum(h[...,1]*1.6,118+h[...,1]*.2);v=h[...,2];H[...,2]=np.clip(v*(1+w*np.interp(v,[40,80,110,150],[-.05,.06,.2,.22])),0,255);n=cv2.cvtColor(H.astype(np.uint8),cv2.COLOR_HSV2RGB_FULL);o=o.copy();o[...,:3][m]=n[m];return o
WR={'ren':_ren,'aria':_aria}
def garap_g(h,base='/home/claude/bak173/'):
    a=np.array(Image.open(base+f'rig/{h}_g.webp').convert('RGBA'));C,lb=cal(a,240,8);s=np.zeros(lb.shape,bool)
    for j in G[h]:s|=lb==C[j][0]
    # lubang cincin/tali kecil: putih yang dikelilingi garis gelap
    rgb=a[...,:3].astype(int);w=((rgb.min(2)>=228)&(a[...,3]>150)).astype(np.uint8);n,l2,st,_=cv2.connectedComponentsWithStats(w,connectivity=8);d=255-rgb.min(2)
    if h in('aria','kasumi','rai','taro','daiki','ren','kage','foeT','foeR'):
        for i in range(1,n):
            if 3<=st[i][4]<=40:
                m=l2==i;r=(cv2.dilate(m.astype(np.uint8),np.ones((5,5)))>0)&~m
                if (d[r]>120).mean()>.62 and max(st[i][2],st[i][3])<=7:s|=m
    o=bintik(buang(hapus(a,s,'g') if s.any() else a,lv=2,rF=2));return a,(WR[h](o) if h in WR else o)
if __name__=='__main__':
    from zoom import grid
    L=[]
    for h in G:a,o=garap_g(h);i=atas(o,(60,46,84));L.append(i.resize((round(i.width*1.6),round(i.height*1.6)),Image.LANCZOS))
    grid(L,'/tmp/z1.png',2500)
