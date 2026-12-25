import sys
sys.path.insert(0,'tools')
from srcpatch import rep,done
# DPS = the picture scale without the automatic resolution step (DRS). Every prepared picture is made for DPS, so a step only changes the size of the canvas
rep("NORIM=0,DRS=1,DRSP=0;","NORIM=0,DRS=1,DRSP=0,/* scale for prepared pictures: does not follow DRS, or every step would repaint them all (v0.9.9927) */DPS=1;")
rep("DPR=Math.max(Math.min(1,DPR),DPR*DRS);if(GPLR)DPR=1;","DPS=GPLR?1:DPR;DPR=Math.max(Math.min(1,DPR),DPR*DRS);if(GPLR)DPR=1;")
rep("Math.min(2,Math.max(1,DPR*Z))*10)/10;if(k!==dresK)","Math.min(2,Math.max(1,DPS*Z))*10)/10;if(k!==dresK)")
rep("function pcFrame(c,o,s,t){const S=DPR*Z,","function pcFrame(c,o,s,t){const S=DPS*Z,")
rep("function npcSprite(n){const S=DPR*Z,","function npcSprite(n){const S=DPS*Z,")
rep("Math.min(3,Math.max(1,DPR*Z*XTK))","Math.min(3,Math.max(1,DPS*Z*XTK))")
rep("function jySpr(k){const S=DPR*Z*1.15,","function jySpr(k){const S=DPS*Z*1.15,")
rep("function tsSpr(k,p){const S=Math.min(3,Math.round(DPR*Z*10)/10)","function tsSpr(k,p){const S=Math.min(3,Math.round(DPS*Z*10)/10)")
rep("function tsBake(key,x0,y0,w,h,draw){const S=Math.min(3,Math.round(DPR*Z*10)/10)","function tsBake(key,x0,y0,w,h,draw){const S=Math.min(3,Math.round(DPS*Z*10)/10)")
rep("function sfcKs(){const M=g.getTransform();return Math.max(1,Math.min(2.5,Math.ceil(Math.hypot(M.a,M.b)*2)/2))}","function sfcKs(){const M=g.getTransform();return Math.max(1,Math.min(2.5,Math.ceil(Math.hypot(M.a,M.b)*(g===main?DPS/DPR:1)*2-.02)/2))}")
rep("ks=Math.min(4,Math.ceil(Math.hypot(M.a,M.b)*2)/2||1);if(window.__lblOff","ks=Math.min(4,Math.ceil(Math.hypot(M.a,M.b)*(g===main?DPS/DPR:1)*2-.02)/2||1);if(window.__lblOff")
# label tells how wide the words are, measured in their own font
rep("g.fillStyle=c||'#fff';g.fillText(s,x,y);return}\n const k=s+'|'","g.fillStyle=c||'#fff';g.fillText(s,x,y);return g.measureText(s).width}\n const k=s+'|'")
rep(" g.drawImage(e.c,x-e.w/2,y-e.up,e.w,e.h)}\nfunction bubble"," g.drawImage(e.c,x-e.w/2,y-e.up,e.w,e.h);return e.w-8}\nfunction bubble")
rep("if(r===-1)return;label(G.n,x+6,y+41,'#bfffd0',11);const w=g.measureText(G.n).width,g0=g;g0.drawImage(crCv(cr,64),x+6-w/2-19,y+28.6,15,16.5);if(r!=null)g0.drawImage(rkCv(r,72),x+6+w/2+2.5,y+28.6,17,17)}",
 "if(r===-1)return;/* the width comes from label itself: g.measureText here used whatever font was left over, and the crest and the badge jumped */const w=label(G.n,x,y+41,'#bfffd0',11),q=Math.max(2,Math.ceil(DPS*Z*2)/2);g.drawImage(crCv(cr,15*q),x-w/2-19,y+28.6,15,16.5);if(r!=null)g.drawImage(rkCv(r,17*q),x+w/2+2.5,y+28.6,17,17)}")
rep("VER='0.9.9926',NEWSD='25 ธ.ค.',NEWSN=193;","VER='0.9.9927',NEWSD='25 ธ.ค.',NEWSN=194;")
rep("ดูได้ที่ ☰ เมนู › บทนำ'];","ดูได้ที่ ☰ เมนู › บทนำ','🏰 ตรากิลด์กับยศใต้ชื่ออยู่ติดชื่อกิลด์เสมอ ไม่เด้งไปมา · ลื่นขึ้นตอนเกมปรับความคมภาพเองระหว่างเล่น'];")
done()
