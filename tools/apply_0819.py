P='/home/claude/work/proj/'
s=open(P+'index.html').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:100],s.count(a));s=s.replace(a,b)
# 1 hit flash: keep the caller's NOSH (wings set it) and skip the ground shadow while floating
rep("const og=g;g=q;NOSH=1;try{drawChar(o.c,o,t)}finally{g=og;NOSH=0}","const og=g,pn=NOSH;g=q;NOSH=1;try{drawChar(o.c,o,t)}finally{g=og;NOSH=pn}")
rep("g.fillStyle='rgba(0,0,0,.22)';el(0,0,14,5);g.drawImage(c,-W/2,-150,W,H)}","if(!NOSH){g.fillStyle='rgba(0,0,0,.22)';el(0,0,14,5)}g.drawImage(c,-W/2,-150,W,H)}")
# 2 lean only the body + wings, never the name plate / HP bar
rep("g.translate(0,-fy);g.translate(0,-24);g.rotate(ln);g.translate(0,24);drawWings(k,{mv,f},t,hi);\n const om=o.mv,ow=o.wk;o.mv=false;o.wk=0;g.translate(-x,-y);const ns=NOSH;NOSH=1;try{draw()}finally{NOSH=ns;o.mv=om;o.wk=ow}g.restore()}",
    "g.translate(0,-fy);g.save();g.translate(0,-24);g.rotate(ln);g.translate(0,24);drawWings(k,{mv,f},t,hi);g.restore();\n const om=o.mv,ow=o.wk;o.mv=false;o.wk=0;o.__ln=ln;g.translate(-x,-y);const ns=NOSH;NOSH=1;try{draw()}finally{NOSH=ns;o.mv=om;o.wk=ow;o.__ln=0}g.restore()}")
rep("return}g.save();g.translate(x,y);if(o.x==null)o.x=x;","return}g.save();g.translate(x,y);if(o.__ln){g.translate(0,-24);g.rotate(o.__ln);g.translate(0,24)}if(o.x==null)o.x=x;")
# 3 bigger off-screen box (butterfly tail / phoenix tips touched the edge)
rep("X0=-24,Y0=-96,WW=124,HH=150","X0=-34,Y0=-112,WW=150,HH=190")
# 4 crafting note about plain gear only when the recipe really uses gear
rep("IT[id].k==='eq'?' · ใช้อุปกรณ์ที่ไม่ได้ตีบวก/เสียบการ์ด':''","IT[id].k==='eq'&&mats.some(([m])=>IT[m]&&IT[m].k==='eq')?' · ใช้อุปกรณ์ที่ไม่ได้ตีบวก/เสียบการ์ด':''")
rep("const VER='0.8.18',NEWSD='4 ธ.ค.',NEWSN=4;","const VER='0.8.19',NEWSD='4 ธ.ค.',NEWSN=1;")
NEWS=["แก้บั๊กปีก: ป้ายชื่อ/หลอด HP ไม่เอียงตามตัวตอนบินแล้ว · ตอนโดนตีไม่มีเงาลอยใต้เท้า · ปลายปีกผีเสื้อ/ฟีนิกซ์ไม่โดนตัดขอบ"]
i=s.index("NEWS=[");j=s.index("'];",i)
s=s[:j]+"','"+"','".join(NEWS)+s[j:]
open(P+'index.html','w').write(s);print('applied')
