# akun & progres cloud dengan server tiruan
import json
from glib import *
ok=bad=0
def C(n,c,x=''):
    global ok,bad
    if c:ok+=1
    else:bad+=1
    print(('ok ' if c else '!! ')+n,'' if c else x,flush=True)
g=G(w=800,h=360,save={**FULL,'ryo':500})
MOCK='''()=>{window.__cl={doc:null,sets:0,fail:0,slow:0};__ev(`FB={U:{},F:{doc:()=>1,getDoc:async()=>({exists:()=>!!__cl.doc,data:()=>__cl.doc}),setDoc:async(r,d)=>{if(__cl.slow)await new Promise(r=>setTimeout(r,__cl.slow));if(__cl.fail)throw{code:'unavailable'};__cl.doc=d;__cl.sets++}},auth:{},db:{}};FBP=Promise.resolve(FB);window.__rl=0;ACC.user={uid:'u1',displayName:'Uji',providerData:[{providerId:'google.com'}]};0`);__ev("cloudApply=(function(o){return function(cs,t){window.__ap=[cs.ryo,t]}})(cloudApply);0")}'''
J=lambda c:g.js('async c=>{const r=__ev(c);return r&&r.then?await r:r}',c)
g.js(MOCK)
C('SDK login tidak dimuat untuk pemain tanpa akun',J("[!!ACC.on,save._lu||null]")==[True,None])
J("cloudSync()");d=g.js('()=>__cl');C('akun baru: progres HP dikirim',d['sets']==1 and json.loads(d['doc']['data'])['ryo']==500 and '_dt' not in json.loads(d['doc']['data']),str(d))
J("(()=>{save.ryo=900;persist();return 1})()");C('perubahan ditandai',J("[save._dt,ACC.dirty]")==[1,1]);J("cloudPush()");C('sesudah terkirim tanda hilang',J("[save._dt||0,ACC.dirty]")==[0,0] and json.loads(g.js('()=>__cl.doc.data'))['ryo']==900)
# perubahan saat pengiriman berjalan
g.js('()=>{__cl.slow=300}');g.js("()=>{__ev('window.__pp=cloudPush();0')}");g.pg.wait_for_timeout(60);J("(()=>{save.ryo=950;persist();return 1})()");g.js('()=>__pp');C('perubahan di tengah pengiriman tetap ditandai',J("[save._dt,ACC.dirty]")==[1,1]);g.js('()=>{__cl.slow=0}');J("cloudPush()")
# HP lain lebih baru, HP ini tidak berubah
g.js('()=>{const s=JSON.parse(__cl.doc.data);s.ryo=5000;__cl.doc={data:JSON.stringify(s),t:Date.now()+9e5}}');J("cloudSync()");C('akun lebih baru: langsung dipakai',g.js('()=>window.__ap&&__ap[0]')==5000,str(g.js('()=>window.__ap')))
# HP ini berubah saat luring (belum login lagi)
g.js('()=>{window.__ap=null}');J("(()=>{const u=ACC.user;ACC.user=null;save.ryo=1234;persist();ACC.user=u;ACC.dirty=0;return 1})()");J("cloudSync()");C('ada progres luring: ditanya, tidak ditimpa',g.js('()=>window.__ap')is None and J("$('accPick').classList.contains('on')"),str(g.js('()=>window.__ap')))
print('  ',J("$('accCmp').innerText.replace(/\\n+/g,' | ')"));J("(()=>{$('accUseLocal').click();return 1})()");g.pg.wait_for_timeout(150);C('pilih progres HP ini: terkirim',json.loads(g.js('()=>__cl.doc.data'))['ryo']==1234)
g.js('()=>{__cl.fail=1}');J("(()=>{save.ryo=1300;persist();return cloudPush().catch(()=>0)})()");C('gagal kirim: tanda tetap ada',J("save._dt")==1);g.js('()=>{__cl.fail=0}')
J("(()=>{G.mode='play';window.__ap=null;return 1})()")
print('LULUS',ok,'GAGAL',bad,g.E[:3],g.js('__errs.slice(0,3)'));g.end()
