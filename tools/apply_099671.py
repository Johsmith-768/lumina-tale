import re,json,subprocess,sys
P='/home/claude/src/proj/';f=P+'src/js/39_start_news.js';t=open(f,encoding='utf8').read();assert "VER='0.99670'" in t;t=t.replace("VER='0.99670'","VER='0.99671'");m=re.search(r'NEWSN=(\d+)',t);t=t.replace(m[0],f'NEWSN={int(m[1])+1}',1)
i=t.index('const NEWS=[');j=t.index('];',i);n='🚩 เจอคนทำผิดในเกม แตะตัวเขาแล้วกดแจ้งผู้เล่นนี้ได้เลย เขาจะไม่รู้ว่าใครแจ้ง'
open(f,'w',encoding='utf8').write(t[:j]+f",'{n}'"+t[j:])
p=P+'i18n/en.json';E=json.load(open(p,encoding='utf8'));E[n[2:].strip()]='Somebody breaks the rules? Tap them and choose Report this player. They will not know who told';json.dump(E,open(p,'w',encoding='utf8'),ensure_ascii=False,indent=1)
subprocess.run([sys.executable,P+'tools/build.py'],check=True)
