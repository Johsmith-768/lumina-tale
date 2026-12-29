python3 - "$1" <<'P'
import re,sys
s=open(sys.argv[1]).read();b=max(re.findall(r'<script[^>]*>(.*?)</script>',s,re.S),key=len);open('/tmp/x.js','w').write(b)
P
node --check /tmp/x.js 2>&1 | grep -E "Error|x.js:" | cut -c1-200; L=$(node --check /tmp/x.js 2>&1 | grep -o "x.js:[0-9]*" | head -1 | cut -d: -f2); [ -n "$L" ] && node --check /tmp/x.js 2>&1 | sed -n 3p | awk '{print index($0,"^")}' | while read c; do sed -n ${L}p /tmp/x.js | cut -c$((c>60?c-60:1))-$((c+60)); done
