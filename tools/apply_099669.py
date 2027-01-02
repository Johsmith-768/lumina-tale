import re,json,subprocess,sys
P='/home/claude/src/proj/';S=P+'src/js/'
def ed(f,L,d=S):
    t=open(d+f,encoding='utf8',newline='').read()
    for a,b in L:assert t.count(a)==1,(f,t.count(a),a[:80]);t=t.replace(a,b)
    open(d+f,'w',encoding='utf8',newline='').write(t)
def cut(f,a,b,new=''):
    t=open(S+f,encoding='utf8',newline='').read();assert t.count(a)==1,(f,a,t.count(a));i=t.index(a);j=t.index(b,i);open(S+f,'w',encoding='utf8',newline='').write(t[:i]+new+t[j:])
# the old pages go, the new file draws them (38zzt_gmrooms.js)
cut('06_gm_bots.js','function gmUI(msg)','function gmAct(a)','let gmUI=()=>{};/* the page: 38zzt_gmrooms.js */\n')
cut('21_tower_daily_gm.js','function gmUI2(msg)','async function gmClick(d)','let gmUI2=()=>{};/* the pages: 38zzt_gmrooms.js */\n')
cut('21_tower_daily_gm.js','function gmTabsH()','function gmPB(by)')
cut('38_anticheat_shop.js','function modUI()',"let banArm=''",'let modUI=()=>{};\n')
ed('06_gm_bots.js',[
("me.lv=cl(+$('#gmLv').value|0,1,maxLv(me));","const v0={gmLv:+gmv('gmLv')|0,gmJl:+gmv('gmJl')|0};P=v0;me.lv=cl(v0.gmLv,1,maxLv(me));"),
("me.jlv=cl(+$('#gmJl').value|0,1,jmax(me.c))","me.jlv=cl(v0.gmJl,1,jmax(me.c))"),
("const D0=der(me);let msg='';","const D0=der(me);let msg='',P=null;"),
("else if(a==='st'){","else if(a==='rdy')msg=gxReady();\n else if(a==='st'){"),
("{const id=$('#gmIt').value,q=cl(+$('#gmQ').value|0,1,999);if(IT[id]){addItem(id,q);renderBar();msg=`เสก ${IT[id].n} x${q} แล้ว`}}","{const id=gmv('gmIt'),q=cl(+gmv('gmQ')|0,1,999);if(IT[id]){const e=gfIt([id,q,+gmv('gmR')|0]);P={gmIt:id,gmQ:q,gmR:e[2]|0};gfGive([e]);renderBar();msg=`เสก ${gfN(e)} แล้ว`}}"),
("const t=cl(+$('#gmMb').value|0,0,MT.length-1),q=cl(+$('#gmMq').value|0,1,20),B=MT[t].boss;","const t=cl(+gmv('gmMb')|0,0,MT.length-1),q=cl(+gmv('gmMq')|0,1,20),B=MT[t].boss;P={gmMb:t,gmMq:q};"),
("ahWarn();AH.t=now()+3000;","ahWarn();AH.t=now()+3000;gxLlog({k:'a',a});"),
("me._eb=null;fixHp();hudT=0;save(true);gmUI(msg)}","if(!/^(ต้อง|ออกนอก|กำลังล่า)/.test(msg))gxLlog({k:'a',a,...(P?{v:P}:{})});me._eb=null;fixHp();hudT=0;save(true);gmUI(msg)}"),
])
ed('21_tower_daily_gm.js',[("gmTab='say'","gmTab='home'"),
("async function gmPut(patch){if(!cloud.gm||!cloud.db)return false;","async function gmPut(patch){if(!cloud.gm||!cloud.db)return false;const o0=GMS;"),
("GMS=gmClean(v);bnT=0;gmApply();return true}","GMS=gmClean(v);bnT=0;try{gxPutLog(o0,patch)}catch(e){}gmApply();return true}"),
("async function gmClick(d){if(!cloud.gm)return false;","async function gmClick(d){if(!cloud.gm)return false;if(gxAsk(d))return true;"),
("if(BOSS){bossAt=now()-1;gmUI2(","if(BOSS){bossAt=now()-1;gxOlog('spw',{k:'b',mp:MAP.id});gmUI2("),
("{XBA=now()-1;gmUI2(","{XBA=now()-1;gxOlog('spw',{k:'x',mp:MAP.id});gmUI2("),
("uniqMake(m);closeDlg();return true}","uniqMake(m);gxOlog('spw',{k:'u',mp:MAP.id});closeDlg();return true}"),
("if(d.gmgi){me.gi=!me.gi;","if(d.gmgi){me.gi=!me.gi;gxOlog('gi',{v:me.gi?1:0});"),
("n=P?P.n:(GMS.sanc[by]?GMS.sanc[by].n:'?')","n=P?P.n:GMS.sanc[by]?GMS.sanc[by].n:d.bn||'?'"),
("const D={mute:[30,'mute'],","const D={mute:[30,'mute'],mute1:[1440,'mute'],"),
])
t=open(S+'21_tower_daily_gm.js',encoding='utf8').read();t=re.sub(r"if\(gmTab==='mod'\)modUI\(\);else gmUI2\(\)","gmUI2()",t);open(S+'21_tower_daily_gm.js','w',encoding='utf8').write(t)
ed('26c_gm_return.js',[("gfGive(it);me.z+=GF.z;","gfGive(it);me.z+=GF.z;gxOlog('self',{it,z:GF.z});")])
ed('38_anticheat_shop.js',[("bnT=0;toast(on?`แบน","bnT=0;if(on){BAN.set(by,n[by]);gxOlog('ban',{by,n:n[by]})}else{BAN.delete(by);gxOut(e=>e.k==='ban'&&e.p.by===by)}toast(on?`แบน"),("${CF.val?`<button class=\"hold\"","${CF.val||CF.hold?`<button class=\"hold\"")])
ed('38zl_ledger.js',[("+gmTabsH();\n if(!tlOn())h+='<p class=\"note\">ยังไม่เปิดใช้ ต้องวางกฎ Firebase ชุดใหม่ก่อน และเปิดเกมจากเว็บ GitHub</p>';\n else if(!TL.rows)",";\n if(!tlOn())h+='<p class=\"note\">ยังไม่เปิดใช้ ต้องวางกฎ Firebase ชุดใหม่ก่อน และเปิดเกมจากเว็บ GitHub</p>';\n else if(!TL.rows)"),("+gmTabsH();\n if(!tlOn())h+='<p class=\"note\">ยังไม่เปิดใช้ ต้องวางกฎ Firebase ชุดใหม่ก่อน และเปิดเกมจากเว็บ GitHub</p>';\n else if(!TL.gr)",";\n if(!tlOn())h+='<p class=\"note\">ยังไม่เปิดใช้ ต้องวางกฎ Firebase ชุดใหม่ก่อน และเปิดเกมจากเว็บ GitHub</p>';\n else if(!TL.gr)")])
t=open(S+'38zl_ledger.js',encoding='utf8').read();a="openDlg('🛠️ เครื่องมือเจ้าของเกม',h,null,'gmt')";assert t.count(a)==2;t=t.replace(a,'gxOwn(h)').replace("(msg?`<p class=\"gold\">${esc(msg)}</p>`:'')","(msg?`<p class=\"gwy\">${esc(msg)}</p>`:'')");open(S+'38zl_ledger.js','w',encoding='utf8').write(t)
# clicks: the lab actions live in gmLab(); a ban from the owner's room asks for the reason first
cut('31_dialogs_quests_trade.js'," else if(d.gmt){"," else if(d.gma)gmAct(d.gma);"," else if(d.gmt||d.gmdx||d.gmb||d.gmbm||d.gmbx||d.gmc||d.gmw)gmLab(d);\n")
GMN="ตัว GM แลกของกับผู้เล่นไม่ได้"
ed('31_dialogs_quests_trade.js',[(" else if(d.ban){"," else if(d.ban&&dlgKind==='gmt'){gxPun(d.ban,d.bn,'perm')}\n else if(d.ban){"),
("banSet(d.ban,d.bn,true).then(()=>{if(dlgKind==='mod')modUI();else closeDlg()})","banSet(d.ban,d.bn,true).then(()=>closeDlg())"),
("banSet(d.unban,'',false).then(()=>{if(dlgKind==='mod')modUI()})","banSet(d.unban,'',false).then(()=>{if(dlgKind==='gmt')gmUI2()})"),
# things made in the lab must not reach real players: no direct trade with a GM character, from either side
("function requestTrade(k){","/* v0.99669 a GM character can make things, so it never trades with players; gifts go by letter, where they are written down */\nconst trGm=o=>!!(me&&me.gm||o&&o.p&&o.p.gm)&&'"+GMN+"';\nfunction requestTrade(k){if(trGm(others.get(k))){toast(trGm(others.get(k)));return}"),
("w=o?tlWhy(0,0)||(tlSame(o.p)?'':tlOldT):'';","w=o?trGm(o)||tlWhy(0,0)||(tlSame(o.p)?'':tlOldT):'';")])
ed('38zo_guild2.js',[("async function gsPut(){","async function gsPut(){if(me.gm)return'ตัว GM ใช้คลังกิลด์ไม่ได้';"),("async function gsGet(){","async function gsGet(){if(me.gm)return'ตัว GM ใช้คลังกิลด์ไม่ได้';")])
ed('35_templar.js',[("addItem('mshard',200);toast(","addItem('mshard',200);gxLlog({k:'ms'});toast(")])
o=open(P+'src/order.txt').read();assert 'gmrooms' not in o;open(P+'src/order.txt','w').write(o.replace('js/38zzs_breadmenu.js\n','js/38zzs_breadmenu.js\njs/38zzt_gmrooms.js\n'))
f='39_start_news.js';t=open(S+f,encoding='utf8').read();assert "VER='0.99668'" in t;t=t.replace("VER='0.99668'","VER='0.99669'");m=re.search(r'NEWSN=(\d+)',t);t=t.replace(m[0],f'NEWSN={int(m[1])+1}',1)
i=t.index('const NEWS=[');j=t.index('];',i);nw='🛡️ ปรับเครื่องมือผู้ดูแลเกมใหม่ ให้ดูแลและช่วยเหลือผู้เล่นได้เร็วขึ้น'
open(S+f,'w',encoding='utf8').write(t[:j]+f",'{nw}'"+t[j:])
subprocess.run([sys.executable,P+'tools/build.py'],check=True)
