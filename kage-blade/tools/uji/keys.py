from glib import *
g=G(save=FULL)
print(g.js('''()=>JSON.stringify(__ev(`({SPF:Object.keys(SPF),SPRUN:Object.keys(SPRUN),SPU:Object.keys(SPU),RIG:Object.keys(RIG),SKINS:Object.entries(SKINS).map(([k,v])=>[k,v.hero,v.spr||'',v.n,v.card||''].join('|')),EF:Object.keys(EF),SPM:Object.keys(SPM),EB,HER:HEROES.map(h=>[h.id,h.name,h.price,h.prem||'',h.secret||0].join('|')),LIM,GIFT,ACCS,SXC,EKJ})`))''')[:8000]);print(g.E);g.end()
