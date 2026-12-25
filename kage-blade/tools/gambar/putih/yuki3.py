# potong ulang skin Arctic Polaris (Yuki); warna rambut tetap (sudah sama dengan Yuki asli)
import sys,json
from susun3 import *
N='yukisk'
from lari3 import *
import kartu3,kaki4,os
from daftar import D
B='/home/claude/bak175/'
def sv(a,p,q):a=a.copy();a[...,:3][a[...,3]==0]=0;Image.fromarray(a).save(p,'WEBP',quality=q,method=6,alpha_quality=100);k=p[len(D):];print(f'{k:22s}{os.path.getsize(B+k)//1024:4d} -> {os.path.getsize(p)//1024:4d} KB',Image.open(p).size)
def rig():
    g=np.array(Image.open(B+f'rig/{N}_g.webp').convert('RGBA'));g=kaki4.kaki(g)
    for x in(239,338):t=g[18:32,x+42:x+58];m=t[...,:3].min(2)>96;t[...,:3][m]=np.median(t[...,:3][~m],0).astype(np.uint8)
    _,old,o=badan(N);o=rapikan(old,o);p=14;w,h=TW[N],old.shape[0]-2*p;g[:,:w]=o[p:p+h,p:p+w];return g
if __name__=='__main__':
    A,F=strip(N);sv(A,D+f'spr/{N}_f.webp',90);sv(rig(),D+f'rig/{N}_g.webp',90)
    for d,a in kartu3.buat(N).items():sv(a,D+f'{d}/{N}.webp',92)
    json.dump({N:F},open('/home/claude/putih/meta175.json','w'));print(F)
