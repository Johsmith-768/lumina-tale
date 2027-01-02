import re,json,subprocess,sys
P='/home/claude/src/proj/';S=P+'src/js/'
open(S+'38zzx_toast.js','w',encoding='utf8').write(open('/tmp/38zzx.js',encoding='utf8').read())
o=open(P+'src/order.txt').read()
if '38zzx' not in o:open(P+'src/order.txt','w').write(o.replace('js/38zzw_forest.js\n','js/38zzw_forest.js\njs/38zzx_toast.js\n'))
f='39_start_news.js';t=open(S+f,encoding='utf8').read()
if "VER='0.99676'" in t:
    t=t.replace("VER='0.99676'","VER='0.99677'");m=re.search(r'NEWSN=(\d+)',t);t=t.replace(m[0],f'NEWSN={int(m[1])+1}',1)
    i=t.index('const NEWS=[');j=t.index('];',i);n='ข้อความเด้งแบบใหม่ ขึ้นพร้อมกันได้ 3 ข้อความ แยกสีตามเรื่อง'
    open(S+f,'w',encoding='utf8').write(t[:j]+f",'💬 {n}'"+t[j:])
    p=P+'i18n/en.json';E=json.load(open(p,encoding='utf8'));E[n]='New look for small messages: up to 3 at once, coloured by what they say';json.dump(E,open(p,'w',encoding='utf8'),ensure_ascii=False,indent=1)
subprocess.run([sys.executable,P+'tools/build.py'],check=True)
