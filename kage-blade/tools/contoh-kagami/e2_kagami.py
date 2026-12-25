# hero Kagami: dipasang hanya kalau gambarnya siap (p168/kagami_data.json) atau mode coba (KGDEV=1)
import os
KGDEV=os.environ.get('KGDEV');KGD=json.load(open(D+'kagami_data.json')) if os.path.exists(D+'kagami_data.json') else None
if KGDEV or KGD:
    R("u:{n:'Pawai Seratus Iblis',k:'hyakki'}}];","u:{n:'Pawai Seratus Iblis',k:'hyakki'}},\n {id:'kagami',name:'Kagami',title:'Penjaga Danau',el:'Cermin',c:'#2a6a9a',g:'#7fe4fa',hair:'pony',hc:'#1c2438',wpn:'yari',st:[1.1,1.18,1.1],price:0,mus:1,\n  s1:{n:'Tusukan Pantulan',k:'kgThrust'},s2:{n:'Danau Cermin',k:'kgLake'},s3:{n:'Perisai Cermin',k:'kgWard'},s4:{n:'Loncat Pantulan',k:'kgLeap'},u:{n:'Negeri Cermin',k:'kgRealm'}}];")
    R("great:{len:84,rng:120,sp:.8,dm:1.45},","great:{len:84,rng:120,sp:.8,dm:1.45},yari:{len:78,rng:118,sp:1.02,dm:1},")
    R("EAP.gin=APP.gin;","EAP.gin=APP.gin;APP.kagami=Object.assign({},APP.yuki,{hair:'#1c2438',top:'#2f4fa8',pants:'#25304a',acc:'#9fe0f0',eye:'#3a9ad0'});")
    if KGD:
        R("EF.gin={f:SPF.gin,","SPF.kagami="+json.dumps(KGD['f'],separators=(',',':'))+";SPRUN.kagami="+json.dumps(KGD['r'],separators=(',',':'))+";\nEF.gin={f:SPF.gin,")
        R("const RIB={","RIG.kagami="+json.dumps(KGD['rig'],separators=(',',':'))+";\nconst RIB={")
    else:
        FM='/home/claude/sheets/kagami/fight_meta.json';HF=os.path.exists(FM)
        R("EF.gin={f:SPF.gin,","SPF.kagami="+(json.dumps(json.load(open(FM)),separators=(',',':')) if HF else 'SPF.hana.slice()')+";SPRUN.kagami=SPRUN.hana.slice();\nEF.gin={f:SPF.gin,")
        R("for(const id in SPRUN)L(id+'_r','assets/rig/'+id+'_g.webp?v=152'","for(const id in SPRUN)L(id+'_r','assets/rig/'+(id==='kagami'?'hana':id)+'_g.webp?v=152'")
        if not HF:R("for(const id in SPF)L(id+'_f','assets/spr/'+id+'_f.webp'","for(const id in SPF)L(id+'_f','assets/spr/'+(id==='kagami'?'hana':id)+'_f.webp'")
        R("const RIB={","RIG.kagami=RIG.hana;\nconst RIB={")
    R("EF.gin={f:SPF.gin,","Object.defineProperty(SPM,'kagami',{get(){return SPM.kage},enumerable:false});\nEF.gin={f:SPF.gin,")
    R("['ren','aria','hana','yuki','taro','daiki','kohaku','kage'].forEach(id=>{IMG.cut[id]","['ren','aria','hana','yuki','taro','daiki','kohaku','kage','kagami'].forEach(id=>{IMG.cut[id]")
    R("const SPEARS=[],SPSIZE={","const SPEARS=[],SPSIZE={kagami:.97,")
    # gagang tombak tetap lurus: di atas garis sy tidak ikut melambai, selendang di bawahnya tetap melambai
    R(" for(let k=0;k<N;k++){const a=k*sw,b=a+sw,ya=off(a),yb=off(b);c.save();c.transform(1,(yb-ya)/sw,0,1,a-px,ya-py);c.drawImage(I,r[0]+a,r[1],sw+.6,h,0,0,sw+.6,h);c.restore()}c.restore()}",
      " const sy=m.sy||0;if(sy)c.drawImage(I,r[0],r[1],xb,sy,-px,-py,xb,sy);\n for(let k=0;k<N;k++){const a=k*sw,b=a+sw,ya=off(a),yb=off(b);c.save();c.transform(1,(yb-ya)/sw,0,1,a-px,ya-py);c.drawImage(I,r[0]+a,r[1]+sy,sw+.6,h-sy,0,sy,sw+.6,h-sy);c.restore()}c.restore()}")
    # tabel gaya
    R("kage:['shadow','#9c7bff','#efe6ff'],gin:","kage:['shadow','#9c7bff','#efe6ff'],kagami:['shard','#6fd8f4','#f2fdff'],gin:")
    R(" gin(){const C=KRC(p);PR.push({k:'kcres',"," kagami(){const C=KGC(p);G.fx.push({k:'kgd',x:p.x+f*20,y:cy,f,t:0,d:lv===2?1.05:.85,R:lv===2?430:330,r:lv===2?52:40,dmg:p.atk*(lv===2?1.5:1.1),hm:new Map(),C});ST({len:RX*1.1,w:th*.6,col:C.c1,core:'#fff'});A({a0:-2.6,a1:.8,sy:.5,col:C.c1,core:'#fff'})},\n  gin(){const C=KRC(p);PR.push({k:'kcres',")
    R("  gin(){// silver iai:","""  kagami(){// tombak cermin: sapuan panjang tipis, tusukan lurus, pecahan kaca
   const C=KGC(p),T={w:th*.6,col:C.c1,core:'#ffffff',sw:.06,d:.28};
   if(hi===0)A(Object.assign({a0:-2.7,a1:.75,sy:.5,r:R*1.15},T));else if(hi===1)A(Object.assign({a0:1.2,a1:-2.2,sy:.95,r:R*1.1},T));
   else if(hi===2){ST({x:p.x-f*20,len:wp.rng*2.05,w:th*.7,col:C.c1,core:'#fff'});G.fx.push({k:'kgm',x:p.x+f*wp.rng*1.3,y:cy,r:34,t:0,d:.2,C,sx:.45})}
   else if(hi===3){A(Object.assign({a0:1.7,a1:-2.1,sy:1.2,r:R*1.25,d:.36},T,{w:th}));A(Object.assign({a0:-2.6,a1:.8,sy:.4,r:R*1.2,t:-.08},T));G.fx.push({k:'kgm',x:cx+f*R*.65,y:cy-10,r:56,t:0,d:.24,br:1,C})}
   else BASE();P(hi===3?12:6)},
  gin(){// silver iai:""")
    R(" gin:['Iai Tertunda',"," kagami:['Bayangan di Cermin','Setiap 4 pukulan kena, pantulannya ikut menusuk musuh itu dari belakang.'],\n gin:['Iai Tertunda',")
    R(" else if(id==='gin'&&!e.dead){e.ginM="," else if(id==='kagami'&&p.thits%4===0&&!e.dead){const sd=Math.sign(e.x-p.x)||p.f;kgClone(e.x+sd*112,-sd,{t:-.03,d:.36,m:.6,one:e})}\n else if(id==='gin'&&!e.dead){e.ginM=")
    R("function traitTick(p,dt){skinAura(p,dt);wAura(p,dt);","function traitTick(p,dt){skinAura(p,dt);wAura(p,dt);if(p.h.id==='kagami')kgTick(p);")
    R(" if(p.sk&&p.sk.inv)return;\n const arm="," if(p.sk&&p.sk.inv){if(p.sk.k==='kgWard')kgBlock(p,fromX);return}\n const arm=")
    # lapisan gambar dan waktu
    R(" else if(f.k==='vtend')vtendTick(f,dt);"," else if(f.k==='vtend')vtendTick(f,dt);else if(KGF[f.k]){if(KGF[f.k].t&&f.t>=0)KGF[f.k].t(f,dt)}")
    R("else if(f.k==='vtend')drawVtend(f);","else if(f.k==='vtend')drawVtend(f);else if(KGF[f.k]){if(KGF[f.k].d&&f.t>=0)KGF[f.k].d(f)}")
    R("else if(f.k==='rrise')drawRrise(f);else if(f.k==='ult')drawSakuraBloom(f)}","else if(f.k==='rrise')drawRrise(f);else if(f.k==='kgl')KGF.kgl.g(f);else if(f.k==='ult')drawSakuraBloom(f)}")
    R("for(const q of PR){if(q.k==='senb')drawSenb(q);","for(const q of PR){if(q.k==='senb')drawSenb(q);else if(q.k==='kgs')drawKgs(q);")
    R("function drawUltFront(f){drawUltFront2(f);","function drawUltFront(f){drawUltFront2(f);if(f.v==='kgRealm')drawKgRealm(f);")
    R("drawGinOni();drawDreamBack();","drawGinOni();kgRealmBack();drawDreamBack();")
    R("drawSkinUlt();heroSkillFx(pl,true);","drawSkinUlt();heroSkillFx(pl,true);kgOver(pl);")
    R("Kegelapan:'glow'};","Kegelapan:'glow',Cermin:'shard'};")
    R("hayate:'#2a5ad0',gin:'#a0101e'};","hayate:'#2a5ad0',gin:'#a0101e',kagami:'#1f6f9a'};")
    R("hayate:'光',gin:'鬼'};","hayate:'光',gin:'鬼',kagami:'鏡'};")
    R("K3CFG.H[h.id]||K3CFG.H.ren,{wpn:h.wpn,","K3CFG.H[h.id]||K3CFG.H.ren,{wpn:h.wpn==='yari'?'great':h.wpn,")
    R("chain:'kusarigama'})[h.wpn]}","chain:'kusarigama',yari:'tombak cermin'})[h.wpn]}")
    # pose tombak
    R("  else if(s==='skill'&&e.sk){const v=SKP[e.sk.k]","  else if(id==='kagami'&&s==='skill'&&e.sk&&(e.sk.k==='kgThrust'||e.sk.k==='kgLeap')){const q=e.sk;if(q.k==='kgThrust'){const a=q.t<.07;fi=a?KGP.up:KGP.st;dx=a?-8:30;sx=!a&&q.t<.2?1.14:1;rot=a?-.05:.03}else if(q.ph===2){fi=KGP.st;rot=1.2}else if(q.ph===3)fi=6;else fi=KGP.air}\n  else if(s==='skill'&&e.sk){const v=SKP[e.sk.k]")
    R("   else if(!e.ground)fi=4,rot=k<.3?-.1:.12;else if(w==='S1w'){","   else if(!e.ground)fi=4,rot=k<.3?-.1:.12;else if(id==='kagami'&&/^S[1-4]w$/.test(w)){const n=+w[1],a=k<(n===4?.4:.3);fi=a?(n===2?KGP.lo:n===3?0:KGP.up):n===1?KGP.lo:n===2?KGP.up:KGP.st;dx=a?(n===3?-12:-5):n===3?26:14;sx=!a&&k<.5?(n===3?1.14:1.06):1;sy=a?1-.03*Math.min(1,k/.3):1;rot=a?-.03:n===4?-.05:.02;if(n===4)R.dy=a?0:-26*Math.sin(Math.min(1,(k-.4)/.55)*Math.PI)}\n   else if(w==='S1w'){")
    kg=open(D+'kagami.js',encoding='utf8').read()
    R("/* ---------- v1.11: Kasumi, Kunoichi Kupu-kupu",kg+"\n/* ---------- v1.11: Kasumi, Kunoichi Kupu-kupu")
    if KGDEV:R("MUS.forEach(m=>MSH[m.id]=m);","MUS.forEach(m=>MSH[m.id]=m);")
