from glib import *
g=G(save=FULL,init="(()=>{const o=Storage.prototype.setItem;window.__ls=[];Storage.prototype.setItem=function(k,v){window.__ls.push([k,v.length,window.__G?__G.mode:'']);return o.call(this,k,v)}})()")
g.js('window.__noloop=1');g.js('()=>{__ls.length=0}')
for o in [{'s':24,'hero':'ren'},{'duel':[1,'oni'],'hero':'aria'},{'s':3,'surv':1,'hero':'rai'}]:
    r=g.js('o=>__play(o)',{**o,'skin':'','lv':20,'god':1,'maxT':60,'r':60,'ki':1});print(o,r['t'],r['mode'],g.js('()=>{const c={};for(const[k,n,m]of __ls){const q=k+"/"+m;c[q]=c[q]||[0,0];c[q][0]++;c[q][1]=Math.max(c[q][1],n)}__ls.length=0;return c}'))
g.end()
