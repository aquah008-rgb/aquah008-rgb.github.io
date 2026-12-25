import sys,time
from glib import *
kb=int(sys.argv[1]) if len(sys.argv)>1 else 60
g=G(w=800,h=360,dpr=2,save={'gift0':1,'gift1':1,'own':{'ren':1,'aria':1},'stars':[3]*20,'seen':{str(i):1 for i in range(50)}},wait=False)
cd=g.cx.new_cdp_session(g.pg);cd.send('Network.enable');cd.send('Network.emulateNetworkConditions',{'offline':False,'latency':150,'downloadThroughput':kb*1024,'uploadThroughput':kb*1024,'connectionType':'cellular3g'})
t=time.time();g.pg.goto(g.pg.url.split('?')[0]+'?x=1',wait_until='commit');g.pg.wait_for_selector('#menu.on',timeout=120000);print('menu tampil',round(time.time()-t,1));g.pg.wait_for_timeout(500);g.pg.screenshot(path='/tmp/s0.png')
g.pg.wait_for_function('window.__SPR&&window.__SPR()',timeout=120000);print('ninja siap',round(time.time()-t,1));g.pg.wait_for_timeout(600);g.pg.screenshot(path='/tmp/s1.png')
g.js("__duel(1,'mukuro',true)");t=time.time();g.pg.wait_for_timeout(2600);g.pg.screenshot(path='/tmp/s2.png');g.pg.wait_for_function('!__ev("WARM.on")',timeout=60000);print('duel mulai setelah',round(time.time()-t,1));g.pg.wait_for_timeout(1500);g.pg.screenshot(path='/tmp/s3.png')
print(g.E[:5],g.js('__errs.slice(0,4)'));g.end()
from PIL import Image
im=Image.new('RGB',(1600,720))
for i in range(4):im.paste(Image.open(f'/tmp/s{i}.png').convert('RGB').resize((800,360)),((i%2)*800,(i//2)*360))
im.save('/tmp/slow.jpg',quality=85)
