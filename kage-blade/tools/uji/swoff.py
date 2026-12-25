from swtest import *
P='/tmp/swt/profz';shutil.rmtree(P,ignore_errors=True);CUR['d']='/tmp/swt/new';c=ctx(P);visit(c,30);rep('kunjungan 1');visit(c,16);rep('kunjungan 2')
sv.shutdown();sv.server_close();print('server dimatikan');p=c.new_page();E=[];p.on('pageerror',lambda e:E.append(str(e)[:200]));t=time.time();p.goto(U,wait_until='domcontentloaded');p.wait_for_function('window.__SPR&&window.__SPR()',timeout=60000);print('siap luring',round(time.time()-t,1),'s')
p.evaluate('window.__start(2,false)');t=time.time();p.wait_for_function('__G.time>1',timeout=60000);print('main luring mulai',round(time.time()-t,1),'s',p.evaluate('()=>[__G.mode,__EN.length,document.querySelector("#boot")?"boot masih ada":"boot hilang"]'),E[:3]);p.screenshot(path='/tmp/luring.png');c.close();pw.stop()
