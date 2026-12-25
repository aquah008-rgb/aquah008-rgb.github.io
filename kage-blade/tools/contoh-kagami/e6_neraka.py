# v1.71: penyeimbang ninja di duel Neraka. u = pamungkas, a = serangan lain, d = kerusakan yang diterima, h = pemulihan
R("function startDuel(ti,bid,prac){","""/* penyeimbang ninja, HANYA duel tingkat Neraka: u pamungkas, a serangan lain, d kerusakan diterima, h pemulihan, c isi tenaga dari pukulan pamungkas, x penyesuaian bos tertentu (di atas 1 = lebih mudah) */
const NRK={taro:{u:1.65,a:1.08,d:.94,x:{orochi:1.16,mukuro:1.08}},yuki:{u:2.2,a:1.07,d:.95,x:{orochi:1.45,mukuro:1.06}},hana:{c:0,h:.45,d:1.05,x:{orochi:1.06}},kage:{c:0,u:.45,x:{orochi:.9,mukuro:1.04}},hayate:{c:0,u:.78,x:{orochi:.72,shogun:.82,mukuro:1.06}},kohaku:{c:0,u:.6,a:.7,d:1.32,x:{kurozane:.78,hanzaki:.9,shogun:.68,orochi:.56,kuroma:.84,jenderal:.88,mukuro:1.08,tsuchi:1.04,tengu:.96}},kasumi:{c:0,u:.5,d:1.12}};
const NRT={taro:'Murka Golem menembus pertahanan bos, kerusakannya lebih besar.',yuki:'Murka Kutub Utara menembus pertahanan bos, kerusakannya lebih besar.',hana:'pemulihan Hana berkurang. Tombol ULT terisi dari serangan biasa dan jurus saja.',kage:'bos lebih tahan terhadap Malam Tanpa Bulan. Tombol ULT terisi dari serangan biasa dan jurus saja.',hayate:'bos lebih tahan terhadap Tebasan Seribu Bayangan. Tombol ULT terisi dari serangan biasa dan jurus saja.',kohaku:'bos lebih tahan terhadap serangan Kohaku dan memukul lebih keras. Tombol ULT terisi dari serangan biasa dan jurus saja.',kasumi:'bos lebih tahan terhadap Mimpi Kupu-kupu Merah dan memukul sedikit lebih keras. Tombol ULT terisi dari serangan biasa dan jurus saja.'};
const nrk=()=>{const D=G.duel;return D&&D.T.hell&&!D.story&&pl&&pl.h&&NRK[pl.h.id]||null},nrX=q=>q&&q.x&&q.x[G.duel.bid]||1;
const nrH=()=>{const q=nrk();return q&&q.h||1},nrC=()=>{const q=nrk();return q&&q.c!=null?q.c:1};
function startDuel(ti,bid,prac){""")
# kerusakan bos ke pemain
R("lvl:T.lv,dmf:T.dm*(B.dm||1)*(1+(T.lv-1)*.045),wounds:[]};\n G.msgT=0;sfx('roar');shake(8)}","lvl:T.lv,dmf:T.dm*(B.dm||1)*(1+(T.lv-1)*.045)*((nrk()||0).d||1)/nrX(nrk()),wounds:[]};\n G.msgT=0;sfx('roar');shake(8)}")
# kerusakan pemain ke bos
R(" const stg=D.st==='STAG';if(stg&&!o.exe)dmg*=1.5;"," const nq=!o.exe&&nrk();if(nq){const ul=G.ultOn>0,k=(ul?nq.u:nq.a)||1;dmg*=k*nrX(nq);if(ul&&!o.dot&&Math.abs(k-1)>.2&&G.t-(D._ut||-9)>3.5){D._ut=G.t;ftext(e.x,e.y-255,k<1?'TAHAN PAMUNGKAS!':'TITIK LEMAH!',k<1?'#ffd27a':'#8dffd0',24)}}\n const stg=D.st==='STAG';if(stg&&!o.exe)dmg*=1.5;")
# pemulihan Hana
R("if(p.thits%8===0){const v=Math.round(p.maxhp*.04);","if(p.thits%8===0){const v=Math.round(p.maxhp*.04*nrH());")
R("fx.x0=p.x;fx.tick=0;const hv=Math.round(p.maxhp*.25);","fx.x0=p.x;fx.tick=0;const hv=Math.round(p.maxhp*.25*nrH());")
# pukulan pamungkas tidak lagi mengisi pamungkas berikutnya (hanya ninja yang punya c)
R("if(r>G.bestRank)G.bestRank=r;pl.ki=Math.min(100,pl.ki+1.8)}","if(r>G.bestRank)G.bestRank=r;pl.ki=Math.min(100,pl.ki+1.8*(G.ultOn>0&&G.duel?nrC():1))}")
# keterangan di layar Duel saat tingkat Neraka dipilih
R("<em>PILIH KARAKTER<br>& SKIN</em></button>`}","<em>PILIH KARAKTER<br>& SKIN</em></button>${NRT[id]&&DTIER[G.dSel]&&DTIER[G.dSel].hell?`<p class=\"dNk\"><b>Khusus Neraka:</b> ${NRT[id]}</p>`:''}`}")
R(".dpC b{display:block;font:800 17px/1.1 Kanit}",".dNk{margin:7px 0 0;padding:6px 10px;font:600 11.5px/1.35 Kanit;color:#ffe2cc;background:#0008;border-left:3px solid #ff4a6a;border-radius:8px}.dNk b{color:#ff8a9c}\n.dpC b{display:block;font:800 17px/1.1 Kanit}")
# kotak tingkat di atas gambar bos: latar lebih gelap supaya tulisannya terbaca
R("border-radius:12px;border:2px solid #fff2;background:linear-gradient(#ffffff10,#00000060);display:flex;flex-direction:column;align-items:center;gap:1px;color:#fff;transition:transform .12s}","border-radius:12px;border:2px solid #fff2;background:linear-gradient(#2c1822e0,#0b0509f2);display:flex;flex-direction:column;align-items:center;gap:1px;color:#fff;transition:transform .12s}")
