import sys;sys.path.insert(0,'/home/claude/audit/t')
from glib import *
g=G(save={**FULL,'own':{h:1 for h in HER},'lvl':{h:20 for h in HER},'stars':[3]*110});g.js('window.__noloop=1');J=g.js
bad=0
def T(n,c,x=''):
    global bad
    bad+=not c;print('ok ' if c else '!! ',n,'' if c else x)
r=J('''()=>{const o=[];for(const h of ['taro','yuki','hana','kage','hayate','kohaku','kasumi','ren','aria','daiki','rai','gin','kagami']){__save().sel=h;for(let t=0;t<4;t++){__duel(t,'oni',true);const e=__EN.find(x=>x.duel),D=e.D,T=__G.duel.T,B=__G.duel.B;o.push([h,t,__ev('!!nrk()'),+(D.dmf/(T.dm*(B.dm||1)*(1+(T.lv-1)*.045))).toFixed(3),__ev('nrC()'),__ev('nrH()')])}}return o}''')
T('hanya aktif di Neraka untuk tujuh ninja',all(x[2]==(x[1]==3 and x[0] in('taro','yuki','hana','kage','hayate','kohaku','kasumi')) for x in r),r)
T('kerusakan bos di tingkat lain tidak berubah',all(x[3]==1 for x in r if x[1]<3 or x[0] in('ren','aria','daiki','rai','gin','kagami')),r);print([x for x in r if x[1]==3])
r=J('''()=>{const o=[];for(const i of [59,69,99]){__save().sel=i===69?'kohaku':'hayate';__start(i,false);{const G=__G,p=__pl(),z=G.zones[G.zones.length-1];G.zi=G.zones.length-1;G.lock=true;p.x=z.x+330;G.cam=p.x-420;G.wave=1;__ev('{const q=sdX('+i+');storyDuel(q.bid,q.T)}')}for(let k=0;k<30;k++)__update(1/60);const e=__EN.find(x=>x.duel);o.push([i+1,!!e,__ev('!!nrk()'),e?+(e.D.dmf/(__G.duel.T.dm*(__G.duel.B.dm||1)*(1+(__G.duel.T.lv-1)*.045))).toFixed(3):0])}return o}''');T('duel cerita tidak kena',all(x[1] and not x[2] and x[3]==1 for x in r),r);print(r)
r=J('''()=>{const o={};for(const [h,t] of [['hayate',2],['hayate',3],['ren',3]]){__save().sel=h;__duel(t,'oni',true);for(let k=0;k<200;k++)__update(1/60);const p=__pl();p.ki=0;__ev('G.ultOn=1');for(let k=0;k<20;k++)__ev('addCombo()');const a=p.ki;p.ki=0;__ev('G.ultOn=0');for(let k=0;k<20;k++)__ev('addCombo()');o[h+t]=[Math.round(a),Math.round(p.ki)]}return o}''');T('isi ULT',r=={'hayate2':[36,36],'hayate3':[0,36],'ren3':[36,36]},r)
r=J('''()=>{const o={};for(const t of [2,3]){__save().sel='hana';__duel(t,'oni',true);for(let k=0;k<200;k++)__update(1/60);const p=__pl();p.hp=p.maxhp*.3;const h=p.hp;p.state='idle';__ev('startUlt()');for(let k=0;k<110;k++){p.inv=9;__update(1/60)}o[t]=+((p.hp-h)/p.maxhp).toFixed(3)}return o}''');T('pemulihan ULT Hana 25% -> 11%',abs(r['2']-.25)<.02 and abs(r['3']-.1125)<.02,r)
J('__start(5,false)');T('level biasa: tidak aktif',not J("__ev('!!nrk()')"))
print('GAGAL',bad,g.E[:3],J('__errs.slice(0,3)'));g.end()
