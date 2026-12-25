/* tunggu gambar yang dibutuhkan panggung ini */
window.__imgs1=async()=>{const w=__ev('WARM');if(!w.on)__ev('warmGo()');for(let i=0;i<900&&w.on;i++){try{if(!__ev('warmTick(performance.now())'))break}catch(e){__errs.push('W '+(e.stack||e));w.on=0}await new Promise(r=>setTimeout(r,8))}w.on=0};
/* bot pemain untuk story / bertahan / duel */
window.__K=window.__K||{};
window.__fin=v=>typeof v==='number'&&isFinite(v);
window.__chk=()=>{const G=__G,p=__pl(),bad=[];for(const k of['x','y','vx','vy','hp','ki','lag','ph'])if(p[k]!=null&&!__fin(p[k]))bad.push('p.'+k+'='+p[k]);for(const k of['cam','t','zoom','shake','slow','coins','time'])if(!__fin(G[k]))bad.push('G.'+k+'='+G[k]);
 for(const e of __EN)for(const k of['x','y','vx','vy','hp','sc','lag'])if(!__fin(e[k]))bad.push(e.type+'.'+k+'='+e[k]);for(const q of __PR)for(const k of['x','y','vx','vy','life'])if(!__fin(q[k]))bad.push('PR.'+q.k+'.'+k+'='+q[k]);
 for(const f of G.fx)for(const k of['x','y','t','d'])if(f[k]!=null&&!__fin(f[k]))bad.push('fx.'+f.k+'.'+k+'='+f[k]);
 const nn=(o,n)=>{for(const k in o)if(typeof o[k]==='number'&&o[k]!==o[k])bad.push(n+'.'+k+'=NaN')};nn(G,'G');nn(p,'p');for(const e of __EN){nn(e,e.type);if(e.D)nn(e.D,e.type+'.D')}for(const f of G.fx)nn(f,'fx.'+f.k);for(const q of __PR)nn(q,'PR.'+q.k);if(G.duel)nn(G.duel,'duel');
 if(p.x<-60||p.x>G.ww+60)bad.push('pl keluar x='+Math.round(p.x)+' ww='+G.ww);if(p.y>540||p.y<-900)bad.push('pl keluar y='+Math.round(p.y));
 for(const e of __EN)if(!e.dead&&(e.x<-300||e.x>G.ww+400||e.y>700||e.y<-1500))bad.push(e.type+' keluar '+Math.round(e.x)+','+Math.round(e.y)+' '+e.state);return bad};
window.__play=async o=>{const v=__save(),IN=__IN,G=__G;v.own[o.hero]=1;v.lvl[o.hero]=o.lv||10;v.sel=o.hero;v.skins=v.skins||{};v.skin=v.skin||{};if(o.skin)v.skins[o.skin]=1;v.skin[o.hero]=o.skin||null;v.kris=1000;if(o.acc){v.aown=v.aown||{};v.aown[o.acc]=1;(v.acc=v.acc||{})[o.hero]=o.acc}
 v.sk=v.sk||{};v.sk[o.hero]=[0,5,5,5,5];
 if(o.duel)__duel(o.duel[0],o.duel[1],true);else __start(o.s|0,!!o.surv);await __imgs1();if(o.wave){G.wave=o.wave-1}
 const R={s:o.s,hero:o.hero,skin:o.skin||'',bad:[],err:[],pt:0,pr:0,fx:0,en:0,pk:0,ft:0,rev:0,uMs:0,rMs:0,uMax:0,rMax:0,rN:0,waves:0};
 let p=__pl(),t=0,hold=0,stuck=0,lastSig='',ln=0,wave0=0;const dt=1/60,N=Math.round((o.maxT||240)/dt);
 for(let i=0;i<N;i++){p=__pl();
  if(G.mode==='revive'){R.rev++;if(o.giveUp||R.rev>6){document.getElementById('rvNo').click()}else document.getElementById('rvGo').click();if(G.mode==='revive'){R.err.push('revive macet');break}continue}
  if(G.mode==='result'||G.mode!=='play'){break}
  if(o.god){p.hp=p.maxhp}
  if(o.ki&&t-(R._lu==null?-9:R._lu)>7){p.ki=100;R._lu=t}
  const L=__EN.filter(e=>!e.dead);let e=null,d=1e9;for(const q of L){const a=Math.abs(q.x-p.x);if(a<d){d=a;e=q}}
  IN.ax=0;if(!e){IN.atk=0;IN.hold=0;if(!G.lock&&G.zones[G.zi+1]){__K.KeyD=1;__K.KeyA=0}else{const z=G.zones[Math.max(0,G.zi)];const cx=z?z.x+550:p.x;__K.KeyD=p.x<cx-60?1:0;__K.KeyA=p.x>cx+60?1:0}}
  else{const s=Math.sign(e.x-p.x);__K.KeyD=d>85&&s>0?1:0;__K.KeyA=d>85&&s<0?1:0;
   if(hold>0){hold-=dt;if(hold<=0)IN.hold=0}
   else if(d<170&&Math.random()<.22)IN.atk=1;
   if(hold<=0&&Math.random()<.004){IN.atk=1;IN.hold=1;hold=.25+Math.random()*1.2}
   if(d<420){for(const k of['s1','s2','s3','s4'])if(Math.random()<(o.sk||.012))IN[k]=1;if(p.ki>=100&&Math.random()<.05)IN.ult=1}
   if(Math.random()<.012)IN.jump=1;if(Math.random()<.014)IN.dash=1;__K.KeyS=!p.ground&&Math.random()<.3?1:0;if(!p.ground&&Math.random()<.1)IN.atk=1}
  const a=performance.now();try{__update(dt)}catch(err){R.err.push('update: '+(err.stack||err).slice(0,500));if(R.err.length>4)break}const b=performance.now();R.uMs+=b-a;if(b-a>R.uMax)R.uMax=b-a;
  if(o.r&&i%o.r===0){const a=performance.now();try{__X.render(dt)}catch(err){R.err.push('render: '+(err.stack||err).slice(0,500));for(let k=0;k<24;k++)__X.ctx.restore();if(R.err.length>4)break}const c=performance.now()-a;R.rMs+=c;R.rN++;if(c>R.rMax)R.rMax=c;if(R.rN%10===0)await new Promise(r=>setTimeout(r,0))}
  else if(i%240===0)await new Promise(r=>setTimeout(r,0));
  if(i%30===0){const B=__chk();for(const x of B)if(R.bad.length<8&&!R.bad.includes(x))R.bad.push(x);
   const PT=__PT?__PT().length:0;R.pr=Math.max(R.pr,__PR.length);R.fx=Math.max(R.fx,G.fx.length);R.en=Math.max(R.en,L.length);R.pt=Math.max(R.pt,PT);
   const sig=G.zi+'|'+G.wave+'|'+L.length+'|'+Math.round(L.reduce((s,q)=>s+q.hp,0));if(sig===lastSig){stuck+=.5}else{stuck=0;lastSig=sig}
   if(stuck>25){R.err.push('MACET zi='+G.zi+' wave='+G.wave+' lock='+G.lock+' p='+Math.round(p.x)+','+Math.round(p.y)+' '+p.state+' en='+L.map(q=>q.type+':'+Math.round(q.x)+','+Math.round(q.y)+':'+q.state+':'+Math.round(q.hp)+(q.D?'/'+q.D.st:'')).join(' ')+' spq='+(G.spq||[]).length+' reinf='+!!G.reinf+' waveT='+G.waveT.toFixed(1));break}}
  t+=dt}
 for(const k of['KeyA','KeyD','KeyS'])__K[k]=0;for(const k in IN)IN[k]=0;
 R.t=Math.round(t);R.mode=G.mode;R.won=G.won;R.wave=G.wave;R.zi=G.zi;R.zones=G.zones.length;R.u=+(R.uMs/Math.max(1,t/dt)).toFixed(3);R.rA=+(R.rMs/Math.max(1,R.rN)).toFixed(1);R.uMax=+R.uMax.toFixed(1);R.rMax=Math.round(R.rMax);delete R.uMs;delete R.rMs;return R};
