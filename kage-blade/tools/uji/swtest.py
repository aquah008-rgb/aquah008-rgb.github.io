import sys,os,threading,http.server,hashlib,shutil,json,time,collections
from urllib.parse import urlsplit,unquote
from playwright.sync_api import sync_playwright
CUR={'d':'/tmp/swt/old'};LOG=[]
class H(http.server.BaseHTTPRequestHandler):
    protocol_version='HTTP/1.1'
    def log_message(s,*a):pass
    def do_GET(s):
        p=unquote(urlsplit(s.path).path)
        if not p.startswith('/kage-blade/'):s.send_response(404);s.send_header('Content-Length','0');s.end_headers();return
        r=p[len('/kage-blade/'):] or 'index.html';f=os.path.join(CUR['d'],r)
        if not os.path.isfile(f):LOG.append((r,404,0));s.send_response(404);s.send_header('Content-Length','0');s.end_headers();return
        b=open(f,'rb').read();t='"'+hashlib.md5(b).hexdigest()+'"'
        if s.headers.get('If-None-Match')==t:LOG.append((r,304,0));s.send_response(304);s.send_header('ETag',t);s.send_header('Cache-Control','max-age=600');s.end_headers();return
        LOG.append((r,200,len(b)));s.send_response(200);s.send_header('ETag',t);s.send_header('Cache-Control','max-age=600');s.send_header('Content-Type',{'html':'text/html; charset=utf-8','js':'text/javascript','json':'application/json','webp':'image/webp','png':'image/png'}.get(f.rsplit('.',1)[-1],'application/octet-stream'));s.send_header('Content-Length',str(len(b)));s.end_headers()
        try:s.wfile.write(b)
        except Exception:pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H);sv.daemon_threads=True;threading.Thread(target=sv.serve_forever,daemon=True).start();U=f'http://localhost:{sv.server_port}/kage-blade/'
SV={'ryo':99999,'own':{'aria':1,'taro':1},'lvl':{},'stars':[3]*20,'sel':'ren','mute':1,'gore':1,'kris':900,'skins':{},'skin':{},'seen':{},'gift0':1,'gift1':1}
pw=sync_playwright().start()
def ctx(prof):
    c=pw.chromium.launch_persistent_context(prof,headless=True,viewport={'width':800,'height':360},args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader']);c.add_init_script('try{if(!localStorage.getItem("kageblade_v1"))localStorage.setItem("kageblade_v1",%s)}catch(e){}'%json.dumps(json.dumps(SV)));return c
def rep(t):
    n=collections.Counter(r for r,s,_ in LOG if s==200);dup={k:v for k,v in n.items() if v>1};print(f"[{t}] unduhan {sum(b for *_,b in LOG)/1e6:.1f} MB, {len(n)} berkas, ganda {len(dup)} {list(dup.items())[:5]}, 304: {sum(1 for _,s,_ in LOG if s==304)}, 404: {[r for r,s,_ in LOG if s==404][:3]}",flush=True);LOG.clear()
ST='''async()=>{const r=await navigator.serviceWorker.getRegistration();const ks=await caches.keys(),o={};for(const k of ks)o[k]=(await (await caches.open(k)).keys()).length;const ver=document.body.innerHTML.match(/v1\\.\\d\\d/);return{ctl:!!navigator.serviceWorker.controller,act:r&&r.active&&r.active.state,wait:!!(r&&r.waiting),caches:o,ver:ver&&ver[0]}}'''
def visit(c,sec,play=None,off=False):
    p=c.new_page();E=[];p.on('pageerror',lambda e:E.append(str(e)[:200]))
    p.goto(U,wait_until='domcontentloaded');p.wait_for_function('window.__SPR&&window.__SPR()',timeout=60000);p.wait_for_timeout(int(sec*1000))
    if play is not None:
        p.evaluate('s=>window.__start(s,false)',play);p.wait_for_timeout(5000);E.append(p.evaluate('()=>__G.mode+" hidup="+__EN.length+" t="+__G.t.toFixed(1)'))
    s=p.evaluate(ST);print('   ',s,'galat',E[:4],flush=True);p.close();return s
