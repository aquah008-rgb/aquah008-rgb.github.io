#!/bin/bash
# salinan uji dari build coba (/tmp/kgdev) ke /tmp/agk
rm -rf /tmp/agk && mkdir -p /tmp/agk && ln -s /tmp/kgdev/assets /tmp/agk/assets
python3 - <<'P'
h=open('/tmp/kgdev/index.html',encoding='utf8').read();hk=open('/home/claude/audit/t/hook.js').read();bt=open('/home/claude/audit/t/bot.js').read()
i=h.index('<head>')+6;h=h[:i]+'<script>'+hk+'</script>'+h[i:]
a='window.__hs=heroesScr;';assert h.count(a)==1
h=h.replace(a,a+'window.__ev=c=>eval(c);window.__PT=()=>PT;');h=h.replace('</body></html>','<script>'+bt+'</script></body></html>');open('/tmp/agk/index.html','w',encoding='utf8').write(h)
P
