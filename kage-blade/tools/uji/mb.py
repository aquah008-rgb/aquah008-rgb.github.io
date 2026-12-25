from glib import *
g=G(save=FULL);g.js('window.__noloop=1')
r=g.js('''async()=>{const ctx=__X.ctx,out={};const A=document.createElement('canvas');A.width=A.height=512;{const x=A.getContext('2d');x.fillStyle='#f8a';for(let i=0;i<256;i++){x.beginPath();x.arc(i%16*32+16,(i>>4)*32+16,13,0,7);x.fill()}}const D=CanvasRenderingContext2D.prototype.drawImage;
 const N=900,F=60;const run=async(nm,fn)=>{await new Promise(r=>setTimeout(r,200));const t0=performance.now();let js=0;for(let f=0;f<F;f++){const a=performance.now();ctx.setTransform(1,0,0,1,0,0);ctx.fillStyle='#223';ctx.fillRect(0,0,960,540);ctx.beginPath();fn(f);js+=performance.now()-a;await new Promise(r=>requestAnimationFrame(r))}out[nm]=[+(js/F).toFixed(2),+((performance.now()-t0)/F).toFixed(1)]};
 const P=[...Array(N)].map((_,i)=>[Math.random()*960,Math.random()*540,Math.random()*6,4+Math.random()*8]);
 await run('kosong',()=>{});
 await run('gambar saja',f=>{for(const p of P)ctx.drawImage(A,0,0,32,32,p[0]-p[3],p[1]-p[3],p[3]*2,p[3]*2)});
 await run('setTransform+gambar',f=>{for(const p of P){const c=Math.cos(p[2]+f),s=Math.sin(p[2]+f);ctx.setTransform(c,s,-s,c,p[0],p[1]);ctx.drawImage(A,0,0,32,32,-p[3],-p[3],p[3]*2,p[3]*2)}});
 await run('save+transform+gambar+restore',f=>{for(const p of P){const c=Math.cos(p[2]+f),s=Math.sin(p[2]+f);ctx.save();ctx.transform(c,s,-s,c,p[0],p[1]);ctx.drawImage(A,0,0,32,32,-p[3],-p[3],p[3]*2,p[3]*2);ctx.restore()}});
 await run('setTransform saja',f=>{for(const p of P){const c=Math.cos(p[2]+f),s=Math.sin(p[2]+f);ctx.setTransform(c,s,-s,c,p[0],p[1])}});
 ctx.setTransform(1,0,0,1,0,0);
 await run('elips lama',f=>{for(const p of P){ctx.save();ctx.translate(p[0],p[1]);ctx.rotate(p[2]+f);ctx.fillStyle='#f8a';ctx.beginPath();ctx.ellipse(0,0,p[3]*1.4,p[3]*.6,0,0,7);ctx.fill();ctx.restore()}});
 ctx.save();ctx.beginPath();ctx.rect(0,0,900,500);ctx.clip();await run('setTransform+gambar dlm save/clip',f=>{for(const p of P){const c=Math.cos(p[2]+f),s=Math.sin(p[2]+f);ctx.setTransform(c,s,-s,c,p[0],p[1]);ctx.drawImage(A,0,0,32,32,-p[3],-p[3],p[3]*2,p[3]*2)}});ctx.restore();
 ctx.save();ctx.translate(3,2);await run('setTransform+gambar dlm save',f=>{for(const p of P){const c=Math.cos(p[2]+f),s=Math.sin(p[2]+f);ctx.setTransform(c,s,-s,c,p[0],p[1]);ctx.drawImage(A,0,0,32,32,-p[3],-p[3],p[3]*2,p[3]*2)}});ctx.restore();
 return out}''')
for k,v in r.items():print('%-38s js %6.2f ms  bingkai %5.1f ms'%(k,*v))
g.end()
