from glib import *
g=G(save=FULL);g.js('window.__noloop=1')
r=g.js('o=>__play(o)',{'s':3,'hero':'ren','skin':'','lv':20,'god':1,'maxT':75,'r':6,'ki':1,'sk':.05,'surv':1,'wave':1})
print(r['err'])
print(g.js('''()=>{const G=__G;const a={};for(const k in G){const v=G[k];if(v===null||typeof v==='number'||typeof v==='boolean'||typeof v==='string')a[k]=v}return a}'''))
print(g.js('()=>[__ev("WARM.on"),__ev("G.spT"),JSON.stringify(G=__G.spq.map(q=>q.e)),__EN.length,__EN.map(e=>[e.type,e.dead,e.hp])]') if False else g.js('()=>[__ev("WARM.on"),__ev("G.spT"),JSON.stringify(__G.spq.map(q=>q.e)),__EN.length,__EN.map(e=>[e.type,e.dead,e.hp])]'))
g.end()
