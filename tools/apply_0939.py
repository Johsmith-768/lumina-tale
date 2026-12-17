import sys
P=sys.argv[1] if len(sys.argv)>1 else 'index.html'
s=open(P).read()
def rep(a,b,n=1):
    global s;c=s.count(a);assert c==n,(a[:70],c);s=s.replace(a,b)
rep("\nfunction drawChar(c,o,t){","\n"+open('tools/v0939.js').read()+"function drawChar(c,o,t){")
rep("g.drawImage(L.cv,0,0,L.w,L.h,L.x0,L.y0,L.w,L.h);g.restore();return}}drawChar0(c,o,t)}finally{RIMON=rp}}","g.drawImage(L.cv,0,0,L.w,L.h,L.x0,L.y0,L.w,L.h);g.restore();return}}if(pcDraw(c,o,t))return;drawChar0(c,o,t)}finally{RIMON=rp}}")
rep("SPB=1;SFCB=2;logic();","SPB=1;SFCB=2;PCB=2;logic();")
rep("const VER='0.9.38',NEWSD='11 ธ.ค.',NEWSN=25;","const VER='0.9.39',NEWSD='11 ธ.ค.',NEWSN=26;")
rep("ช่างตีเหล็ก วิศวกรกลเกราะ'];","ช่างตีเหล็ก วิศวกรกลเกราะ','⚡ เกมลื่นขึ้นตอนคนเยอะ: ตัวละครที่เดินหรือยืนจะวาดครั้งเดียวแล้วใช้ซ้ำ (ท่าโจมตี ร่ายเวท และของตีบวก +7 ยังวาดสดเหมือนเดิม)'];")
open(P,'w').write(s);print('ok')
