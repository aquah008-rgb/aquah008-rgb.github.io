import threading,http.server,functools,json,sys,os
GW,GH=int(os.environ.get('GW',960)),int(os.environ.get('GH',540))
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
def serve(d='/tmp/ag'):
    s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=d));threading.Thread(target=s.serve_forever,daemon=True).start();return s.server_port
class G:
    def __init__(s,w=GW,h=GH,dpr=1,save=None,init=None,wait=True,gl=True,touch=False,path='/index.html'):
        s.p=sync_playwright().start();s.b=s.p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader','--js-flags=--expose-gc'] if gl else ['--disable-webgl','--disable-gpu','--js-flags=--expose-gc'])
        s.cx=s.b.new_context(viewport={'width':w,'height':h},device_scale_factor=dpr,has_touch=touch,is_mobile=touch);s.pg=s.cx.new_page();s.E=[]
        s.pg.on('pageerror',lambda e:s.E.append('PE '+str(e)[:400]));s.pg.on('console',lambda m:s.E.append('CE '+m.text[:400]) if m.type=='error' and 'ERR_' not in m.text and '403' not in m.text and '404' not in m.text else None)
        s.pg.on('response',lambda r:s.E.append('404 '+r.url) if r.status==404 else None)
        if save is not None:s.pg.add_init_script('try{if(!sessionStorage.getItem("__s")){sessionStorage.setItem("__s","1");localStorage.setItem("kageblade_v1",%s)}}catch(e){}'%json.dumps(save if isinstance(save,str) else json.dumps(save)))
        if init:s.pg.add_init_script(init)
        s.pg.goto(f'http://127.0.0.1:{serve()}{path}')
        if wait:s.pg.wait_for_function('window.__SPR&&window.__SPR()',timeout=60000);s.pg.wait_for_timeout(1200)
    def js(s,c,*a):return s.pg.evaluate(c,*a)
    def end(s):s.b.close();s.p.stop()
FULL={'ryo':99999,'own':{},'lvl':{},'stars':[3]*50,'sel':'ren','mute':1,'gore':1,'kris':900,'skins':{},'skin':{},'seen':{},'gift0':1,'gift1':1,'ab':{'m':'2026-12','c':28,'d':'x'}}
HER=['ren','aria','hana','taro','yuki','daiki','kasumi','rai','kohaku','kage','hayate','gin','kagami']
SK={'ren':['','lavaobsidian','barongsai'],'aria':['','anginperak','lebaran'],'hana':['','sakuramandala','kembangapi'],'taro':['','kongogolem'],'yuki':['','arcticpolaris','saljunatal'],'daiki':['','gunungsuci','merahputih'],'kasumi':['','klonbayangan','hatisakura'],'rai':['','tempaguntur'],'kohaku':['','amaterasu','musimsemi'],'kage':['','mahkotagerhana','tanabata'],'hayate':['','prismaperak','seribubulan'],'gin':['','rajaiblis','labu'],'kagami':['']}
