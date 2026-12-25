# poster hero musim yang lembar geraknya belum ada: wajahnya sudah tampil, tapi belum dijual
R("v1.67","v1.70",3)
R("const msPic=(m,big)=>msReady(m)?(big?heroArt(m.s&&SKINS[m.s]&&SKINS[m.s].spr||m.id):'assets/card/'+m.id+'.webp'):msArt(m.id,big);",
  "/* hero musim yang posternya sudah ada walau lembar geraknya belum: wajahnya tampil, tapi belum dijual */\nconst MSP={kagami:1};\nconst msPic=(m,big)=>msReady(m)||MSP[m.id]?(big?heroArt(msReady(m)&&m.s&&SKINS[m.s]&&SKINS[m.s].spr||m.id):'assets/card/'+m.id+'.webp'):msArt(m.id,big);")
R("<img src=\"${msArt(m.id)}\" alt=\"\"><em class=\"swR g\">","<img src=\"${msPic(m)}\" alt=\"\"><em class=\"swR g\">")
R("if(ms)$('stImg').src=msArt(id);","if(ms)$('stImg').src=msPic(MSH[id]);")
# layar tidak lagi gelap kalau level diulang di tengah jurus pamungkas
R("function startStage(s,surv){if(!G.trial)selFix();","function startStage(s,surv){if(!G.trial)selFix();G.ultOn=0;")
