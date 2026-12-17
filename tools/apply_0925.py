import sys
P=sys.argv[1] if len(sys.argv)>1 else 'index.html'
s=open(P).read()
def rep(a,b,n=1):
    global s;c=s.count(a);assert c==n,(a[:70],c);s=s.replace(a,b)
rep("function poseOf(o,t,wt,c){",open('tools/v0925.js').read()+"function poseOf(o,t,wt,c){")
rep("const at=o.atkA?t-o.atkA:1e9;if(at>=0&&at<420&&!o.sit){","const at=o.atkA?t-o.atkA:1e9;if(at>=0&&at<420&&!o.sit){sigMark(o,t);")
rep("if(o.mv){P.lean=.07;P.arm=.12-Math.sin(o.wk)*.6;P.wy=Math.sin(o.wk)*1.2;P.dust=1;return P}","if(o.mv){sigMark(o,t);P.lean=.07;P.arm=.12-Math.sin(o.wk)*.6;P.wy=Math.sin(o.wk)*1.2;P.dust=1;return P}")
rep(" if(!o.sit&&c)return idleOf(c,o,t,P);"," if(!o.sit&&c)return sigIdle(o,t,wt,idleOf(c,o,t,P));if(o.sit)sigMark(o,t);")
rep("function cWeapon(wt,o,t,c){const a=t-(o.atkA||0)<240?(t-o.atkA)/240:0,PZ=CPZ;g.save();g.translate(7+(PZ&&PZ.wx||0),-24+(PZ&&PZ.wy||0));",
"function cWeapon(wt,o,t,c){const a=t-(o.atkA||0)<240?(t-o.atkA)/240:0,PZ=CPZ;if(PZ&&PZ.nh){g.save();g.beginPath();g.arc(6,-19,3,0,7);cF(CSK,3,-22,9,-16);g.restore();if(PZ.aura&&GFX>0){g.save();g.translate(7+PZ.wx,-24+PZ.wy);cGlow(0,wt==='bow'?0:-16,24,PZ.aura,(.38+.14*Math.sin(t/300))*(PZ.auq||1));g.restore()}}g.save();g.translate(7+(PZ&&PZ.wx||0),-24+(PZ&&PZ.wy||0));if(PZ&&PZ.bw)g.rotate(PZ.bw);")
rep("g.beginPath();g.arc(0,0,3,0,7);cF(CSK,-3,-3,3,3);g.restore()}\nconst PZE=","if(!(PZ&&PZ.nh)){g.beginPath();g.arc(0,0,3,0,7);cF(CSK,-3,-3,3,3)}g.restore()}\nconst PZE=")
rep("const VER='0.9.24',NEWSD='10 ธ.ค.',NEWSN=12;","const VER='0.9.25',NEWSD='11 ธ.ค.',NEWSN=13;")
rep("รอยแตกเป็นทองร้อน ตาแดง พ่นไฟถี่'];","รอยแตกเป็นทองร้อน ตาแดง พ่นไฟถี่','⚔️ อาวุธยูนิกมีท่ายืนเฉพาะตอนยืนนิ่ง (ดาบตั้งรับต่ำ · มีดถือพร้อมแทง · ไม้เท้าชี้ · กระบองวางพื้น · ธนูลดต่ำ) · อาวุธตำนาน Astral Cipher ลอยข้างตัวพร้อมออร่า'];")
open(P,'w').write(s);print('ok')
