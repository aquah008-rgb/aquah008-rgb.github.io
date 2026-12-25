# tulis gambar baru tiga skin (Sakura Mandala, Angin Perak, Amaterasu) ke kageblade/assets
import os,json
from susun3 import *
from lari3 import *
import lari_r,kaki3,kartu3
from daftar import D
B='/home/claude/bak174/'
def sv(a,p,q):a=a.copy();a[...,:3][a[...,3]==0]=0;Image.fromarray(a).save(p,'WEBP',quality=q,method=6,alpha_quality=100);k=p[len(D):];print(f'{k:22s}{os.path.getsize(B+k)//1024:4d} -> {os.path.getsize(p)//1024:4d} KB',Image.open(p).size)
R={}
for n in RAW:
    A,F=strip(n);sv(A,D+f'spr/{n}_f.webp',90);R[n]=F
    # rig lari
    g=np.array(Image.open(B+f'rig/{n}_g.webp').convert('RGBA'))
    if n=='hanask':
        g=kaki3.kaki(g)
        for x in(233,326): # titik terang kecil sisa tali di paha
            t=g[28:54,x+53:x+72];m=(t[...,:3].min(2)>118)&(t[...,3]>40);b=cv2.medianBlur(t[...,:3],7);t[...,:3][m]=np.minimum(b,95)[m]
    _,old,o=badan(n);o=rapikan(old,o);p=14;w,h=TW[n],old.shape[0]-2*p;c=o[p:p+h,p:p+w];md=MOD[n];c=warnai(c,md.masker(c,7),getattr(md,'T_',md.T));g[:,:w]=c;sv(g,D+f'rig/{n}_g.webp',90)
    for d,a in kartu3.buat(n).items():sv(a,D+f'{d}/{n}.webp',92)
json.dump(R,open('/home/claude/putih/meta174.json','w'));print(json.dumps(R))
