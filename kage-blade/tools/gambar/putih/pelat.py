# Taro (Kongo Golem): lambang di pelat dahi dihapus dari lembar mentah (pelat polos), tidak boleh muncul di mana pun
import cv2,numpy as np
def _pol(sh,P):m=np.zeros(sh,np.uint8);cv2.fillPoly(m,[np.int32(np.round(np.array(P)*8))],1,shift=3);return m>0
# (pusat lambang x,y, jari-jari a,b, arah pelat, tepi dalam pelat)
E=[((256.5,576.8,9.6,8),(1,.05),[(240,567.8),(267,569.8),(269,582),(262,584.6),(250,584.4),(237,579.3)]),
((610,565.3,10,8),(1,.05),[(593,556.8),(620,558.4),(622,569.6),(612,572.4),(600,570.8),(591.5,567.2)]),
((1034.5,618.8,9,9),(1,.13),[(1019,610),(1044,614),(1043.6,625.4),(1034,626.4),(1024,624.4),(1016.5,620)]),
((1448.5,725.6,9.6,8.6),(1,.04),[(1434,719),(1458.4,720),(1459.6,730.6),(1452,733),(1442,733),(1432,729)]),
((1770.5,534,9.2,8.8),(1,.2),[(1758,524.6),(1782,530),(1782.6,540.6),(1774,542),(1763,539.4),(1754,535)]),
((1986.5,550.5,9.8,7.4),(1,-.26),[(1971,551.4),(1980,547),(1990,544.8),(1997,545),(2002.4,552),(1993,553.4),(1983,557.4),(1976,560.4),(1969,556)]),
((2413.5,539.6,9.4,8.6),(1,.09),[(2398,530),(2426,533),(2427.6,544.6),(2418,547.4),(2406,545.4),(2396.6,540)])]
R=[((579.3,452.8,11,11.6),(1,.13),[(557.5,439.6),(590.6,444),(588.8,465),(557,459.6)]),((559.6,457.6,4.4,4.2),(1,.13),[(555.5,441),(590.6,444),(588.8,465),(555.5,460.5)])]
def polos(im,run=False):
    import tambal
    o=im.copy();sh=im.shape[:2];yy,xx=np.mgrid[0:sh[0],0:sh[1]].astype(np.float32);rs=np.random.RandomState(3)
    for (x,y,a,b),d,P in(R if run else E):
        p=_pol(sh,P);h=(((xx-x)/a)**2+((yy-y)/b)**2<1)&p;y0,y1,x0,x1=int(y-24),int(y+24),int(x-40),int(x+40);s=np.s_[y0:y1,x0:x1];q=p[s];t,_=tambal.searah(cv2.GaussianBlur(o[s],(0,0),.7),q|~q,h[s],d);t=t.astype(np.float32);n=h[s].astype(np.float32);k=lambda v:cv2.GaussianBlur(v,(0,0),1.5)
        z=k(np.where(q[...,None],t,0))/np.maximum(k(q.astype(np.float32)),.05)[...,None];g=cv2.GaussianBlur(rs.normal(0,5,q.shape).astype(np.float32),(0,0),.7)[...,None];w=np.clip(cv2.GaussianBlur(n,(0,0),.9),0,1)[...,None]*q[...,None];o[s]=np.clip(o[s]*(1-w)+(z+g)*w,0,255).astype(np.uint8)
    return o
