import cv2,numpy as np
from lihat import *
from bersih import hapus
from tepi import buang,bintik
def cand(a,mn=234,ar=4):
    C,lb=cal(a);old=np.zeros(lb.shape,bool)
    for i,s,_ in C:old|=lb==i
    old=cv2.dilate(old.astype(np.uint8),np.ones((5,5)))>0
    rgb=a[...,:3].astype(int);al=a[...,3];w=((rgb.min(2)>=mn)&(rgb.max(2)-rgb.min(2)<=14)&(al>150)&~old).astype(np.uint8);n,l2,st,ct=cv2.connectedComponentsWithStats(w,connectivity=8);return[(i,st[i]) for i in range(1,n) if st[i][4]>=ar],l2
F={ # file: [(mode, indeks calon besar, indeks calon kecil)]
'ren_f':[('g',range(6),[12,16,22,23,25])],
'aria_f':[('g',range(2),[0,1,2,3,4,5])],
'hana_f':[('g',range(8),[])],
'taro_f':[('g',range(9),[2,4,5,6,7,8,9])],
'yuki_f':[('g',[1,2,3,5,9,15,18,19,23],[])],
'daiki_f':[('g',range(4),[16,17])],
'kasumi_f':[('g',range(3),[1,3,4,5])],
'rai_f':[('g',range(7),[2,5])],
'kohaku_f':[('g',[1,3,5,6,7,8,9,10,11,12,14,15],[])],
'kage_f':[('g',range(3),[0,1])],
'hayate_f':[('g',[9,10,18],[]),('k',[2,3,8,20],[])],
'rai_u':[('k',[j for j in range(37) if j not in(11,)],[])],
'kasumi_u':[('k',[j for j in range(42) if j not in(15,41)],[])],
'hayate_u':[('g',[9,10,16,25,27,33,34,36,41],[]),('k',[3,7,8,13,14,26,28,31,40,43,46,49,50],[])],
'daiki_u':[('g',[0,1,2,3,4],[]),('k',[5,6,7,8],[])],
'kohaku_u':[('g',[0,1,2],[]),('k',[3],[])],
'king_f':[('g',[0,2,3,4,5,6],[11,17,25,48]),('k',[1,8,9,10,11,12,13,14,16,17,18,19],[32,34,44])],
'gen_f':[('g',range(8),[22,42,50,52,53]),('k',[8],[])],
'foeT_f':[('g',range(5),[0,1,2,8,9,11,12,13,14])],
'foeR_f':[('g',range(3),[14,18,22])],
'sam_f':[('g',[2,3,6,8,10,11],[47,50,51])],
'oni_f':[('g',range(10),[15,16,19,20])],
'gen_u':[('g',[0,2,3,8,13,15,16,18],[20]),('k',[1,4,6,9,10,11,12,14,17],[22,59,64,66,69])],
'hanz_f':[('g',[4],[]),('k',[1,2,5,6,7,8,9],[])],
'kuro_f':[('g',[3,4,13],[]),('k',[24,25],[])],
'kuro_u':[('g',[1,7],[]),('k',[15],[])],
}
PJ={'kasumi_f':[],'kage_f':[(336,98,331),(980,90,955)]} # kulit yang tembus pandang dipadatkan; titik = kabut putih yang dibuang
def pejal(a,kabut):
    al=a[...,3].astype(np.float32)/255;fl=(a[...,:3]*al[...,None]+255*(1-al[...,None])).round().astype(np.uint8);h=cv2.cvtColor(fl,cv2.COLOR_RGB2HSV_FULL).astype(int);yy=np.mgrid[0:a.shape[0],0:a.shape[1]][0];K=np.ones((3,3),np.uint8);o=a.copy()
    k=((a[...,3]>=4)&(a[...,3]<=251)&(h[...,0]>=4)&(h[...,0]<=36)&(h[...,1]>=8)&(h[...,2]>(150 if kabut else 185))&(yy<165)).astype(np.uint8);n,l,st,_=cv2.connectedComponentsWithStats(k,connectivity=4);inti=np.zeros(k.shape,bool)
    for i in range(1,n):
        m=l==i
        if cv2.erode(m[max(0,st[i][1]-2):st[i][1]+st[i][3]+2,max(0,st[i][0]-2):st[i][0]+st[i][2]+2].astype(np.uint8),K).sum()>=9:inti|=m
    # tepi tipis di sekeliling tambalan ikut dipadatkan bila bukan tepi luar badan
    luar=cv2.dilate((a[...,3]<4).astype(np.uint8),K)>0;t=(cv2.dilate(inti.astype(np.uint8),K,iterations=2)>0)&(a[...,3]>=4)&(a[...,3]<=251)&~luar;m=inti|t
    if kabut:
        for x0,y0,x1,y1 in((378,75,424,109),(596,28,645,63),(1152,42,1206,78)):z=np.zeros(m.shape,bool);z[y0:y1,x0:x1]=1;m|=z&(a[...,3]>=4)&(a[...,3]<=251)&~luar
    o[...,:3][m]=fl[m];o[...,3][m]=255
    if kabut: # rona kulit wajah Kuroya disamakan dengan pose berdiri
        n,l,st,_=cv2.connectedComponentsWithStats(cv2.dilate(m.astype(np.uint8),K),connectivity=8)
        for i in range(1,n):
            q=(l==i)&m;g=q&(h[...,2]>225)
            if g.sum()>25:f=np.array([247,218,215.])/np.median(fl[g],0);o[...,:3][q]=np.clip(fl[q]*np.minimum(f,1),0,255).astype(np.uint8)
    if kabut:
        w=((o[...,3]>=4)&(o[...,3]<235)&(h[...,1]<16)&(h[...,2]>205)).astype(np.uint8);n,l,st,_=cv2.connectedComponentsWithStats(w,connectivity=8)
        for x,y,xm in kabut:
            c=l[y-4:y+5,x-4:x+5];u=np.unique(c[c>0]);
            for i in u:
                q=cv2.dilate((l==i).astype(np.uint8),K)>0;b=q&((o[...,3]<200)|(h[...,2]>215)&(h[...,1]<18));o[...,3][b]=0;r=(cv2.dilate(b.astype(np.uint8),np.ones((5,5),np.uint8))>0)&~b;c3=o[...,:3].astype(int);r&=(c3.min(2)>88)&(c3.max(2)-c3.min(2)<60)&~((h[...,0]>=4)&(h[...,0]<=30)&(h[...,1]>24));r[:,:xm]=0;o[...,3][r]=0
        o[...,:3][o[...,3]==0]=0
    return o
def garap(nama,src=None):
    a=np.array(Image.open((src or D)+'spr/'+nama+'.webp').convert('RGBA'));C,lb=cal(a);c2,l2=cand(a);o=a.copy()
    for mode,big,sm in F[nama]:
        s=np.zeros(lb.shape,bool)
        for j in big:s|=lb==C[j][0]
        for j in sm:s|=l2==c2[j][0]
        o=hapus(o,s,mode)
    o=bintik(buang(o,lv=2,rF=2))
    if nama in PJ:o=pejal(o,PJ[nama])
    return a,o
def atas(a,bg):
    b=Image.new('RGBA',(a.shape[1],a.shape[0]),bg+(255,));b.alpha_composite(Image.fromarray(a));return b.convert('RGB')
if __name__=='__main__':
    import sys;z=1.5;L=[]
    for n in sys.argv[2:]:
        a,o=garap(n,'/home/claude/bak173/');i=atas(o,(70,40,110));L.append(i.resize((round(i.width*z),round(i.height*z)),Image.LANCZOS))
    S=Image.new('RGB',(max(i.width for i in L),sum(i.height+6 for i in L)));y=0
    for i in L:S.paste(i,(0,y));y+=i.height+6
    S.save(sys.argv[1]);print(S.size)
