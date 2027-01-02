import re,json,subprocess,sys
P='/home/claude/src/proj/';S=P+'src/js/'
def ed(f,L,d=S):
    t=open(d+f,encoding='utf8',newline='').read()
    for a,b in L:assert t.count(a)==1,(f,t.count(a),a[:80]);t=t.replace(a,b)
    open(d+f,'w',encoding='utf8',newline='').write(t)
open(S+'38zzi2_combo_sound.js','w',encoding='utf8').write(open('/tmp/zi2.js',encoding='utf8').read())
ed('order.txt',[('js/38zzi_fight_sound.js\n','js/38zzi_fight_sound.js\njs/38zzi2_combo_sound.js\n')],P+'src/')
ed('38zzi_fight_sound.js',[("if(a&&a.fo)AU.fo=1","if(a&&a.fo)AU.fo=+a.fo===2?2:1"),("fsOn=()=>!!FS.buf&&!AU.fo;","fsOn=()=>!!FS.buf&&AU.fo!==1;"),("FS.bad>2||AU.fo||AU.mute","FS.bad>2||AU.fo===1||AU.mute"),
("if(FS.v.length>=(v>.8?16:10))return true","if(FS.v.length>=(AU.fo?v>.8?16:10:v>.8?22:16))return true"),
("r=(rt||1)*(.96+Math.random()*.08)","r=(rt||1)*(FC.ex?1:.96+Math.random()*.08)/* a note keeps its pitch (38zzi2) */"),
("s.buffer=FS.buf;s.playbackRate","s.buffer=n[0]==='2'?FC.b:FS.buf;s.playbackRate"),("s.start(t,FS.z+a+s0","s.start(t,(n[0]==='2'?FC.z:FS.z)+a+s0"),
("AU.fo=b.dataset.fsn==='c'?1:0;FS.bad=0;auSave();soundUI();if(me)setTimeout(()=>fxSound('sw',me.x,me.y,me.x+30,me.y,1,1,null),fsOn()||AU.fo?60:2600)","AU.fo={c:1,m:2}[b.dataset.fsn]||0;FS.bad=FC.bad=0;auSave();soundUI();const w=AU.fo;if(me)for(let i=0;i<(w===1?1:5);i++)setTimeout(()=>{if(me&&AU.fo===w)fxSound('sw',me.x,me.y,me.x+30,me.y,1,i===4||w===1?1:0,null)},(w===1||fsOn()&&(w||FC.b)?60:2800)+i*330)")])
ed('38zc_windows2.js',[("wOp('fsn',[['n','แบบใหม่'],['c','แบบคลาสสิก']],AU.fo?'c':'n','เสียงต่อสู้','แบบใหม่: อาวุธ มอน และธาตุมีเสียงของตัวเอง')","wOp('fsn',[['n','คอมโบ'],['m','เรียบ'],['c','คลาสสิก']],AU.fo===1?'c':AU.fo?'m':'n','เสียงต่อสู้','คอมโบ: ตีติดกันเสียงยิ่งไล่สูง ล้มมอนมีเสียงรางวัล · เรียบ: มีแค่เสียงอาวุธกับมอน')")])
f='39_start_news.js';t=open(S+f,encoding='utf8').read();assert "VER='0.99678'" in t;t=t.replace("VER='0.99678'","VER='0.99679'");m=re.search(r'NEWSN=(\d+)',t);t=t.replace(m[0],f'NEWSN={int(m[1])+1}',1)
i=t.index('const NEWS=[');j=t.index('];',i);N='เสียงต่อสู้แบบคอมโบ ตีติดกันเสียงยิ่งไล่สูงเข้ากับเพลงของแมพ ล้มมอนมีเสียงรางวัล เปลี่ยนเป็นแบบเรียบหรือคลาสสิกได้ในตั้งค่าเสียง'
open(S+f,'w',encoding='utf8').write(t[:j]+f",'🔊 {N}'"+t[j:])
p=P+'i18n/en.json';E=json.load(open(p,encoding='utf8'))
for k,v in {N:'Fight sounds in combo style: blows in a row climb a scale that fits the music of the map, and a fallen monster gives a reward sound. Plain and classic styles are in the sound settings','คอมโบ':'Combo','เรียบ':'Plain','คลาสสิก':'Classic','คอมโบ: ตีติดกันเสียงยิ่งไล่สูง ล้มมอนมีเสียงรางวัล · เรียบ: มีแค่เสียงอาวุธกับมอน':'Combo: blows in a row climb higher, a fallen monster gives a reward sound · Plain: only weapons and monsters'}.items():
    if k in E and E[k]!=v:print('kept',k,E[k])
    E.setdefault(k,v)
json.dump(E,open(p,'w',encoding='utf8'),ensure_ascii=False,indent=1)
subprocess.run([sys.executable,P+'tools/build.py'],check=True)
