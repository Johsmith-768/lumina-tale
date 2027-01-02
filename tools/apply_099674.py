import re,json,subprocess,sys
P='/home/claude/src/proj/';S=P+'src/js/'
def ed(f,L):
    t=open(S+f,encoding='utf8',newline='').read()
    for a,b in L:assert t.count(a)==1,(f,t.count(a),a[:90]);t=t.replace(a,b)
    open(S+f,'w',encoding='utf8',newline='').write(t)
ed('38zzl_ahead.js',[("J.i=i;if(i<n)return null;const tc=trimCv(J.c);","J.i=i;if(i<n)return null;if(J.nt){J.ops=null;return J.o={c:J.c}}/* keeps its box (38zzv) */const tc=trimCv(J.c);")])
ed('38zzn_pose_jobs.js',[("pjRun(a+(a-PF.f0>11?2:4))","pjRun(a+(a-PF.f0>11?2:arCalm()?2.5:4))")])
ed('38zzm_town_ahead.js',[('const tnLeft=','let tnLeft=')])
ed('38zzo_village.js',[("document.hidden||ENT.on||me.mv||GRDN<=2||now()-mapT0<2500||me.atkA&&now()-me.atkA<1500)return;if(MAP.id!=='field'&&!(MAP.portals","document.hidden||!window.__noarr/* 38zzv makes them in steps */||ENT.on||me.mv||GRDN<=2||now()-mapT0<2500||me.atkA&&now()-me.atkA<1500)return;if(MAP.id!=='field'&&!(MAP.portals")])
o=open(P+'src/order.txt').read();open(P+'src/order.txt','w').write(o.replace('js/38zzu_gmround2.js\n','js/38zzu_gmround2.js\njs/38zzv_arrive.js\n'))
f='39_start_news.js';t=open(S+f,encoding='utf8').read();assert "VER='0.99673'" in t;t=t.replace("VER='0.99673'","VER='0.99674'");m=re.search(r'NEWSN=(\d+)',t);t=t.replace(m[0],f'NEWSN={int(m[1])+1}',1)
i=t.index('const NEWS=[');j=t.index('];',i);n='🏘️ เข้าหมู่บ้านลูมินาแล้วลื่นตั้งแต่วินาทีแรก'
open(S+f,'w',encoding='utf8').write(t[:j]+f",'{n}'"+t[j:])
p=P+'i18n/en.json';E=json.load(open(p,encoding='utf8'));E[n[2:].strip()]='Entering Lumina village runs smoothly from the first second';E['🏘️ เข้าหมู่บ้านลูมินาแล้วลื่นตั้งแต่วินาทีแรก'.replace('🏘️','').strip()]='Entering Lumina village runs smoothly from the first second';json.dump(E,open(p,'w',encoding='utf8'),ensure_ascii=False,indent=1)
subprocess.run([sys.executable,P+'tools/build.py'],check=True)
