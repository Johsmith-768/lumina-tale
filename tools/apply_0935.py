import sys
P=sys.argv[1] if len(sys.argv)>1 else 'index.html'
s=open(P).read()
def rep(a,b,n=1):
    global s;c=s.count(a);assert c==n,(a[:70],c);s=s.replace(a,b)
rep("\nfunction drawChar0(c,o,t){SKO=o;","\n"+open('tools/v0935.js').read()+"\nfunction drawChar0(c,o,t){SKO=o;")
rep("else{const l=mv?Math.sin(ph)*4:0;for(const[x]of[[-6+l],[1-l]]){cP(x,-12,5,12,2);cF(J.lg,x,-12,x+5,0);cP(x-.4,-5,5.8,5,1.6);cF(J.bt,x,-5,x+5,0)}}","else legs2(J,o);")
rep("bob=fly?0:mv?Math.abs(Math.sin(ph))*2.5:Math.sin(t/420)*.8","bob=fly?0:mv?-12*(1-Math.cos(.55*Math.abs(Math.sin(ph))))+.7*(1-Math.abs(Math.sin(ph))):Math.sin(t/420)*.8")
rep("if(SK)SK.torso(t,J);else cTorso(c,o,t,J);","if(SK)SK.torso(t,J);else if(T2[c])T2[c](t,J,o);else cTorso(c,o,t,J);")
rep("const VER='0.9.34',NEWSD='11 ธ.ค.',NEWSN=21;","const VER='0.9.35',NEWSD='11 ธ.ค.',NEWSN=22;")
rep("ธงลูมินาปักที่ด่านพักและข้างลูมิทุกจุดพัก'];","ธงลูมินาปักที่ด่านพักและข้างลูมิทุกจุดพัก','👣 ท่าเดินใหม่ทุกอาชีพ: ขามีเข่า ยกเท้า ตัวยุบ-ยืดตามก้าว · 👕 ชุดใหม่ นักดาบ/นักเวท/นักธนู/พระ มีแสงเงา ชายเสื้อและพู่ปลิวตามจังหวะ'];")
open(P,'w').write(s);print('ok')
