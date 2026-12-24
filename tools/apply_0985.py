import re,os,sys
sys.path.insert(0,'tools')
import srcpatch as sp
from srcpatch import rep,done
L=lambda x,y:"{k:'lamp',x:%d,y:%d,lt:1}"%(x,y)
# town items: fence gap closed, lamps in mirrored pairs, no log seats, flagpole behind the potion shop
rep("||Math.abs(a-226)<9)continue",")continue")
for a,b in (((1540,1470),(1502,1484)),((1660,1470),(1698,1484)),((1716,1720),(1696,1716))): rep(L(*a),L(*b))
rep(L(1464,1560)+','+L(1740,1556)+',','')
rep("{k:'pole',x:1592,y:1392,fg:1}","{k:'pole',x:1460,y:1312,fg:1}")
rep(",{k:'seat',a:-0.3,x:1554,y:1586},{k:'seat',a:0.3,x:1646,y:1586},{k:'seat',a:0,x:1600,y:1644});if(XMA)TP=TP.filter(p=>!(p.k==='seat'&&p.y<1600));",");")
F=sp.F['js/22_scenery.js'];i=F.index(" if(TOWN&&vis(TOWN.x,TOWN.y))Ls.push([XMA?TOWN.y-96");j=F.index("\nfunction tpOver",i)
sp.F['js/22_scenery.js']=F[:i]+" if(TOWN&&XMA&&vis(XTP.x,XTP.y))Ls.push([XTP.y-20,()=>xmTree(XTP.x,XTP.y,t,duskK())])}"+F[j:];sp.CH.add('js/22_scenery.js')
rep("const L=[[TOWN.x,TOWN.y-20,150]];","const L=[[SQS.x,SQS.y-116,170]];")
# christmas
rep("const XTK=.85;","const XTK=.697,XTP={x:1456,y:1590};")
rep("const k=XTK,X=TOWN.x,Y=TOWN.y;","const k=XTK,X=XTP.x,Y=XTP.y;")
rep("k:'santa',x:1700,y:1524","k:'santa',x:1748,y:1532")
# ground: no stone ring
F=sp.F['js/38x_scene_art2.js'];i=F.index("  for(let k=0;k<4;k++){const n=12+k*8,ra=44+k*19;");j=F.index("\n",i)+1
sp.F['js/38x_scene_art2.js']=F[:i]+F[j:];sp.CH.add('js/38x_scene_art2.js')
# statue moves to the middle; old one and its garden go
rep("const SQS={x:1265,y:1265},","const SQS={x:1600,y:1604},")
rep("P:[[SQS.x,SQS.y+18]]","P:[[SQS.x,SQS.y+56]]",2)
rep("||(M.stg&&Math.hypot(x-SQS.x,(y-SQS.y-20)/.5)<125)","")
rep("if(MAP.id==='field'&&typeof stgProps==='function')stgProps(t);","")
rep("tpStTick();","")
rep("Ls.push([SQS.y,()=>drawStatue(t)])","{Ls.push([SQS.y+6,()=>drawStatue(t)]);Ls.push([-1e9+3,()=>npcTag({n:TPST.n,k:'lstat',x:SQS.x,y:SQS.y+24})])}")
F=sp.F['js/35_templar.js'];i=F.index("function tpStTick(");j=F.index("\n",i)+1;F=F[:i]+F[j:]
i=F.index("function drawStatue0(");j=F.index("function sqUI(",i);F=F[:i]+F[j:]
F=F.replace("&&(sqS().c|0)>=3;let tpStN=0;","&&(sqS().c|0)>=3;").replace("const TPST={n:'รูปปั้นลูมินา',k:'tpst'};","const TPST={n:'รูปปั้นลูมินา',k:'tpst',x:SQS.x,y:SQS.y};").replace("at Lumina's statue */","at Lumina's statue (tap it) */")
i=F.index(" const cv=$('#tpEm');if(cv)");j=F.index("\n",i);F=F[:i]+" tpEmDraw()}"+F[j:]
assert 'tpStN' not in F;sp.F['js/35_templar.js']=F;sp.CH.add('js/35_templar.js')
F=sp.F['js/38ze_town2.js'];i=F.index("/* the statue: only the candle");j=F.index("{const T0=xmTree;",i);sp.F['js/38ze_town2.js']=F[:i]+F[j:];sp.CH.add('js/38ze_town2.js')
# walking, tapping, window
rep("FOUNT=MAP.id==='field'?34:62;","FOUNT=62;")
rep(" if(TOWN&&dist(me.x,me.y,TOWN.x,TOWN.y)<FOUNT+12){"," stBlock(dt);if(TOWN&&MAP.id!=='field'&&dist(me.x,me.y,TOWN.x,TOWN.y)<FOUNT+12){")
rep("if(me.npc){const n=me.npc;if(dist(me.x,me.y,n.x,n.y)<70)","if(me.npc){const n=me.npc;if(n===TPST?stNear():dist(me.x,me.y,n.x,n.y)<70)")
rep("{const n=tsHit(p);if(n){","{const n=tsHit(p)||stHit(p);if(n){")
rep("function openNpc(n){","function openNpc(n){if(n.k==='tpst'){stUI();return}")
rep("if(n&&n.k==='tpst')tpStUI();else if(n)openNpc(n)","if(n)openNpc(n)")
rep("q.fillText(XMA?'🎄':'🔥',w/2,w/2);","if(XMA)q.fillText('🎄',X(XTP.x),Y(XTP.y-40));{const x=w/2,y=Y(SQS.y-24);q.fillStyle='#fffaf0';q.strokeStyle='#5a4fae';q.lineWidth=1.6;q.beginPath();q.arc(x,y,12.5,0,7);q.fill();q.stroke();q.font='15px sans-serif';q.fillStyle='#000';q.fillText('🌙',x,y+1)}")
# words
rep("'เธอเคยสังเกตรูปปั้นในสวนดอกไม้นอกด่านพักไหมคะ?'","'เธอเคยสังเกตรูปปั้นน้ำพุกลางด่านพักไหมคะ?'")
rep("'ไปดูรูปปั้นเทพธิดาในสวนดอกไม้นอกด่านพัก'","'ไปดูรูปปั้นเทพธิดากลางด่านพัก'")
rep("'รูปปั้นในสวนดอกไม้นั่น…","'รูปปั้นกลางด่านพักนั่น…")
rep("ที่รูปปั้นลูมินาในสวนดอกไม้นอกด่านพัก มุมซ้ายบน (","ที่รูปปั้นลูมินากลางด่านพัก แตะที่รูปปั้นได้เลย (")
rep("มีรูปปั้นใหม่นอกด่านพักแล้ว","มีรูปปั้นใหม่กลางด่านพักแล้ว")
rep("ลูมิได้ยินเรื่องรูปปั้นนอกด่านพักแล้ว","ลูมิได้ยินเรื่องรูปปั้นกลางด่านพักแล้ว")
# news
rep("VER='0.9.984',NEWSD='24 ธ.ค.',NEWSN=149;","VER='0.9.985',NEWSD='24 ธ.ค.',NEWSN=152;")
rep("เก็บครบได้โบนัสถาวรกับฉายา'];","เก็บครบได้โบนัสถาวรกับฉายา','🌙 รูปปั้นลูมินาองค์ใหม่ น้ำพุจันทรากลางด่านพัก · เนื้อเรื่องบท 1 สาบานตนเป็นเทมพลาร์ และเซ็ตจันทราศักดิ์สิทธิ์ ย้ายมาที่นี่ทั้งหมด','👆 แตะที่รูปปั้นเพื่อเปิดหน้าต่างได้เลย ไม่เด้งเองตอนเดินผ่านแล้ว','🏘️ จัดลานเมืองใหม่: โคมไฟเป็นคู่ รั้วครบรอบ ต้นคริสต์มาสย้ายมาข้างรูปปั้น'];")
done()
