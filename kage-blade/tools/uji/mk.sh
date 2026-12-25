#!/bin/bash
# salinan uji dengan pemantau
rm -rf /tmp/ag && mkdir -p /tmp/ag && ln -s /home/claude/kageblade/assets /tmp/ag/assets
python3 - <<'P'
h=open('/home/claude/kageblade/index.html',encoding='utf8').read();hk=open('/home/claude/audit/t/hook.js').read();bt=open('/home/claude/audit/t/bot.js').read()
i=h.index('<head>')+6;h=h[:i]+'<script>'+hk+'</script>'+h[i:]
a='window.__hs=heroesScr;';assert h.count(a)==1
h=h.replace(a,a+'window.__ev=c=>eval(c);window.__PT=()=>PT;');h=h.replace('</body></html>','<script>'+bt+'</script></body></html>');open('/tmp/ag/index.html','w',encoding='utf8').write(h)
P
