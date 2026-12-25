# cari bagian badan yang tembus pandang (alfa setengah) di semua gambar
import sys,glob,os
from daftar import *
B=sys.argv[1] if len(sys.argv)>1 else '/home/claude/kageblade/assets/'
from zoom import grid
def cari(a,mn=40):
    al=a[...,3];m=((al>=20)&(al<=246)).astype(np.uint8);e=cv2.erode(m,np.ones((3,3),np.uint8));n,l,st,ct=cv2.connectedComponentsWithStats(e,connectivity=8);R=[]
    fl=(a[...,:3]*(al[...,None]/255.)+255*(1-al[...,None]/255.)).astype(np.uint8);h=cv2.cvtColor(fl,cv2.COLOR_RGB2HSV_FULL)
    for i in range(1,n):
        if st[i][4]<mn:continue
        q=l==i;R.append((int(st[i][4]),[int(v) for v in st[i][:4]],[int(v) for v in np.median(h[q],0)],int(np.median(al[q]))))
    return sorted(R,reverse=True)
if __name__=='__main__':
    for d in('spr','rig'):
        for f in sorted(glob.glob(B+d+'/*.webp')):
            nm=os.path.basename(f)[:-5]
            if nm.endswith('_r'):continue
            a=np.array(Image.open(f).convert('RGBA'));R=cari(a)
            if R:print(d,nm,'jumlah',len(R),'luas',sum(r[0] for r in R),'| kulit:',sum(r[0] for r in R if 2<=r[2][0]<=36 and r[2][1]>=8 and r[2][2]>190),'|',R[:4])
