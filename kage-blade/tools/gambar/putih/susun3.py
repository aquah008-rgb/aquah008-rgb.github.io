# strip baru tiga skin: potong ulang dari lembar mentah + warna rambut baru
import sys,json
from kupas import *
from rambut import warnai
import hana_r,aria_r,kohaku_r
MOD={'ariask':aria_r,'hanask':hana_r,'kohsk':kohaku_r};PAD=46;AK={'ariask':'aria','hanask':'hana','kohsk':'koh'}
def ubin(n,cache={}):
    """7 ubin RGBA berpad (warna asli) + meta lama"""
    if n not in cache:
        s=Lembar(n);M,isi=pisah(s);m=src(n+'_f');T=[]
        for i in range(7):
            lain=np.any([M[j] for j in range(7) if j!=i],0);P=susun(s,i,M[i],isi[i],lain);T.append(tulis(P,PAS[n][i],m[i][1]+2*PAD,m[i][2]+2*PAD,dx=PAD,dy=PAD))
        cache[n]=(T,m)
    return cache[n]
def rambut3(n,i,o,q):
    """warnai rambut pada ubin berpad"""
    md=MOD[n];p=PAD;w,h=q[1],q[2];c=o[p:p+h,p:p+w];W=np.zeros(o.shape[:2],np.float32);W[p:p+h,p:p+w]=md.masker(c,i);return warnai(o,W,getattr(md,'T_',md.T)),W
def strip(n,warna=True):
    T,m=ubin(n);S=[];F=[];x=0
    for i,o in enumerate(T):
        q=list(m[i]);o=o.copy()
        if warna and n in MOD:o,_=rambut3(n,i,o,q)
        y_,x_=np.where(o[...,3]>10);x0,x1,y0,y1=x_.min()-1,x_.max()+2,y_.min()-1,y_.max()+1
        y1=max(y1,PAD+q[2]);y0=min(y0,PAD) if y0>PAD-9 else y0
        c=o[y0:y1,x0:x1];dl,dt=PAD-x0,PAD-y0;f=[int(x),int(x1-x0),int(y1-y0)]+[round(float(v+(dl if k%2==0 else dt)),1) for k,v in enumerate(q[3:])];S.append(c);F.append(f);x+=int(c.shape[1])+2
    H=max(c.shape[0] for c in S);A=np.zeros((H,x-2,4),np.uint8)
    for c,f in zip(S,F):A[:c.shape[0],f[0]:f[0]+f[1]]=c
    return A,F
if __name__=='__main__':
    R={}
    for n in RAW:
        A,F=strip(n);Image.fromarray(A).save(f'/tmp/n_{n}.png');R[n]=F;print(n,A.shape);[print('  ',f) for f in F]
    json.dump(R,open('/home/claude/putih/meta174.json','w'))
