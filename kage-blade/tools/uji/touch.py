from glib import *
g=G(save=FULL,touch=True);cd=g.cx.new_cdp_session(g.pg);ok=0;bad=0
def T(kind,pts):cd.send('Input.dispatchTouchEvent',{'type':kind,'touchPoints':[{'x':x,'y':y,'id':i} for i,x,y in pts]})
def C(n,c,extra=''):
    global ok,bad
    if c:ok+=1
    else:bad+=1
    print(('ok ' if c else '!! ')+n,extra if not c else '',flush=True)
g.js('()=>{__start(0,false)}');g.pg.wait_for_function('!__ev("WARM.on")',timeout=40000);g.pg.wait_for_timeout(600)
S=lambda:g.js('()=>({on:__ev("JOY.on"),kx:__ev("JOY.kx"),x:__pl().x,vx:__pl().vx,st:__pl().state,hold:__IN.hold,ax:__ev("axis()"),n:Object.keys(__ev("touch")).length,mode:__G.mode,dn:__ev("BTN.filter(b=>b.down).map(b=>b.id).join()")})')
a=S();T('touchStart',[(1,200,400)]);T('touchMove',[(1,255,400)]);g.pg.wait_for_timeout(500);b=S();C('joystick jalan ke kanan',b['on'] and b['x']>a['x']+30,str((a,b)))
T('touchStart',[(1,255,400),(2,858,456)]);g.pg.wait_for_timeout(60);c=S();C('serang sambil jalan',c['dn']=='atk' and c['on'],str(c))
T('touchEnd',[(2,858,456)]);g.pg.wait_for_timeout(80);c=S();C('lepas serang, joystick tetap',c['on'] and c['dn']=='' and not c['hold'],str(c))
T('touchStart',[(1,255,400),(3,120,430)]);T('touchMove',[(1,255,400),(3,185,430)]);g.pg.wait_for_timeout(60);T('touchEnd',[(1,255,400)]);g.pg.wait_for_timeout(300);c=S();C('jari kiri kedua mengambil alih, jari pertama lepas tidak menghentikan',c['on'] and c['ax']>.3,str(c))
T('touchEnd',[]);g.pg.wait_for_timeout(200);c=S();C('semua jari lepas: berhenti',not c['on'] and c['n']==0 and c['ax']==0,str(c))
for nm,x,y in [('s1',800,340),('dash',766,364),('s4',838,262),('ult',905,268),('s2',870,326),('s3',926,346),('jump',742,486),('atk',830,440)]:
    T('touchStart',[(5,x,y)]);g.pg.wait_for_timeout(25);c=S();C('tombol terdekat '+nm,c['dn']==nm,str(c['dn']));T('touchEnd',[]);g.pg.wait_for_timeout(60)
T('touchStart',[(7,200,400)]);T('touchMove',[(7,255,400)]);g.pg.wait_for_timeout(50);T('touchCancel',[]);g.pg.wait_for_timeout(80);c=S();C('sentuhan dibatalkan sistem: tidak nyangkut',not c['on'] and c['n']==0,str(c))
T('touchStart',[(8,200,400)]);T('touchMove',[(8,255,400)]);g.js('()=>dispatchEvent(new Event("blur"))');g.pg.wait_for_timeout(50);c=S();C('pindah aplikasi: input bersih',not c['on'],str(c));T('touchEnd',[])
T('touchStart',[(9,918,34)]);g.pg.wait_for_timeout(60);T('touchEnd',[]);c=S();C('tombol jeda',c['mode']=='pause',str(c));g.js("()=>document.querySelector('#pause.on button').click()");g.pg.wait_for_timeout(200);c=S();C('lanjut main',c['mode']=='play',str(c))
# putar layar di tengah pertarungan
for w,h in [(540,960),(800,360),(360,800),(1200,540),(960,540)]:
    g.pg.set_viewport_size({'width':w,'height':h});g.pg.wait_for_timeout(450);c=g.js('()=>{const q=document.getElementById("cv"),r=document.getElementById("wrap").getBoundingClientRect();return[q.width,q.height,Math.round(r.width),Math.round(r.height),__G.mode]}');C(f'putar {w}x{h}',c[4]=='play' and c[0]>c[1] and (max(c[2],c[3])<=max(w,h)+2),str(c))
print('LULUS',ok,'GAGAL',bad,g.E[:4]);g.end()
