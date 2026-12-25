import sys
sys.path.insert(0,'tools')
from srcpatch import rep,done
# presence flag, save, load
rep("vd:me.vd?vdOut():null,vq:","lg:tlOn()?1:0,vd:me.vd?vdOut():null,vq:")
rep("nyc:me.nyc||null,xpbU:","nyc:me.nyc||null,tpn:me.tpn&&me.tpn.length?tpnSan(me.tpn):undefined,xpbU:")
# trade
rep("if(susOf(others.get(k))){toast('ผู้เล่นนี้ถูกตรวจพบความผิดปกติ แลกของไม่ได้');return}","if(susOf(others.get(k))){toast('ผู้เล่นนี้ถูกตรวจพบความผิดปกติ แลกของไม่ได้');return}{const w=tlWhy(0,0),o=others.get(k);if(w){toast(w);return}if(o&&!(o.p.lv>=TRLV)){toast(`อีกฝ่ายยังไม่ถึง Lv ${TRLV} แลกของไม่ได้`);return}if(o&&!tlSame(o.p)){toast(tlOldT);return}}")
rep("TR={peer:k,k:uid(),s:'req'","TR={peer:k,k:'t'+Date.now().toString(36)+uid().slice(0,8),sd:'a',s:'req'")
rep("if(d.tracc){if(!others.get(d.tracc)){closeDlg();return true}TR={peer:d.tracc,k:d.trk,","if(d.tracc){const o=others.get(d.tracc),w=o?tlWhy(0,0)||(tlSame(o.p)?'':tlOldT):'';if(!o||w){if(w){toast(w);TR={peer:d.tracc,k:d.trk,s:'no',offer:[],z:0,t0:now(),end:now()+1500}}closeDlg();return true}TR={peer:d.tracc,k:d.trk,sd:'b',")
import re
s=open('src/js/31_dialogs_quests_trade.js').read();assert s.count("esc(String(q.k).slice(0,12))")==2
s=s.replace("esc(String(q.k).slice(0,12))","esc(String(q.k).slice(0,24))");open("src/js/31_dialogs_quests_trade.js","w").write(s) # was lost: rep() holds the file in memory, fixed by hand
rep("if(d.trok){const o=others.get(TR.peer),pt=o&&o.p.tr;if(!pt)return true;","if(d.trok){const o=others.get(TR.peer),pt=o&&o.p.tr;if(!pt)return true;{const w=tlWhy(TR.z|0,pt.z|0);if(w){toast(w);return true}}")
rep("delItem(x,o.q)}me.z-=TR.z;TR.s='cm';","delItem(x,o.q)}me.z-=TR.z;tlOn()||tlCount(TR.z|0,(((others.get(TR.peer)||{p:{}}).p.tr||{}).z)|0);TR.s='cm';if(tlOn())tlTrade();")
rep("function trCm(t){","function trCm(t){if(TR.P){const o=others.get(TR.peer),q=o&&o.p.tr;if(q&&q.k===TR.k&&q.s==='cancel'){TR.P.abort=1;TR.P.why='อีกฝ่ายยกเลิกก่อนส่งของ คืนของให้แล้ว'}return}")
s=open('src/js/31_dialogs_quests_trade.js').read();i=s.index("function trRecv(pt){");j=s.index(" me.z+=cl(pt.z|0,0,1e9);",i)
rep(s[i:j],"function trRecv(pt){tlGive(pt.o);\n")
rep("const inc=(pt.o||[]).reduce(","const bare=(TR.offer.length||(TR.z|0))&&!(pt.o||[]).length&&!(pt.z|0)&&TR.s!=='open';const inc=(pt.o||[]).reduce(")
rep(":'รออีกฝ่ายกดตกลง…'}</small>`}${TR.s==='cm'",":'รออีกฝ่ายกดตกลง…'}</small>`}${TR.s==='cm'")
rep("${ico(x)}</button>`).join('')}</div>`:''}`,\n f:`<div class=\"kgo2\">${op?","${ico(x)}</button>`).join('')}</div>`:''}${bare?'<div class=\"alert\">⚠️ อีกฝ่ายยังไม่ได้ให้อะไรตอบแทน</div>':''}${tlNote()}`,\n f:`<div class=\"kgo2\">${op?")
# shops
rep("function vendBuy(k,u,n){if(me.gm){toast('ตัว GM ซื้อของผู้เล่นไม่ได้');return}const o=others.get(k);if(!o||!o.p.vd){toast('ร้านนี้ปิดแล้ว');return}","function vendBuy(k,u,n){if(me.gm){toast('ตัว GM ซื้อของผู้เล่นไม่ได้');return}const o=others.get(k);if(!o||!o.p.vd){toast('ร้านนี้ปิดแล้ว');return}if(!tlSame(o.p)){toast(tlOldT);return}")
rep(" me.z-=tot;const s=++vqS;VP[s]={k,p6:k.slice(0,6),u,q,tot,id:a[1],t0:now()};"," {const w=tlWhy(tot,0);if(w){vendUI(k,w);return}}if(tlOn()){if(Object.keys(TL.vs).length>3){vendUI(k,'รอรายการก่อนหน้าให้เสร็จก่อน');return}tlBuy(k,o,a,q,tot);return}\n me.z-=tot;const s=++vqS;VP[s]={k,p6:k.slice(0,6),u,q,tot,id:a[1],t0:now(),sig:JSON.stringify([a[1],q,a[3]|0,(Array.isArray(a[4])?a[4]:[]).slice(0,4),a[5]?1:0])};")
rep("const[sq,,u,q,tot]=r;let ok=0,ans=null;","const[sq,,u,q,tot]=r;if(tlOn()){if(pr.gm||susOf(o))vPush(VA,[sq,p6,0]);else tlSell(p6,o,pr,r);continue}let ok=0,ans=null;")
rep("(stackable(x.id)||q===1)){ok=1;ans=","(stackable(x.id)||q===1)&&!tlWhy(0,tot)){ok=1;tlCount(0,tot);ans=")
rep("const P=VP[a[0]];if(!P||P.p6!==p6)continue;delete VP[a[0]];\n   if(a[2]===1&&IT[a[3]]){","const T0=TL.vs[a[0]];if(T0&&T0.p6===p6&&a[2]!==1){T0.abort=1;T0.why='ของอาจขายไปแล้ว'}const P=VP[a[0]];if(!P||P.p6!==p6)continue;delete VP[a[0]];\n   if(a[2]===1&&IT[a[3]]&&!vaFit(a,P)){me.z+=P.tot;toast('⚠️ ร้านส่งของไม่ตรงกับที่ซื้อ ไม่รับของ คืนเงินแล้ว');logAdd(`<span class=\"no\">${esc(clip(pr.n,14))} ส่งของไม่ตรงกับที่ขาย ไม่รับของ คืนเงินแล้ว</span>`);susMark(peer,o,pr,['ร้านส่งของไม่ตรง']);renderBar();save(true);if(dlgKind==='vendbuy'&&dlgVend===P.k)vendUI(P.k,'ร้านส่งของไม่ตรง · คืนเงินแล้ว');continue}\n   if(a[2]===1&&IT[a[3]]){tlCount(P.tot,0);")
rep("pr:cl(Math.floor(+VS.s[u].pr||0),1,99999999)})}","pr:cl(Math.floor(+VS.s[u].pr||0),1,TRCAP)})}\n {const w=tlWhy(0,0);if(w){vendSetupUI(w);return}}")
rep('min="1" max="99999999" value="${e.pr}"','min="1" max="${TRCAP}" value="${e.pr}"')
rep("E.pr=cl(Math.floor(+t.value)||1,1,99999999)","E.pr=cl(Math.floor(+t.value)||1,1,TRCAP)")
rep("แตะของที่เลือกไว้เพื่อแก้จำนวนกับราคา':'แตะของด้านบน แล้วตั้งจำนวนกับราคาตรงนี้'}</small>`)+","แตะของที่เลือกไว้เพื่อแก้จำนวนกับราคา':'แตะของด้านบน แล้วตั้งจำนวนกับราคาตรงนี้'}</small>`)+tlNote()+")
# owner tabs, server bans
rep("function gmUI2(msg){if(!cloud.gm)return;if(gmTab==='mod'){modUI();return}","function gmUI2(msg){if(!cloud.gm)return;if(gmTab==='mod'){modUI();return}if(gmTab==='log'){ledgUI(msg);return}if(gmTab==='grow'){growUI(msg);return}")
rep("['mod','🛡️ แบน']];return`","['mod','🛡️ แบน'],['log','📒 ซื้อขาย'],['grow','📈 การโต']];return`")
rep("banApply()},()=>{})}catch(e){}}","BAN.rdy=1;bnT=0;banApply()},()=>{})}catch(e){}}")
rep("try{await cloud.db.doc('bans/list').set({ids,n,t:Date.now()});","try{await cloud.db.doc('bans/list').set({ids,n,t:Date.now()});bnT=0;")
rep("set(JSON.parse(JSON.stringify(v)));GMS=gmClean(v);","set(JSON.parse(JSON.stringify(v)));GMS=gmClean(v);bnT=0;")
rep("(แบนตามบัญชี Claude สร้างตัวใหม่ก็ไม่หลุด)","(แบนตามบัญชี สร้างตัวใหม่ก็ไม่หลุด)${tlOn()?' · 🛡️ เซิร์ฟเวอร์กันบัญชีที่ถูกแบนให้ด้วย':''}")
rep("await Promise.race([guWipe(),late(20000,'net')]);","await Promise.race([guWipe(),late(20000,'net')]);await Promise.race([tlWipe(),late(15000,'net')]);")
# news
rep("VER='0.9.9917',NEWSD='25 ธ.ค.',NEWSN=180;","VER='0.9.9918',NEWSD='25 ธ.ค.',NEWSN=182;")
rep("เห็นใต้ชื่อทุกคนในกิลด์'];","เห็นใต้ชื่อทุกคนในกิลด์','🔒 แลกของและร้านผู้เล่นปลอดภัยขึ้น ได้ของตรงตามที่ตกลงเสมอ เน็ตหลุดกลางทางของก็ไม่หาย','📒 แลกหรือซื้อขายกับผู้เล่นได้ตั้งแต่ Lv 20 จ่ายและรับเงินได้อย่างละไม่เกิน 5,000,000 z ใน 24 ชั่วโมง'];")
done()
