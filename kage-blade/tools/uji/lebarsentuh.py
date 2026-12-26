# sentuhan di berbagai layar: tiap tombol tepat di tempat gambarnya, tidak keluar layar, joystick kiri, jeda, putar layar saat bermain
from glib import *
ok=bad=0
def C(n,c,x=''):
    global ok,bad
    if c:ok+=1
    else:bad+=1;print('!! '+n,x,flush=True)
for w,h,ins in [(960,540,''),(640,360,''),(740,340,''),(800,360,''),(915,412,''),(800,360,'0 0 0 34px'),(800,360,'0 34px 0 0'),(960,412,''),(932,360,''),(1100,360,''),(360,800,''),(412,915,'30px 0 0 0'),(1024,768,''),(700,412,'')]:
    g=G(w=w,h=h,dpr=2,save=FULL,touch=True);cd=g.cx.new_cdp_session(g.pg);N=f'{w}x{h} {ins} '
    if ins:g.js('p=>__ev("SAF.style.padding=\'"+p+"\';fit();0")',ins)
    def T(kind,pts):cd.send('Input.dispatchTouchEvent',{'type':kind,'touchPoints':[{'x':x,'y':y,'id':i} for i,x,y in pts]})
    g.js('()=>{__start(0,false)}');g.pg.wait_for_function('!__ev("WARM.on")',timeout=60000);g.pg.wait_for_timeout(300)
    # titik permainan -> titik layar, dihitung dari kotak #wrap yang benar-benar tampil
    M=g.js('()=>({W:__ev("W"),SL:__ev("SL"),SR:__ev("SR"),S:__ev("S"),rot:__ev("ROT"),r:(b=>[b.left,b.top,b.right,b.bottom])(document.getElementById("wrap").getBoundingClientRect()),btn:__ev("BTN.map(b=>[b.id,b.x,b.y,b.r])"),joy:__ev("[JOY.bx,JOY.by]"),cv:(b=>[b.width,b.height])(document.getElementById("cv"))})')
    P=(lambda x,y:(M['r'][2]-y*M['S'],M['r'][1]+x*M['S'])) if M['rot'] else (lambda x,y:(M['r'][0]+x*M['S'],M['r'][1]+y*M['S']))
    vw,vh=max(w,h) if M['rot'] else w,min(w,h) if M['rot'] else h
    full=abs(M['W']*M['S']-vw)<=1.5 or M['W'] in(960,1400);C(N+'lebar penuh',full,str((M['W'],M['S'],vw)))
    for i,x,y,r in M['btn']:
        C(N+'tombol di dalam layar '+i,x+r<=M['W']-M['SR']+1 and x-r>0 and y+r<=540,str((i,x,M['W'])))
        if i=='pause':continue
        a,b=P(x,y);T('touchStart',[(5,a,b)]);g.pg.wait_for_timeout(35);dn=g.js('()=>__ev("BTN.filter(b=>b.down).map(b=>b.id).join()")');C(N+'tekan '+i,dn==i,dn);T('touchEnd',[]);g.pg.wait_for_timeout(50)
    for i,(x,y) in enumerate([(M['SL']+90,430),(M['W']*.3,300),(M['W']*.46,440)]):
        a,b=P(x,y);a2,b2=P(x+50,y);x0=g.js('__pl().x');T('touchStart',[(1,a,b)]);T('touchMove',[(1,a2,b2)]);g.pg.wait_for_timeout(420);s=g.js('()=>({on:__ev("JOY.on"),ax:__ev("axis()"),x:__pl().x,bx:__ev("JOY.bx")})');C(N+f'joystick {i}',s['on'] and s['ax']>.3 and s['x']>x0+10 and s['bx']-66>=M['SL']-1,str((x0,s)));T('touchEnd',[]);g.pg.wait_for_timeout(60)
    x,y=[(b[1],b[2]) for b in M['btn'] if b[0]=='pause'][0];a,b=P(x,y);T('touchStart',[(9,a,b)]);g.pg.wait_for_timeout(60);T('touchEnd',[]);C(N+'jeda',g.js('__G.mode')=='pause')
    C(N+'tanpa galat',not g.E and not g.js('__errs.length'),str(g.E[:3]));print(N,'W',M['W'],'S',round(M['S'],3),'SL/SR',M['SL'],M['SR'],'kanvas',M['cv'],flush=True);g.end()
print('LULUS',ok,'GAGAL',bad)
