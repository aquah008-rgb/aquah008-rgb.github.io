# tulis semua gambar bersih ke kageblade/assets
import os,json
from daftar import *
from lembar import src
import petir,potong,rig,kartu
from hero0 import berdiri,H11
B='/home/claude/bak173/'
def sv(a,p,q=90):
    a=a.copy();a[...,:3][a[...,3]==0]=0;Image.fromarray(a).save(p,'WEBP',quality=q,method=6,alpha_quality=100)
tot=[0,0];META={}
def lap(p):
    n,o=os.path.getsize(D+p),os.path.getsize(B+p);tot[0]+=o;tot[1]+=n;print(f'{p:24s}{o//1024:5d} -> {n//1024:4d} KB')
for n in F:
    a,o=garap(n,B)
    if n in('hayate_f','hayate_u'):o=petir.terap(n,o)
    if n=='kohaku_f':(o,X),fr=potong.kohaku(o);META['kohaku']=[[X[i],fr[i].shape[1]] for i in range(7)]
    if n=='gen_f':(o,X),fr=potong.jenderal(o);META['gen']=[[X[i],fr[i].shape[1],fr[i].shape[0]] for i in range(7)]
    if n=='king_f':o=potong.raja(o)
    sv(o,D+'spr/'+n+'.webp');lap('spr/'+n+'.webp')
for h in rig.G:_,o=rig.garap_g(h);sv(o,D+f'rig/{h}_g.webp');lap(f'rig/{h}_g.webp')
for h in H11:
    c=berdiri(h);w,hh=Image.open(B+f'shop/{h}.webp').size;s=hh/c.shape[0];o=kartu.tajam(kartu.ubah(c,s,(w-c.shape[1]*s)/2,0,w,hh),.25);sv(o,D+f'shop/{h}.webp',92);lap(f'shop/{h}.webp')
    o,_=kartu.kartu(h);sv(o,D+f'card/{h}.webp',92);lap(f'card/{h}.webp')
json.dump(META,open('meta173b.json','w'));print(tot[0]//1024,'->',tot[1]//1024,'KB');print(META)
