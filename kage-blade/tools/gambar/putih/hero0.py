# gambar berdiri bersih (pose 0) untuk semua ninja lama
from daftar import *
from lembar import src
import petir
def berdiri(h):
    if h=='hayate':
        _,o=garap('hayate_f','/home/claude/bak173/');o=petir.terap('hayate_f',o)
    else:_,o=garap(h+'_f','/home/claude/bak173/')
    q=src(h+'_f')[0];return o[:int(round(q[2])),int(round(q[0])):int(round(q[0]))+int(round(q[1]))].copy()
H11=['ren','aria','hana','taro','yuki','daiki','kasumi','rai','kohaku','kage','hayate']
