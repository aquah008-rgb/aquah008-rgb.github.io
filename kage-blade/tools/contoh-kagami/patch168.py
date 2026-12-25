# v1.68: Kagami (hero Musim 1). Dasar: index_v167.html
import json,subprocess,re
P='/home/claude/kageblade/index.html';D='/home/claude/p168/'
s=open('/home/claude/index_v167.html',encoding='utf8').read()
def R(a,b,n=1):
    global s;c=s.count(a);assert c==n,(c,a[:160]);s=s.replace(a,b)
def RF(items):
    """ganti seluruh fungsi {nama:kode} memakai posisi dari parser"""
    global s;open('/tmp/_fr.html','w',encoding='utf8').write(s);pos=json.loads(subprocess.run(['node',D+'fr.js','/tmp/_fr.html'],capture_output=True,text=True,check=True).stdout)
    b=s.encode('utf-16-le');L=[]
    for n,c in items.items():
        assert n in pos and len(pos[n])==1,(n,pos.get(n));L.append((pos[n][0][0],pos[n][0][1],c))
    for a,e,c in sorted(L,reverse=True):b=b[:a*2]+c.encode('utf-16-le')+b[e*2:]
    s=b.decode('utf-16-le')
import glob
for f in sorted(glob.glob(D+'e*.py')):exec(open(f,encoding='utf8').read())
open(P,'w',encoding='utf8').write(s);print('p168 ok',len(s.encode())//1024,'KB')
