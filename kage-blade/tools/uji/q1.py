from glib import *
g=G(save=FULL)
print(g.js('''()=>JSON.stringify(__ev(`({hay:typeof SPM.hayate,own:Object.getOwnPropertyNames(SPM).length,proto:Object.getPrototypeOf(SPM)===Object.prototype,ap:Object.keys(APP),eap:Object.keys(EAP),spfl:Object.fromEntries(Object.entries(SPF).map(([k,v])=>[k,v.length+'/'+(SPRUN[k]||[]).length+'/'+(SPU[k]||[]).length])),skp:Object.keys(SKFX||{})})`))''')[:4000]);print(g.E);g.end()
