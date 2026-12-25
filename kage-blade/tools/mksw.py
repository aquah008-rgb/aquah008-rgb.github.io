"""Perbarui kage-blade/sw.js dan nomor versi di index.html.
Pakai: python3 kage-blade/tools/mksw.py 1.67   (dari mana saja; bekerja di folder kage-blade)
- menaikkan V dan VN di sw.js
- menyusun ulang daftar A (nama gambar -> 10 huruf pertama SHA-1 isinya)
- menyamakan VN di skrip pendaftaran service worker di index.html
- memperingatkan kalau ada gambar yang isinya berubah tetapi alamatnya di index.html belum memakai ?v= versi baru"""
import hashlib,json,os,re,sys
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));VS=sys.argv[1];a,b=VS.split('.');VN=int(a)*100+int(b)
S=open(D+'/sw.js',encoding='utf8').read();H=open(D+'/index.html',encoding='utf8').read()
old=json.loads(re.search(r'^const A=(\{.*\});$',S,re.M)[1]);A={}
for d,_,fs in sorted(os.walk(D+'/assets')):
    for f in sorted(fs):
        p=os.path.relpath(os.path.join(d,f),D).replace(os.sep,'/');A[p]=hashlib.sha1(open(os.path.join(d,f),'rb').read()).hexdigest()[:10]
S=re.sub(r"const VN=\d+,V='kage-blade-v[\d.]+'",f"const VN={VN},V='kage-blade-v{VS}'",S,count=1);S=re.sub(r'^const A=\{.*\};$',lambda m:'const A='+json.dumps(A,separators=(',',':'),sort_keys=True)+';',S,count=1,flags=re.M)
H2=re.sub(r'(S=navigator\.serviceWorker,VN=)\d+',lambda m:m[1]+str(VN),H,count=1)
open(D+'/sw.js','w',encoding='utf8').write(S)
if H2!=H:open(D+'/index.html','w',encoding='utf8').write(H2)
ch=[p for p in A if p in old and old[p]!=A[p]];new=[p for p in A if p not in old];print(f'sw.js v{VS}: {len(A)} gambar, berubah {len(ch)}, baru {len(new) if old else 0}')
for p in ch:
    n=os.path.basename(p)
    if f'{n}?v={VN}' not in H:print('PERIKSA: isi berubah, pastikan alamatnya memakai ?v=%d ->'%VN,p)
if 'v'+VS not in H:print('CATATAN: tulisan versi v'+VS+' belum ada di index.html')
