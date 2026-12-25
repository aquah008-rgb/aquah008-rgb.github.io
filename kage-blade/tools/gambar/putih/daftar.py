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
def garap(nama,src=None):
    a=np.array(Image.open((src or D)+'spr/'+nama+'.webp').convert('RGBA'));C,lb=cal(a);c2,l2=cand(a);o=a.copy()
    for mode,big,sm in F[nama]:
        s=np.zeros(lb.shape,bool)
        for j in big:s|=lb==C[j][0]
        for j in sm:s|=l2==c2[j][0]
        o=hapus(o,s,mode)
    return a,bintik(buang(o))
def atas(a,bg):
    b=Image.new('RGBA',(a.shape[1],a.shape[0]),bg+(255,));b.alpha_composite(Image.fromarray(a));return b.convert('RGB')
if __name__=='__main__':
    import sys;z=1.5;L=[]
    for n in sys.argv[2:]:
        a,o=garap(n,'/home/claude/bak173/');i=atas(o,(70,40,110));L.append(i.resize((round(i.width*z),round(i.height*z)),Image.LANCZOS))
    S=Image.new('RGB',(max(i.width for i in L),sum(i.height+6 for i in L)));y=0
    for i in L:S.paste(i,(0,y));y+=i.height+6
    S.save(sys.argv[1]);print(S.size)
