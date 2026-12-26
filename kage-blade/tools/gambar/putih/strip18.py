# strip1.py skin : bangun strip baru, simpan /tmp/n_<skin>.png + meta /tmp/m_<skin>.json, serta mask per pose
import sys,json,time;sys.path.insert(0,'/home/claude/putih')
import susun3,kupas,pickle
import numpy as np
from PIL import Image
from susun3 import *
n=sys.argv[1];t=time.time();s=Lembar(n);M,isi=pisah(s);pickle.dump((M,isi,s.body,s.glow,s.Z),open(f'/tmp/pisah_{n}.pkl','wb'));print(n,'sambung',getattr(s,'sambung',[]),'serpih>150',[q for q in s.serpih if q[0]>150][:12]);m=src(n+'_f');T=[]
for i in range(7):
    lain=np.any([M[j] for j in range(7) if j!=i],0);P=susun(s,i,M[i],isi[i],lain);T.append(tulis(P,PAS[n][i],m[i][1]+2*PAD,m[i][2]+2*PAD,dx=PAD,dy=PAD))
for i,o in enumerate(T): # apakah ada yang terpotong tepi ubin
    a=o[...,3]>30;print('  pose',i,'tepi',int(a[0].sum()+a[-1].sum()+a[:,0].sum()+a[:,-1].sum()),end='')
print()
S=[];F=[];x=0
for i,o in enumerate(T):
    q=list(m[i]);y_,x_=np.where(o[...,3]>10);x0,x1,y0,y1=x_.min()-1,x_.max()+2,y_.min()-1,y_.max()+1;y1=max(y1,PAD+q[2]);y0=min(y0,PAD) if y0>PAD-9 else y0;c=o[max(y0,0):y1,max(x0,0):x1];x0,y0=max(x0,0),max(y0,0);dl,dt=PAD-x0,PAD-y0;f=[int(x),int(x1-x0),int(y1-y0)]+[round(float(v+(dl if k%2==0 else dt)),1) for k,v in enumerate(q[3:])];S.append(c);F.append(f);x+=int(c.shape[1])+2
H=max(c.shape[0] for c in S);A=np.zeros((H,x-2,4),np.uint8)
for c,f in zip(S,F):A[:c.shape[0],f[0]:f[0]+f[1]]=c
Image.fromarray(A).save(f'/tmp/n_{n}.png');json.dump(F,open(f'/tmp/m_{n}.json','w'));print(n,A.shape,'lama',[int(q[1]) for q in m],'baru',[f[1] for f in F],round(time.time()-t,1),'dtk')
