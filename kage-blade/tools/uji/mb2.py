import sys
from glib import *
g=G(save=FULL);g.js('window.__noloop=1')
MB='''async(tag)=>{const ctx=__X.ctx;const A=window.__A||(window.__A=(()=>{const A=document.createElement('canvas');A.width=A.height=512;const x=A.getContext('2d');x.fillStyle='#f8a';for(let i=0;i<256;i++){x.beginPath();x.arc(i%16*32+16,(i>>4)*32+16,13,0,7);x.fill()}return A})());
 const N=900,F=20,P=[...Array(N)].map((_,i)=>[Math.random()*960,Math.random()*540,Math.random()*6,4+Math.random()*8]);const o={};
 const run=async(nm,fn)=>{let js=0;for(let f=0;f<F;f++){const a=performance.now();ctx.save();ctx.beginPath();fn(f);ctx.restore();js+=performance.now()-a;await new Promise(r=>requestAnimationFrame(r))}o[nm]=+(js/F).toFixed(2)};
 await run('gambar',f=>{for(const p of P)ctx.drawImage(A,0,0,32,32,p[0]-p[3],p[1]-p[3],p[3]*2,p[3]*2)});
 await run('putar',f=>{for(const p of P){const c=Math.cos(p[2]+f),s=Math.sin(p[2]+f);ctx.setTransform(c,s,-s,c,p[0],p[1]);ctx.drawImage(A,0,0,32,32,-p[3],-p[3],p[3]*2,p[3]*2)}});
 await run('putar atlas game',f=>{const A=__ev('PTA.c');if(!A)return;for(const p of P){const c=Math.cos(p[2]+f),s=Math.sin(p[2]+f);ctx.setTransform(c,s,-s,c,p[0],p[1]);ctx.drawImage(A,0,0,32,32,-p[3],-p[3],p[3]*2,p[3]*2)}});
 return tag+' '+JSON.stringify(o)}'''
print(g.js(MB,'awal'))
for a in sys.argv[1:]:
    h,k,s=(a.split('/')+['',''])[:3]
    r=g.js('o=>__play(o)',{'s':int(s or 20),'hero':h,'skin':k,'lv':20,'god':1,'maxT':25,'r':4,'ki':1});print(a,'gambar rata',r['rA'],'maks',r['rMax']);print(g.js(MB,'setelah'),flush=True)
g.end()
