# hero musim boleh dimainkan (coba gratis, tukar Pecahan) begitu gambarnya ada; dijual Rp5.000 baru setelah skinnya ada
if KGDEV or KGD:
    R("const msRel=m=>msReady(m)&&m.no<=msNow();","const msRel=m=>msReady(m)&&m.no<=msNow(),msJual=m=>msRel(m)&&!!(m.s&&SKINS[m.s]);")
    R("SHOP.musim=MUS.filter(msRel).map(","SHOP.musim=MUS.filter(msJual).map(")
    R("if(msRel(MUS[sn-1]))SHOP.musim.push(","if(msJual(MUS[sn-1]))SHOP.musim.push(")
    R("chip:msRel(m)?'Rp5.000':'SEGERA'}}","chip:msJual(m)?'Rp5.000':msRel(m)?'LEWAT MISI':'SEGERA'}}")
    R("rd=msRel(m),own=save.own[m.id],full=own&&(!m.s||ownS(m.s)),pj=PJ(),nw=new Date();","rd=msRel(m),sl=msJual(m),own=save.own[m.id],full=own&&(!m.s||ownS(m.s)),pj=PJ(),nw=new Date();")
    R("<button class=\"gbtn\" data-buy=\"mus_${m.id}\" ${rd?'':'disabled'}>${rd?(own?","<button class=\"gbtn\" data-buy=\"mus_${m.id}\" ${sl?'':'disabled'}>${sl?(own?")
    R("+' · Rp5.000':msReady(m)?'MULAI '+","+' · Rp5.000':rd?'SKIN SEGERA HADIR':msReady(m)?'MULAI '+")
    R("data-buy=\"tm_${msV}\" ${rd?'':'disabled'}>${rd?'TIKET MUSIM · Rp15.000'","data-buy=\"tm_${msV}\" ${sl?'':'disabled'}>${sl?'TIKET MUSIM · Rp15.000'")
    R("function msCards(){const n=msNow(),m=MUS[n-1],rd=msRel(m),","function msCards(){const n=msNow(),m=MUS[n-1],rd=msRel(m),sl=msJual(m),")
    R("tag:full?'MILIKMU':rd?'HERO + SKIN':'SEGERA HADIR',tagOwn:full,name:'Hero Musim: '+m.n","tag:full?'MILIKMU':sl?'HERO + SKIN':rd?'COBA GRATIS':'SEGERA HADIR',tagOwn:full,name:'Hero Musim: '+m.n")
    R("btn:full?'DIMILIKI':rd?'BELI':'SEGERA HADIR',attr:`data-buy=\"mus_${m.id}\"`,dis:full||!rd})}","btn:full?'DIMILIKI':sl?'BELI':rd?'COBA GRATIS':'SEGERA HADIR',attr:sl?`data-buy=\"mus_${m.id}\"`:`data-try=\"${m.id}\"`,dis:full||!rd})}")
    R("toast(m.n+' bergabung! Skin musimnya bisa dibeli kapan saja')","toast(m.n+' bergabung!'+(msJual(m)?' Skin musimnya bisa dibeli kapan saja':' Skin musimnya segera hadir'))")
    # Kagami ikut bertarung di Bab 11 dan 14
    for a,b in[("@106|Cara Masuk ke Cermin|b=","@106|Cara Masuk ke Cermin|a=kagami|b="),("@109|Penjara Bunga Layu|b=","@109|Penjara Bunga Layu|a=kagami|b="),("@134|Ribuan Surat","@134|Ribuan Surat|a=kagami"),("@138|Retakan Terakhir|b=","@138|Retakan Terakhir|a=kagami|b=")]:R(a,b)
    # mode grafis 3D memakai badan kunoichi, bukan Ren
    R(" taro:{g:'m',anime:1,hairStyle:'messy',eye:'#4a8a3a'"," kagami:{g:'f',anime:1,hairStyle:'buns',eye:'#3a9ad0',brow:'#1c2438',tint:T('#2f4fa8','#1c2438'),scarf:'#9fe0f0',belt:'#9fe0f0',wrap:'#c4d0dc',c:'#5ed0ec'},\n taro:{g:'m',anime:1,hairStyle:'messy',eye:'#4a8a3a'")
    # 13 ninja: kisi layar Ninja jadi 7 kolom, hero musim terbaru tampil paling depan di toko
    R("#heroes .grid{position:absolute;","#heroes .grid.g7{grid-template-columns:repeat(7,minmax(0,1fr));gap:7px}#heroes .grid.g7 .card img{left:-37px}#heroes .grid.g7 .card b{font-size:15px}#heroes .grid.g7 .card i{font-size:10px}\n#heroes .grid{position:absolute;")
    s=s.replace("#heroes .grid.g7{grid-template-columns:repeat(7,minmax(0,1fr));gap:7px}","",1).replace("display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:8px}","display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:8px}\n#heroes .grid.g7{grid-template-columns:repeat(7,minmax(0,1fr));gap:7px}",1)
    R(" $('grid').innerHTML=HEROES.map("," $('grid').classList.toggle('g7',HEROES.length>12);$('grid').innerHTML=HEROES.map(")
    R("const G2=HEROES.map(x=>{const t=heroSt(x)","const G2=HSR().map(x=>{const t=heroSt(x)")
    R("const G2=HEROES.map(x=>{const t=skSt(x.id)","const G2=HSR().map(x=>{const t=skSt(x.id)")
    R("const msRel=m=>msReady(m)","const HSR=()=>HEROES.filter(h=>h.mus).sort((a,b)=>b.mus-a.mus).concat(HEROES.filter(h=>!h.mus));\nconst msRel=m=>msReady(m)")
    R("b=`<div class=\"pkG\">${HEROES.map(","b=`<div class=\"pkG\">${HSR().map(")
    R("'Naik Lv '+(lv+1)+' · '+upCost(h.id)+(lv<topLv()-2?' (-60%)':'')}</button>","'Naik Lv '+(lv+1)+'<small>'+num(upCost(h.id))+' Ryo'+(lv<topLv()-2?' · -60%':'')+'</small>'}</button>")
    R("#heroes .grid{position:absolute;","#bUp small{display:block;font:700 11.5px Kanit;white-space:nowrap;opacity:.85}\n#heroes .grid{position:absolute;")
