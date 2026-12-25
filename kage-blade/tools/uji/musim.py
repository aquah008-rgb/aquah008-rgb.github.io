# musim, cerita 300 level, absen, tiket, pecahan, pencapaian, masa coba, tanggal event
import json,sys
from glib import *
ok=0;bad=0
def T(n,c,x=''):
    global ok,bad
    if c:ok+=1
    else:bad+=1
    print(('  ok  ' if c else '  !!  ')+n,x if not c else '',flush=True)
MOCK="(()=>{const R=Date;let off=0;window.__day=d=>{off=d*864e5};window.__at=(y,m,d,h)=>{off=new R(y,m-1,d,h||12).getTime()-R.now()};class D extends R{constructor(...a){if(a.length)super(...a);else super(R.now()+off)}static now(){return R.now()+off}}window.Date=D})()"
S0={'gift0':1,'gift1':1,'stars':[3]*50,'kris':50,'ryo':0,'own':{'ren':1,'aria':1,'taro':1},'lvl':{'ren':30},'mute':1}
g=G(save=S0,init=MOCK);J=g.js;V=lambda c:J('c=>__ev(c)',c);J('window.__noloop=1')
print('1. naskah 300 level')
r=J('''()=>__ev(`(()=>{sagaOn();const B=[],kn=new Set([...HEROES.map(h=>h.id),...MUS.map(m=>m.id)]);let ch=0,ln=0;for(let i=0;i<300;i++){const L=storyOf(i);if(!L||!L.length){B.push('kosong '+(i+1));continue}if(i>=50&&L.length<1)B.push('pendek '+(i+1));for(const q of L){ln++;const t=q[q.length-1];ch=Math.max(ch,t.length);if(!t||t.length>175)B.push('panjang '+(i+1)+':'+(t||'').length);if(q.length===2&&q[0]&&!kn.has(q[0]))B.push('tokoh? '+(i+1)+' '+q[0])}
 if(i>=50){const c=lvI(i);if(!c.t)B.push('judul '+(i+1));if(!(c.bg>=0&&c.bg<=13))B.push('latar '+(i+1)+' '+c.bg);if(c.r&&!RUL[c.r])B.push('aturan '+(i+1)+c.r);if(c.a&&!HB[c.a])B.push('sekutu '+(i+1)+c.a);if(c.k===9){const q=sdX(i);if(!DBD[q.bid])B.push('duel '+(i+1)+q.bid);if(c.b)B.push('b di duel '+(i+1))}else{const X=lvB(i),b=XB[X.ty];if(!b||!X.n)B.push('bos '+(i+1));if(c.b){const q=c.b.split(';');if(!EF[q[1]])B.push('gambar? '+(i+1)+' '+q[1]);if(q[2]&&!SGF[q[2]])B.push('warna? '+(i+1)+' '+q[2]);if(!['ninja','samurai','onmyo','heavy'].includes(q[3]))B.push('gaya? '+(i+1)+' '+q[3]);if(q[0].length>44)B.push('nama panjang '+(i+1)+q[0].length)}}}}
 for(let c=0;c<30;c++){if(!endOf(c*10))B.push('penutup Bab '+(c+1));if(!BABN[c])B.push('nama Bab '+(c+1));if(c>4&&!THM[c+1])B.push('warna Bab '+(c+1))}return{B,ch,ln}})()`)''');T(f"300 level lengkap ({r['ln']} baris, baris terpanjang {r['ch']} huruf)",not r['B'],r['B'][:14])
ex=V("new Set(SGL.filter(x=>x&&x.b).map(x=>x.b.split(';')[0])).size");print('     nama bos khusus:',ex)
print('2. tanggal musim')
for (y,m,d),n in (((2026,12,25),0),((2026,12,31),0),((2027,1,1),1),((2027,3,31),1),((2027,4,1),2),((2028,1,1),5),((2031,9,30),19),((2031,10,1),20),((2036,5,5),20)):
    J('a=>__at(...a)',[y,m,d]);T(f'{d}/{m}/{y} -> musim {n}, Bab {10+n}',V('[sNow(),babMax()]')==[n,10+n],V('[sNow(),babMax()]'))
J('__at(2026,12,25)')
print('3. buka Bab')
J('__start(49,false)');V('winStage()');J('for(let i=0;i<200;i++)__update(1/60)');b=J('[...document.querySelectorAll("#rB button")].map(b=>b.textContent)');T('Lv 50 lanjut ke Lv 51',b[0]=='Level berikutnya',b);J('document.getElementById("rN").click()');T('Lv 51 + cerita',J('__G.stage===50&&__G.mode==="story"'),J('[__G.stage,__G.mode]'));J('document.getElementById("stSkip").click()')
J('__save().stars=Array(99).fill(3)');J('__start(99,false)');J('for(let i=0;i<20;i++)__update(1/60)');k0=J('__save().kris');V('winStage()');J('for(let i=0;i<200;i++)__update(1/60)');b=J('[...document.querySelectorAll("#rB button")].map(b=>b.textContent)');T('Lv 100 = BERSAMBUNG',b[0]=='BERSAMBUNG',b);T('penutup Bab 10 tampil','Hana' in J('document.getElementById("rP").innerText'));T('kristal tamat bos + bintang 3',J('__save().kris')-k0==35,J('__save().kris')-k0)
J('document.getElementById("rN").click()');t=J('document.getElementById("sgrid").innerText');T('halaman Bab 11 menunggu','Hana yang Salah' in t and '1 Januari 2027' in t and '7 hari' in t,t[:200]);T('tidak bisa maju lagi',J('document.getElementById("sNext").disabled'))
V('goStage(100)');T('Lv 101 terkunci sebelum waktunya',J('__G.mode')=='stages')
J('__at(2027,1,1)');V('G.chap=null;stagesScr()');T('1 Januari: Bab 11 terbuka',J('document.querySelectorAll("#sgrid .st").length')==10 and 'Bab 11' in J('document.getElementById("sTitle").textContent'),J('document.getElementById("sTitle").textContent'));V('goStage(100)');T('Lv 101 bisa dimainkan',J('__G.stage===100&&__G.mode==="story"'));J('document.getElementById("stSkip").click()');J('__at(2026,12,25)')
print('4. hadiah level')
J('__save().stars=Array(50).fill(3)');V('menuScr()')
def win(s):
    J('s=>__start(s,false)',s);J('for(let i=0;i<20;i++)__update(1/60)');a=J('[__save().ryo,__save().kris]');V('winStage()');J('for(let i=0;i<200;i++)__update(1/60)');b=J('[__save().ryo,__save().kris]');return b[0]-a[0]-J('__G.coins'),b[1]-a[1]
T('Lv 51 pertama: 4030 Ryo + 10 kristal',win(50)==(4030,10),win);r=win(50);T('mengulang: 30%',r==(1209,0),r);r=win(9);T('Lv 10 mengulang',r==(240,0),r)
print('5. absen')
J('__save().ab=null');V('menuScr()')
T('siap diambil',V('absRdy()'));a=J('[__save().ryo,__save().pj|0,__save().kris]');V('absClaim();absClaim()');T('sekali sehari',J('__save().ryo')-a[0]==200 and not V('absRdy()'))
for d in range(1,28):J('d=>__day(d)',d);V('absClaim()')
b=J('[__save().ryo,__save().pj|0,__save().kris,__save().ab.c]');T('28 hari: 12.500 Ryo, 30 pecahan, 250 kristal',[b[0]-a[0],b[1]-a[1],b[2]-a[2],b[3]]==[12500,30,250,28],[b[0]-a[0],b[1]-a[1],b[2]-a[2],b[3]])
J('__day(28)');n=V('[absRdy(),AB().m,AB().c]');print('     kartu baru setelah penuh:',n);J('__at(2026,12,25)')
print('6. pecahan jiwa dan misi')
J('__save().pj=0;__save().mis=undefined');J('__start(0,false)');J("for(let i=0;i<60;i++)__ev(\"evTask('kill')\")");J("__ev(\"for(let i=0;i<10;i++)evTask('stage');for(let i=0;i<5;i++)evTask('boss');for(let i=0;i<3;i++)misTask('ult');misTask('duel')\")")
V("[0,1,2].forEach(i=>{misClaim('d',i);misClaim('d',i);misClaim('w',i)})");T('harian 3x2 + mingguan 3x5 = 21',J('__save().pj')==21,J('__save().pj'))
T('poin musim',V('TM().ep')>=60+150+200+60,V('TM().ep'))
print('7. hero musim')
pay=lambda:J('document.getElementById("pay").classList.contains("on")');jual=lambda:V("shopItems().filter(x=>/^(mus|tm)_/.test(x.id)).map(x=>x.id+' '+x.p)")
if V('msJual(MUS[0])'):
    T('Kagami dan Tiket Musim dijual',jual()==['mus_kagami Rp5.000','tm_1 Rp15.000'],jual());V("buy('mus_kagami')");T('jendela bayar Kagami',pay() and 'Rp5.000' in J('document.getElementById("payT").textContent'));T('belum dibayar: belum dapat',not J('__save().own.kagami'));J('document.getElementById("payOk").click()')
    T('hero + skin Danau Perak masuk dan dipakai',J('__save().own.kagami===1&&__save().skins.danauperak===1&&__save().skin.kagami==="danauperak"'),J('[__save().own.kagami,__save().skins,__save().skin]'));V("dlg('pay',false);buy('mus_kagami')");T('tidak bisa beli dua kali',not pay());V("buy('tm_1')");T('Tiket Musim masih bisa dibeli',pay() and 'Rp15.000' in J('document.getElementById("payT").textContent'));V("dlg('pay',false)")
    T('skin musim tidak dijual pakai Ryo atau Kristal',V("shopItems().filter(x=>x.id==='s_danauperak').length")==0);J("delete __save().own.kagami;delete __save().skins.danauperak;__save().skin.kagami=null;__save().pj=250");V("msTake('kagami')");T('250 pecahan: hero saja, tanpa skin',J('__save().own.kagami===1&&!__save().skins.danauperak&&__save().pj===0'));T('sisa skinnya masih Rp5.000',jual()[0]=='mus_kagami Rp5.000' and V("shopItems().find(x=>x.id==='mus_kagami').n").startswith('Skin'),V("shopItems().find(x=>x.id==='mus_kagami').n"))
    J('__at(2027,4,2)');T('musim 2 belum ada gambar: Kagami tetap dijual, tiket 2 belum',jual()==['mus_kagami Rp5.000'],jual());V("buy('tm_2')");T('tiket 2 tidak membuka apa-apa',not pay());V("menuScr();musimScr();dlg('musim',false);shopScr('ninja');shopScr('skin');shopScr('paket');dlg('shop',false)");J('__at(2026,12,25)');J("delete __save().own.kagami;__save().skin.kagami=null;__save().pj=0")
else:
    T('belum ada gambar: tidak dijual',jual()==[]);V("buy('mus_kagami');buy('tm_1')");T('tombol beli tidak membuka apa-apa',not pay())
V("MUS[0].id='kage';MUS[0].s='tanabata';HB.kage.mus=1;SKINS.tanabata.mus=1;delete SKINS.tanabata.ev;MSH.kage=MUS[0]");J('__save().skins={};__save().skin={};delete __save().own.kage;__save().pj=249');V("msTake('kage')");T('pecahan kurang: tidak dapat',not J('__save().own.kage'));J('__save().pj=260');V("msTake('kage');msTake('kage')");T('tukar 250 jadi hero saja',J('__save().own.kage===1&&__save().pj===10&&!__save().skins.tanabata'),J('[__save().own.kage,__save().pj]'));T('level hero musim menyusul',J('__save().lvl.kage')==25,J('__save().lvl.kage'))
V("buy('mus_kage')");T('jendela bayar',J('document.getElementById("pay").classList.contains("on")') and 'Rp5.000' in J('document.getElementById("payT").textContent'),J('document.getElementById("payT").textContent'));J('document.getElementById("payOk").click()');T('skin masuk dan dipakai',J('__save().skins.tanabata===1&&__save().skin.kage==="tanabata"'));V("dlg('pay',false);buy('mus_kage')");T('sudah lengkap: tidak bisa beli lagi',not J('document.getElementById("pay").classList.contains("on")'))
T('skin musim tidak dijual pakai Ryo',V("shopItems().filter(x=>x.id==='s_tanabata').length")==0)
print('8. tiket musim')
J('delete __save().own.kage;delete __save().skins.tanabata');V("save.tms={};const T=TM();T.ep=300*12+5");a=J('[__save().ryo,__save().kris,__save().pj|0]');n=V('tmClaim(1)');b=J('[__save().ryo,__save().kris,__save().pj|0]');T('gratis: 12 tingkat',n==12,n);T('jumlah hadiah gratis',[b[i]-a[i] for i in range(3)]==[300*3+400*2+1000,20*3,5*2+15],[b[i]-a[i] for i in range(3)]);T('tidak dobel',V('tmClaim(1)')==0)
V("buy('tm_1')");J('document.getElementById("payOk").click()');T('tiket: hero + skin langsung',J('__save().own.kage===1&&__save().skins.tanabata===1')and V('TM().pr')==1);a=J('[__save().ryo,__save().kris]');n=V('tmClaim(1)');b=J('[__save().ryo,__save().kris]');T('premium menyusul 12 tingkat',n==12,n);T('bingkai didapat',J('__save().bk')==1);V('TM().ep=99999');V('tmClaim(1)');T('gelar + aksesori musim',J('__save().gl===1&&__save().aown.ms1===1'));V('menuScr()');T('gelar tampil di menu','Penjaga Danau Cermin' in J('document.getElementById("hubLv").textContent'))
V("buy('tm_1')");T('tiket tidak bisa dibeli dua kali',not J('document.getElementById("pay").classList.contains("on")'))
J('__save().tms={1:{ep:900,pr:0,f:[1],p:[]}}');J('__at(2027,4,2)');a=J('__save().ryo');V('menuScr()');T('musim lama: sisa hadiah masuk sendiri',J('__save().tms[1].f.length')==3,J('__save().tms[1].f'));T('musim 2 mulai dari nol',V('TM().ep')==0);J('__at(2026,12,25)')
print('9. tiket event: jalur gratis')
J('__save().evp={}');V("const P=evProg(activeEvents()[0]);P.ep=500");a=J('[__save().ryo,__save().kris,__save().pj|0]');V('passClaim(activeEvents()[0].id);passClaim(activeEvents()[0].id)');b=J('[__save().ryo,__save().kris,__save().pj|0]');T('900 Ryo + 40 kristal + 15 pecahan',[b[i]-a[i] for i in range(3)]==[900,40,15],[b[i]-a[i] for i in range(3)])
print('10. pencapaian')
J('__save().st={kill:1200};__save().pc={}');a=J('__save().kris');V("pcClaim('kill');pcClaim('kill');pcClaim('kill')");T('dua tingkat: 20 + 40 kristal',J('__save().kris')-a==60,J('__save().kris')-a);T('Bab dan bintang ikut progres lama',V("pcRow().find(x=>x.k==='bab').v")>=5)
print('11. masa coba')
J('__save().sel="aria";__save().best=2');V('menuScr()');a=J('JSON.stringify([__save().ryo,__save().kris,__save().best,__save().mis,__save().st])');V("tryHero('hayate')");T('main sebagai Hayate Lv 27',J('__pl().h.id')=='hayate' and V("lvlOf('hayate')")==27,V("lvlOf('hayate')"));
r=J('''async()=>{let n=0;while(__G.mode==='play'&&n<60*150){const p=__pl();p.hp=p.maxhp;p.inv=9;for(const e of __EN)if(!e.dead&&n%20===0)__hurt(e,1e7,0,0,{force:1});__update(1/60);n++}return[__G.mode,__G.wave,Math.round(n/60)]}''');T('selesai setelah 5 gelombang',r[0]=='result' and r[1]==5,r);T('layar masa coba','MASA COBA' in J('document.getElementById("rT").textContent'));T('tanpa hadiah, rekor, misi',J('JSON.stringify([__save().ryo,__save().kris,__save().best,__save().mis,__save().st])')==a);J('document.getElementById("rR").click()');T('coba lagi masih Hayate',J('__pl().h.id')=='hayate');V('togglePause()');J('document.getElementById("pOut").click()');T('keluar: kembali ke ninja sendiri',J('__save().sel')=='aria' and not J('!!__save().own.hayate') and J('__G.mode')=='menu');J('document.getElementById("hubSurv").click()');T('bertahan pakai ninja sendiri',J('__pl().h.id')=='aria');V('menuScr()')
J('__save().sel="gin"');J('__start(0,true)');T('hero yang belum dimiliki tidak bisa dipakai diam-diam',J('__pl().h.id')!='gin',J('__pl().h.id'))
print('12. naik level')
V("save.sel='ren';save.own.hana=1;save.lvl={ren:30,hana:1};save.ryo=1e6;save.stars=Array(50).fill(3)");T('hero tertinggal diskon 60%',V("[upCost('ren'),upCost('hana')]")==[3600,50],V("[upCost('ren'),upCost('hana')]"));T('batas level naik bersama Bab',V('lvMax()')==33,V('lvMax()'));J('__save().stars=Array(99).fill(1)');T('Bab 10: batas 45',V('lvMax()')==45,V('lvMax()'));V("menuScr();heroesScr()");
for i in range(20):J('document.getElementById("bUp")&&document.getElementById("bUp").click()')
T('berhenti di batas',J('__save().lvl.ren')==45,J('__save().lvl.ren'))
print('13. event sampai 2031')
r=J('''()=>__ev(`(()=>{const D=Date,o=[];const t=(id,y,m,d)=>evActive(EVENTS.find(e=>e.id===id),new Date(y,m-1,d));const c=[['imlek',2027,2,6,1],['imlek',2028,1,26,1],['imlek',2029,2,13,1],['imlek',2030,2,3,1],['imlek',2031,1,23,1],['ramadan',2028,2,10,1],['lebaran',2027,3,10,1],['lebaran',2028,2,27,1],['lebaran',2029,2,15,1],['lebaran',2030,2,5,1],['lebaran',2031,1,25,1],['natal',2030,12,25,1],['newyear',2029,1,3,1],['newyear',2028,12,27,1],['merdeka',2031,8,17,1],['imlek',2028,3,3,0],['lebaran',2029,6,6,0]];for(const q of c)if((t(q[0],q[1],q[2],q[3])?1:0)!==q[4])o.push(q.join('-'));return o})()`)''');T('hari besar pas',not r,r)
for y,m,d in((2028,6,1),(2030,12,20),(2031,2,5)):
    J('a=>__at(...a)',[y,m,d]);r=V("EVENTS.map(e=>[e.id,evNext(e).getFullYear(),evEnd(e)>=new Date(),evNext(e)>=new Date()])");T(f'jadwal berikutnya dari {d}/{m}/{y}',all(x[2] and x[3] for x in r),r);V("menuScr();eventScr();shopScr('event');dlg('shop',false);dlg('event',false);musimScr();dlg('musim',false)")
J('__at(2032,3,1)');V("menuScr();musimScr();dlg('musim',false);save.stars=Array(300).fill(3);G.chap=null;stagesScr()");T('tahun 2032: Bab 30 terakhir','Bab 30' in J('document.getElementById("sTitle").textContent') and J('document.getElementById("sNext").disabled'));J('__start(299,false)');J('for(let i=0;i<20;i++)__update(1/60)');V('winStage()');J('for(let i=0;i<200;i++)__update(1/60)');b=J('[...document.querySelectorAll("#rB button")].map(b=>b.textContent)');T('Lv 300 = TAMAT','TAMAT' in b[0],b);J('document.getElementById("rN").click()');J('__at(2026,12,25)')
print('E',g.E[:5],J('__errs.slice(0,5)'));g.end()
print('14. simpanan rusak')
for nm,sv in {'musim rusak':'{"tms":{"1":5,"2":{"f":"x"},"3":{"ep":-9}},"ab":"x","pc":[1],"st":7,"pj":"abc","stars":[3,3],"gift0":1,"gift1":1}','300 level':json.dumps({'stars':[2]*310,'gift0':1,'gift1':1,'lvl':{'ren':999},'pj':5}),'bingkai aneh':'{"bk":99,"gl":77,"gift0":1,"gift1":1}'}.items():
    g=G(save=sv);J=g.js;J('__ev("menuScr();musimScr();absScr();shopScr(\'misi\');shopScr(\'paket\');dlg(\'shop\',false);heroesScr();stagesScr();skinScr(\'acc\')")');T(nm,not g.E and not J('__errs.length') and J('__save().stars.length')<=300 and J('__save().lvl.ren||1')<=105,(g.E[:2],J('__errs.slice(0,2)')));g.end()
print('LULUS',ok,'GAGAL',bad)
