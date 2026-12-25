# misi, hadiah, ganti minggu, simpanan rusak, tombol jeda, level terakhir
import json,sys
from glib import *
ok=0;bad=0
def T(n,c,x=''):
    global ok,bad
    if c:ok+=1
    else:bad+=1
    print(('  ok  ' if c else '  !!  ')+n,x if (x!='' and not c) or x=='' else x,flush=True)
MOCK="(()=>{const R=Date;let off=0;window.__day=d=>{off=d*864e5};class D extends R{constructor(...a){if(a.length)super(...a);else super(R.now()+off)}static now(){return R.now()+off}}window.Date=D})()"
g=G(save={'gift0':1,'gift1':1,'stars':[3]*50,'kris':50,'ryo':0,'lvl':{'ren':12},'mute':1},init=MOCK);J=g.js
J('window.__noloop=1')
print('1. duel mingguan')
FIN='''async(ti)=>{const e=__EN.find(x=>x.duel);for(let i=0;i<150;i++)__update(1/60);let n=0;while(__G.mode==='play'&&n<3000){const p=__pl();p.hp=p.maxhp;if(e&&!e.dead){e.D.inv=0;e.D.rev=1;e.hp=Math.min(e.hp,1);__hurt(e,1e7,0,0,{exe:1,force:1})}__update(1/60);n++}return[__G.mode,__G.won,document.getElementById('rP').innerText.slice(0,160),[...document.querySelectorAll('#rB button')].map(b=>b.textContent)]}'''
wk=J('__ev("DBOSSES.length")');T('ada 10 bos',wk==10)
for ti,rw in enumerate([800,1500,3000,5000]):
    r0=J('__save().ryo');J('ti=>__ev("startDuel("+ti+")")',ti);T(f'tingkat {ti} terbuka',J('!!__G.duel&&__G.duel.ti')==ti or J('__G.duel&&__G.duel.ti')==ti);r=J(FIN,ti);c=J('__G.coins');T(f'tingkat {ti} menang & hadiah {rw}',r[1] and J('__save().ryo')-r0-c==rw,(r,J('__save().ryo')-r0,c))
r0=J('__save().ryo');J('__ev("startDuel(0)")');r=J(FIN,0);T('hadiah tidak dobel di minggu sama',J('__save().ryo')-r0==J('__G.coins'),r)
b0=J('__ev("dBoss().id")');J('__day(7)');b1=J('__ev("dBoss().id")');T('minggu depan bos ganti',b0!=b1,(b0,b1));T('minggu depan tingkat Normal terkunci lagi',not J('__ev("duelOpen(1)")'))
r0=J('__save().ryo');J('__ev("startDuel(0)")');T('bos minggu depan yang muncul',J('__G.duel.bid')==b1);r=J(FIN,0);T('hadiah minggu baru',J('__save().ryo')-r0-J('__G.coins')==800,(J('__save().ryo')-r0,J('__G.coins')))
seq=[]
for w in range(12):J('d=>__day(d)',7*w);seq.append(J('__ev("dBoss().id")'))
T('urutan 10 bos berputar',len(set(seq[:10]))==10 and seq[10]==seq[0],seq);J('__day(0)')
r0=J('__save().ryo');J('__ev("startDuel(3,\'shogun\',true)")');r=J(FIN,3);T('latihan tanpa hadiah mingguan',J('__save().ryo')-r0==J('__G.coins') and 'latihan' in r[2],r)
print('2. jeda di duel');J('__ev("startDuel(1,\'tengu\',true)")')
for i in range(3):J('for(let i=0;i<60;i++)__update(1/60)')
J('__ev("togglePause()")');T('jeda tampil',J('document.getElementById("pause").classList.contains("on")'));J('document.getElementById("pRe").click()');T('Ulang = duel yang sama diulang',J('!!__G.duel&&__G.duel.bid==="tengu"&&__G.duel.ti===1&&__G.mode==="play"'),J('[__G.stage,!!__G.duel]'))
J('__ev("togglePause()")');J('document.getElementById("pOut").click()');T('Keluar = menu duel',J('__G.mode==="menu"&&document.getElementById("duel").classList.contains("on")&&!__G.duel'),J('__G.mode'));J('__ev("dlg(\'duel\',false)")')
print('3. jeda di story');J('__start(4,false)');J('for(let i=0;i<60;i++)__update(1/60)');J('__ev("togglePause()")');J('document.getElementById("pRe").click()');T('Ulang = level sama',J('__G.stage===4&&!__G.duel&&__G.mode==="play"'));J('__ev("togglePause()")');J('document.getElementById("pOut").click()');T('Keluar = pilih level',J('__G.mode')=='stages')
print('4. level terakhir & lanjut');J('__save().seen={}');J('__start(6,false)');J('__ev("winStage()")');J('for(let i=0;i<200;i++)__update(1/60)');T('hasil tampil',J('__G.mode')=='result');J('document.getElementById("rN").click()');T('Level berikutnya membuka cerita',J('__G.stage===7&&__G.mode==="story"'),J('[__G.stage,__G.mode]'));J('document.getElementById("stSkip").click()');T('cerita dilewati lalu main',J('__G.mode')=='play')
J('__start(49,false)');J('__ev("winStage()")');J('for(let i=0;i<200;i++)__update(1/60)');b=J('[...document.querySelectorAll("#rB button")].map(b=>b.textContent)');T('Lv 50 lanjut ke Bab 6',b[0]=='Level berikutnya',b);J('document.getElementById("rN").click()');T('Lv 51 terbuka',J('__G.stage')==50);J('document.getElementById("stSkip").click()');J('__G.chap=null;__sts()');T('Bab 6 tampil','Bab 6' in J('document.getElementById("sTitle").textContent'),J('document.getElementById("sTitle").textContent'))
print('5. misi harian/mingguan');J('__save().mis=undefined');J('__start(0,false)');J("for(let i=0;i<60;i++)__ev(\"evTask('kill')\")");J("__ev(\"evTask('stage');evTask('stage')\")");m=J('__save().mis');T('hitungan harian & mingguan',m['dp']['kill']==60 and m['dp']['stage']==2 and m['wp']['stage']==2,m);r0=J('__save().ryo');J("__ev(\"misClaim('d',0);misClaim('d',0);misClaim('d',1)\")");T('klaim sekali saja',J('__save().ryo')-r0==300,J('__save().ryo')-r0)
J('__day(1)');J("__ev('misP()')");T('harian kosong lagi besok',J('Object.keys(__save().mis.dp).length')==0);J('__day(8)');J("__ev('misP()')");T('mingguan kosong minggu depan',J('Object.keys(__save().mis.wp).length')==0);J('__day(0)')
print('6. hidup lagi');J('__save().kris=10');J('__start(3,false)');J('for(let i=0;i<40;i++)__update(1/60)');J('__ev("hurtPlayer(1e6,0,0)")');J('for(let i=0;i<400&&__G.mode==="play";i++)__update(1/60)');T('layar tumbang',J('__G.mode')=='revive');J('document.getElementById("rvGo").click()');T('hidup lagi 10 kristal',J('__G.mode==="play"&&__save().kris===0&&__pl().hp===__pl().maxhp'));J('__pl().inv=0;__ev("hurtPlayer(1e6,0,0)")');J('for(let i=0;i<400&&__G.mode==="play";i++)__update(1/60)');T('kristal habis: tombol mati',J('document.getElementById("rvGo").disabled'));J('document.getElementById("rvNo").click()');T('menyerah = kalah',J('__G.mode==="result"&&!__G.won'));
print('7. tombol kembali Android')
J('__ev("menuScr()")');J('__ev("shopScr(\'ninja\')")');T('toko ditutup',J('__ev("backKey()")')==1 and not J('document.getElementById("shop").classList.contains("on")'));J('__start(2,false)');J('for(let i=0;i<30;i++)__update(1/60)');J('__ev("backKey()")');T('saat main = jeda',J('__G.mode')=='pause');J('__ev("backKey()")');T('lanjut lagi',J('__G.mode')=='play');J('__ev("menuScr()")');T('menu utama = boleh keluar',J('__ev("backKey()")')==0)
print('E',g.E[:5],J('__errs.slice(0,5)'));g.end()
print('8. simpanan rusak')
for nm,sv in {'kosong':'{}','bukan json':'abc','null':'null','own null':'{"own":null,"lvl":null,"stars":null,"skins":7,"skin":[],"seen":0}','angka aneh':'{"ryo":"NaN","kris":-5,"stars":[3,null,9,"x"],"sel":"zzz","lvl":{"ren":"7","aria":999}}','misi rusak':'{"mis":{"d":"x"},"evp":{"a":5},"duel":3,"mcard":"q","sk":{"ren":5}}','bab 6':json.dumps({'stars':[1]*57,'gift0':1,'gift1':1}),'array':'[1,2]'}.items():
    g=G(save=sv);J=g.js;J('__ev("menuScr();shopScr(\'misi\');shopScr(\'ninja\');shopScr(\'skin\');shopScr(\'paket\');shopScr(\'event\');dlg(\'shop\',false);heroesScr();stagesScr();duelScr();skinScr()")')
    s=J('(()=>{const s=__save();return[s.sel,s.ryo,s.kris,s.stars.length,s.stars.slice(0,4),s.lvl]})()');J('window.__noloop=1;__start(0,false);for(let i=0;i<120;i++)__update(1/60);__X.render(.016)');T(nm,not g.E and not J('__errs').__len__() and J('__G.mode')=='play',(s,g.E[:3]));g.end()
print('LULUS',ok,'GAGAL',bad)
