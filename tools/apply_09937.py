# v0.9.937 lantern (src/js/38f_lantern.js), party help for the hunter (38d_asani.js), poses round 3 (25m_poses.js). Hooks below.
import os,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');sys.path.insert(0,R+'/tools')
from srcpatch import rep,done
rep("const VER='0.9.936',NEWSD='22 ธ.ค.',NEWSN=89;","const VER='0.9.937',NEWSD='22 ธ.ค.',NEWSN=91;")
rep("และอีกหลายคน ลองเดินทักทายในเมืองดูนะ'];","และอีกหลายคน ลองเดินทักทายในเมืองดูนะ','🏮 ตะเกียงดวงใจลูมินา: แสงที่สว่างขึ้น 5 ขั้นตามการเดินทางของคุณ ใครได้จดหมายที่ไม่ลงชื่อแล้ว ลองทำตามที่มันบอกดู','⚡ อสนีกาฬ: เพื่อนในปาร์ตี้มองเห็นและช่วยตีได้แล้ว คนช่วยได้รางวัลด้วย · ท่าถืออาวุธและท่าเดินดูเป็นธรรมชาติขึ้น'];")
# save / load
rep("nml:nmSer(),","nml:nmSer(),ln:lnSan(me.ln),")
rep("s.jlm=s.jlm|0;","s.jlm=s.jlm|0;s.ln=lnSan(s.ln);")
rep("e:me.ah.e|0,c:me.ah.c|0}:{}","e:me.ah.e|0,c:me.ah.c|0,h:me.ah.h|0}:{}")
# bonus + life save
rep("if(p.sq&&p.sq.c>SQN)for(const k of['str'","if(p.ln&&p.ln.s>1&&LNB[p.ln.s])for(const[kk,v]of Object.entries(LNB[p.ln.s]))b[kk]=(b[kk]||0)+v;if(p.sq&&p.sq.c>SQN)for(const k of['str'")
rep("if(me.hp<=0)die();else cardHurt()}","if(me.hp<=0&&!lnSave(D))die();else cardHurt()}")
# presence
rep("lus:luFull(me)?1:0,hrf:hrfOf(me),ey:","lus:luFull(me)?1:0,ln:lnOut(),ah:ahrOut(),ahw:ahwOut(),aq:liveQ(ahq,4000),hrf:hrfOf(me),ey:")
rep("if(me)vendIngest(peer,o,pr)}","try{ahIngest(peer,o,pr)}catch(e){}\n if(me)vendIngest(peer,o,pr)}")
rep("lus:p.lus?1:0,","lus:p.lus?1:0,ln:p.ln|0,lnk:o,")
rep("gd:me.gd?me.gd.id:'',ch:myChat})","gd:me.gd?me.gd.id:'',ah:AH.s===2?1:0,ch:myChat})")
rep("else if(o.p!==pr){o.p=pr;if(Array.isArray(pr.ch)&&+pr.ch[0]>o.ch)","else if(o.p!==pr){if(pr.ah===1&&!(o.p&&o.p.ah===1)&&me&&MAP&&pr.map!==MAP.id&&MAPS[pr.map])sys(`⚡ ${clip(pr.n,14)} กำลังถูกอสนีกาฬล่าอยู่ที่${MAPS[pr.map].n} · ไปช่วยกัน!`);o.p=pr;if(Array.isArray(pr.ch)&&+pr.ch[0]>o.ch)")
rep("iv:frLive(IV),","iv:frLive(IV),gs:gsOut(),")
rep("try{frIngest(p.peer,pr)}catch(e){}}","try{frIngest(p.peer,pr)}catch(e){}try{gsIngest(p.peer,pr)}catch(e){}}")
# menu + GM
rep('<button data-act="view">🌿 โหมดชมวิว</button>','${lnS()?\'<button data-act="ln">🏮 ตะเกียง</button>\':\'\'}<button data-act="view">🌿 โหมดชมวิว</button>')
rep("else if(a==='view')viewMode(1);","else if(a==='view')viewMode(1);else if(a==='ln')lnUI();")
rep("else if(a==='nmall'||a==='nmfut'){msg=nmGm(a)}","else if(a==='nmall'||a==='nmfut'){msg=nmGm(a)}else if(a==='lnup'||a==='lnrs'){msg=lnGm(a)}")
rep("<button data-gma=\"nmfut\">เปิดจดหมายที่ฝากไว้ตอนนี้</button></div>`+","<button data-gma=\"nmfut\">เปิดจดหมายที่ฝากไว้ตอนนี้</button></div>`+H('🏮 ตะเกียงดวงใจ')+`<div ${row}><button data-gma=\"lnup\">รับ / เพิ่ม 1 ขั้น</button><button data-gma=\"lnrs\">ลบตะเกียง</button></div>`+")
# poses round 3
rep("cP(-2.3,0,4.6,14,2.3);cF(J.sl||J.b,-2.3,0,2.3,14);if(LC[c])bracer(c);g.beginPath();g.arc(0,15,2.6,0,7);cF(CSK,-3,12,3,18);cAccH(o,t);","poArm(J.sl||J.b);if(LC[c])bracer(c);poHand(0,15,0);cAccH(o,t);")
rep("if(!(PZ&&PZ.nh)){g.beginPath();g.arc(0,0,3,0,7);cF(CSK,-3,-3,3,3)}g.restore()}","if(!(PZ&&PZ.nh))poGrip(wt);g.restore()}")
rep("function stHand(x,y){g.beginPath();g.arc(x,y,2.8,0,7);cF(CSK,x-3,y-3,x+3,y+3)}","function stHand(x,y){poFist(x,y)}")
rep("wt==='mace'?.35:.55;g.rotate(","wt==='mace'?poMace(c):.55;g.rotate(")
rep("cF(J.lg,-2.4,0,2.4,5.4);g.beginPath();g.moveTo(-2.8,2.4);","cF(J.lg,-2.4,0,2.4,5.4);if(mv){g.translate(0,3.8);g.rotate((a1-a2)*.62);g.translate(0,-3.8)}g.beginPath();g.moveTo(-2.8,2.4);")
rep("P.ww=.05;P.wy=-2;P.arm=.42+.08*q;","P.ww=.8+.02*b;P.wx=wt0(c,o)==='none'?0:3;P.wy=wt0(c,o)==='none'?-2:.5;P.arm=.42+.08*q;")
done()
