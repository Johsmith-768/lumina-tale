import re,json,subprocess,sys
P='/home/claude/src/proj/';S=P+'src/js/'
def ed(f,L,d=S):
    t=open(d+f,encoding='utf8',newline='').read()
    for a,b in L:assert t.count(a)==1,(f,t.count(a),a[:80]);t=t.replace(a,b)
    open(d+f,'w',encoding='utf8',newline='').write(t)
open(S+'38zzy_window_bar.js','w',encoding='utf8').write(open('/tmp/zzy.js',encoding='utf8').read())
ed('order.txt',[('js/38zzx_toast.js\n','js/38zzx_toast.js\njs/38zzy_window_bar.js\n')],P+'src/')
ed('10_combat.js',[("me.npc=null;openNpc(n)}else","me.npc=null;DG.o=performance.now();openNpc(n)}else")])
ed('35f_first_steps.js',[("querySelectorAll('#dlg [data-mex]","querySelectorAll('#dlg .dbx,#dlg [data-mex]")])
f='39_start_news.js';t=open(S+f,encoding='utf8').read();assert "VER='0.99679'" in t;t=t.replace("VER='0.99679'","VER='0.99680'");m=re.search(r'NEWSN=(\d+)',t);t=t.replace(m[0],f'NEWSN={int(m[1])+2}',1)
N=['หน้าต่างยาวๆ มีแถบชื่อกับปุ่มปิดติดอยู่ด้านบน เลื่อนลงแล้วไม่หาย','แตะลูมิแล้วไม่กระโดดไปหน้าแต้มเองอีก แตะซ้ำเร็วๆ ก็ไม่ไปโดนปุ่มในหน้าต่าง']
i=t.index('const NEWS=[');j=t.index('];',i);open(S+f,'w',encoding='utf8').write(t[:j]+f",'🪟 {N[0]}','👆 {N[1]}'"+t[j:])
p=P+'i18n/en.json';E=json.load(open(p,encoding='utf8'));E[N[0]]='Long windows keep their name and close button at the top while you scroll';E[N[1]]='A tap on Lumi no longer jumps to her points page: a quick second tap does not press what has just opened';json.dump(E,open(p,'w',encoding='utf8'),ensure_ascii=False,indent=1)
subprocess.run([sys.executable,P+'tools/build.py'],check=True)
