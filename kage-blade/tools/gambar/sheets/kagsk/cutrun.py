import sys;sys.path.insert(0,'/home/claude/sheets')
from kgcut import *
import pickle
U=load('run.png');F=fgmask(U,glow=[(268,385,392,452),(585,385,712,445),(890,385,1010,450),(1215,385,1340,450)]);sh=F.shape
P=lambda L,g=0:pm(L,sh,g)
# celah gelap kecil di balik tali pinggang
MX=cv2.GaussianBlur(U,(3,3),0).max(2)
for q in([(256.6,383),(259.4,384),(262,391),(264.6,398),(264.4,404),(259,403),(257.6,396)],[(260,381.6),(263.6,384),(265.4,388),(263.4,390.4),(260.6,387)],[(880.4,389),(882.6,393),(884.4,398),(885.6,405.6),(880,405)],[(881,383),(885,384.6),(887.4,389),(885.6,392),(882.6,389)]):F&=~(P(q,3)&(MX<52))
n,lab=cv2.connectedComponents(F.astype(np.uint8),connectivity=8);fr=[]
al=np.zeros(sh,np.uint8);C={}
for i,(x,y) in enumerate([(235,310),(540,310),(860,310),(1170,320)]):C[i]=lab==lab[y*K,x*K];al[C[i]]=i+1
print('terpisah',len({lab[y*K,x*K] for x,y in[(235,310),(540,310),(860,310),(1170,320)]}))
for i in C:
    q=crop(U,C[i]);fr.append(q);print(i,q[0].shape,q[1],q[2],q[1]+q[0].shape[1]/K,q[2]+q[0].shape[0]/K)
pickle.dump(fr,open('run4x.pkl','wb'));sheet(fr,'/tmp/kg_r.png',((60,80,120),(140,120,110)))
