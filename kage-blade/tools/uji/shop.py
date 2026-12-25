# toko, hadiah pemula, kartu bulanan, tiket event, skin, aksesori, rekor bertahan: lewat tombol asli
import json
from glib import *
ok=bad=0
def C(n,c,x=''):
    global ok,bad
    if c:ok+=1
    else:bad+=1
    print(('ok ' if c else '!! ')+n,'' if c else x,flush=True)
def click(g,s):
    r=g.js('s=>{const b=[...document.querySelectorAll(s)].find(b=>{const r=b.getBoundingClientRect();return r.width>0&&!b.disabled});if(!b)return 0;b.click();return 1}',s);g.pg.wait_for_timeout(120);return r
E=lambda g,c:g.js('c=>__ev(c)',c)
S=lambda g:g.js('()=>JSON.parse(JSON.stringify(__save()))')
print('1. pemain baru');g=G(w=800,h=360,touch=True);g.pg.wait_for_timeout(1500)
C('spanduk hadiah muncul sendiri',E(g,"$('gift')&&$('gift').classList.contains('on')"));click(g,'#gfX');C('tombol x menutup',not E(g,"$('gift').classList.contains('on')"))
E(g,"shopScr('ninja');0");E(g,"shopFoc.ninja='aria';shopScr('ninja');0");r=click(g,'#shop [data-gift]');C('hadiah bisa dibuka lagi dari Toko Ninja',r and E(g,"$('gift').classList.contains('on')"));click(g,'#gfOk');g.pg.wait_for_timeout(2300);s=S(g)
C('Ren, Aria, Taro + skin masuk',all(s['own'].get(k) for k in('ren','aria','taro')) and s['skins'].get('lavaobsidian') and s['skin'].get('ren')=='lavaobsidian',str(s['own'])+str(s['skins']));C('hadiah hilang sesudah diklaim',s.get('gift0')==1)
E(g,"dlg('gift',false);dlg('shop',false);menuScr();0");click(g,'#bPlay');C('pilih level',E(g,"G.mode")=='stages',E(g,"G.mode"));E(g,"stagePop(0);0");C('popup level 1',E(g,"$('spop').classList.contains('on')"))
click(g,'#spGo') or click(g,'#spop .in button.go, #spop button[id$=Go]');g.pg.wait_for_timeout(500);C('mulai level 1',E(g,"G.mode") in('story','play'),E(g,"G.mode"));C('level 2 terkunci',E(g,"save.stars.length")==0);print('   galat',g.E[:3]);g.end()
print('2. belanja');g=G(w=800,h=360,touch=True,save={**FULL,'ryo':30000,'kris':50,'own':{'ren':1,'aria':1,'taro':1},'stars':[3]*12})
def buy(tab,item,fk=None):
    if fk:E(g,f"shopFoc.{fk[0]}='{fk[1]}';0")
    E(g,f"shopScr('{tab}');0");return click(g,f'#shop [data-buy="{item}"]')
a=S(g);r=buy('ninja','h_yuki',('ninja','yuki'));b=S(g);C('beli Yuki 6.000 Ryo',r and b['own'].get('yuki') and a['ryo']-b['ryo']==6000,str((r,a['ryo'],b['ryo'])))
r=buy('skin','s_arcticpolaris',('skin','yuki'));c=S(g);C('beli skin Yuki 5.000 Ryo',r and c['skins'].get('arcticpolaris') and b['ryo']-c['ryo']==5000,str((r,b['ryo'],c['ryo'],c['skins'])))
r=buy('ninja','lim_kohaku',('ninja','kohaku'));C('limited Kohaku buka jendela bayar',r and E(g,"$('pay').classList.contains('on')"),str(r));click(g,'#payOk');c=S(g);C('Kohaku + skin langsung terbuka',c['own'].get('kohaku') and c['skins'].get('amaterasu') and c['skin'].get('kohaku')=='amaterasu')
r=buy('kris',E(g,"SHOP.kris[0].id"));click(g,'#payOk');d=S(g);C('1.000 Kristal',d['kris']-c['kris']==1000,str((c['kris'],d['kris'])))
r=buy('paket','mcard');click(g,'#payOk');e=S(g);C('Kartu Bulanan: 1.000 Ryo + 300 Kristal',e['ryo']-d['ryo']==1000 and e['kris']-d['kris']==300,str((d['ryo'],e['ryo'],d['kris'],e['kris'])))
r=click(g,'#shop [data-mclaim]');f=S(g);C('klaim harian 800 + 50',r and f['ryo']-e['ryo']==800 and f['kris']-e['kris']==50,str((r,e['ryo'],f['ryo'])));r=click(g,'#shop [data-mclaim]');C('klaim kedua di hari sama ditolak',S(g)['ryo']==f['ryo'])
ev=E(g,"(activeEvents()[0]||{}).id");print('   event aktif:',ev)
if ev:
    r=buy('event','pass_'+ev);click(g,'#payOk');C('tiket event terbuka',E(g,f"!!evProg(EVENTS.find(x=>x.id==='{ev}')).pass"));E(g,f"evProg(EVENTS.find(x=>x.id==='{ev}')).ep=520;persist();shopScr('event');0");h0=S(g);r=click(g,'#shop [data-pclaim]');h=S(g)
    C('10 hadiah tiket diambil',r and h['ryo']-h0['ryo']==6900 and h['aown'].get('halo') and h['aown'].get('sayap'),str((r,h['ryo']-h0['ryo'],h.get('aown'))));r=click(g,'#shop [data-pclaim]');C('tidak dobel',S(g)['ryo']==h['ryo'])
    E(g,f"(()=>{{const P=evProg(EVENTS.find(x=>x.id==='{ev}'));for(const t of EVT)P[t.k]=t.goal;persist();shopScr('event')}})();0");n=0
    for _ in range(3):n+=click(g,'#shop [data-claim]') or click(g,'#shop .evt:not(.pass) button.gold')
    i=S(g);C('3 tugas event diklaim',len(E(g,f"evProg(EVENTS.find(x=>x.id==='{ev}')).cl"))==3,str(n))
E(g,"dlg('shop',false);save.sel='ren';skinScr('acc');0");r=click(g,'#skins #skList button:not([disabled])');print('   aksesori:',r,E(g,"JSON.stringify(save.acc||{})"))
E(g,"dlg('skins',false);heroesScr();0");a=S(g);r=click(g,'#info button.gold, #info .gold');b=S(g);C('naikkan jurus/level pakai Ryo',r and b['ryo']<a['ryo'],str((r,a['ryo'],b['ryo'])))
E(g,"menuScr();eventScr();0");C('kalender event',E(g,"$('evList').children.length")>5);E(g,"dlg('event',false);0")
print('3. rekor Bertahan');g.js('window.__noloop=1');r=g.js('o=>__play(o)',{'s':0,'hero':'ren','lv':3,'maxT':400,'r':60,'surv':1,'giveUp':1});s=S(g);C('mati -> hasil, rekor tersimpan',r['mode']=='result' and s.get('best',0)>=1 and s['best']==r['wave']-1,str((r['mode'],r['wave'],s.get('best'),r['err'][:1])));C('layar hasil',E(g,"$('result').classList.contains('on')"));print('  ',E(g,"$('result').innerText.replace(/\\n+/g,' | ').slice(0,160)"))
b=g.js("()=>[...document.querySelectorAll('#result button')].filter(b=>b.offsetWidth).map(b=>b.textContent)");print('   tombol',b);g.js("()=>{const b=[...document.querySelectorAll('#result button')].find(b=>/lagi|Ulang/.test(b.textContent));b&&b.click()}");g.pg.wait_for_timeout(200);C('main lagi tetap mode Bertahan',E(g,"G.surv&&G.mode==='play'"),str(E(g,"[G.surv,G.mode]")))
print('LULUS',ok,'GAGAL',bad,g.E[:4],g.js('__errs.slice(0,3)'));g.end()
