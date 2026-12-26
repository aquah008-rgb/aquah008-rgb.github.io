# pasang 18 skin hasil potong ulang ke folder game: strip, rig lari, kartu, gambar toko + meta176.json
import json,os,sys
import numpy as np
from PIL import Image
from semua import SK
D='/home/claude/kageblade/assets/';B='/home/claude/bak176/'
def sv(a,p,q):
    a=np.array(a).copy();a[...,:3][a[...,3]==0]=0;Image.fromarray(a).save(D+p,'WEBP',quality=q,method=6,alpha_quality=100);return os.path.getsize(B+p)//1024,os.path.getsize(D+p)//1024
if __name__=='__main__':
    import kaki18
    ns=sys.argv[1:] or list(SK);f='/home/claude/putih/meta176.json';M=json.load(open(f)) if os.path.exists(f) else {};T=[0,0]
    for n in ns:
        r=[sv(Image.open(f'/tmp/n_{n}.png').convert('RGBA'),f'spr/{n}_f.webp',90)];g,k=kaki18.rig(n);r.append(sv(k,f'rig/{n}_g.webp',90));r.append(sv(Image.open(f'/tmp/card18_{n}.png').convert('RGBA'),f'card/{n}.webp',92));r.append(sv(Image.open(f'/tmp/shop18_{n}.png').convert('RGBA'),f'shop/{n}.webp',90));M[n]=json.load(open(f'/tmp/m_{n}.json'));T=[T[0]+sum(q[0] for q in r),T[1]+sum(q[1] for q in r)];print(n,'KB lama->baru',r,flush=True)
    json.dump(M,open(f,'w'));print('jumlah KB',T)
