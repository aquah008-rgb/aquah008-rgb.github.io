# naik dari versi di GitHub ke versi baru di folder kerja
from swtest import *
P='/tmp/swt/prof';shutil.rmtree(P+'n',ignore_errors=True);CUR['d']='/tmp/swt/old';c=ctx(P+'n');visit(c,25);rep('versi lama')
CUR['d']='/tmp/swt/new';visit(c,26);rep('naik');visit(c,6);rep('kunjungan 2');c.set_offline(True);visit(c,3,play=4);rep('luring');c.close()
