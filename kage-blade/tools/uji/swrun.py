from swtest import *
P='/tmp/swt/prof';shutil.rmtree(P,ignore_errors=True)
print('A. profil baru, langsung versi baru');CUR['d']='/tmp/swt/new';c=ctx(P+'a');shutil.rmtree(P+'a',ignore_errors=True)
c.close();c=ctx(P+'a');visit(c,30);rep('kunjungan 1');visit(c,22);rep('kunjungan 2')
visit(c,5);rep('kunjungan 3');c.set_offline(True);sv_off=1
visit(c,3,play=4);rep('luring');c.set_offline(False);c.close()
print('B. dari v1.65');shutil.rmtree(P+'b',ignore_errors=True);CUR['d']='/tmp/swt/old';c=ctx(P+'b');visit(c,25);rep('v1.65 kunjungan 1')
CUR['d']='/tmp/swt/new';visit(c,28);rep('naik ke v1.66');visit(c,5);rep('v1.66 kunjungan 2')
print('C. simulasi v1.67, satu gambar berubah')
shutil.rmtree('/tmp/swt/nxt',ignore_errors=True);shutil.copytree('/tmp/swt/new','/tmp/swt/nxt')
h=open('/tmp/swt/nxt/index.html',encoding='utf8').read();h=h.replace('v1.66 ·','v1.67 ·').replace("'assets/spr/kit_'+k+'.webp?v=131'","'assets/spr/kit_'+k+'.webp?v=167'");open('/tmp/swt/nxt/index.html','w',encoding='utf8').write(h)
b=open('/tmp/swt/nxt/assets/spr/kit_run.webp','rb').read();open('/tmp/swt/nxt/assets/spr/kit_run.webp','wb').write(open('/tmp/swt/nxt/assets/spr/kit_orb.webp','rb').read())
os.system('python3 /tmp/swt/nxt/tools/mksw.py 1.67')
CUR['d']='/tmp/swt/nxt';visit(c,28);rep('naik ke v1.67');visit(c,6);rep('v1.67 kunjungan 2');c.close();pw.stop()
