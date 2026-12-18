python3 - <<'P'
s=open('/home/claude/kvr-trainer/index.html',encoding='utf-8').read()
a="const GEN={"
i=s.index(a);j=s.index("};",i)+2
s=s[:j]+"window.__t={GEN,next:()=>next(),Q:()=>Q,bs:v=>binoSet(v)};"+s[j:]
open('/home/claude/work/test.html','w',encoding='utf-8').write(s)
P
python3 - <<'P'
import re
s=open('/home/claude/kvr-trainer/index.html',encoding='utf-8').read()
js='\n'.join(re.findall(r'<script>(.*?)</script>',s,re.S))
open('/tmp/c.js','w').write(js)
P
node --check /tmp/c.js && echo SYNTAX OK
