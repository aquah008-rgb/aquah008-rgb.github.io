# warna ulang rambut skin: poligon rambut per pose + penyaring warna
import numpy as np,cv2
from PIL import Image
from kotak import petak
from lembar import src
from daftar import atas
from petir import pol
B='/home/claude/bak174/'
def hsvf(a):return cv2.cvtColor(a[...,:3],cv2.COLOR_RGB2HSV_FULL).astype(np.float32)
def ramp(L,T):
    x=[t[0] for t in T];return np.stack([np.interp(L,x,[t[1][k] for t in T]) for k in range(3)],-1)
def warnai(c,W,T,g=1.):
    L=(c[...,:3].astype(np.float32)*[.299,.587,.114]).sum(-1);N=ramp(L,T);W=W[...,None];o=c.copy();o[...,:3]=np.clip(c[...,:3]*(1-W)+N*W,0,255).round().astype(np.uint8);return o
def lembut(m):return cv2.GaussianBlur(m.astype(np.float32),(3,3),.6)
