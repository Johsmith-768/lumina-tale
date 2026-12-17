import sys
P=sys.argv[1] if len(sys.argv)>1 else 'index.html'
s=open(P).read()
def rep(a,b,n=1):
    global s;c=s.count(a);assert c==n,(a[:70],c);s=s.replace(a,b)
rep("\nfunction cTorso(c,o,t,J){","\n"+open('tools/v0936.js').read()+"\nfunction cTorso(c,o,t,J){")
rep(""" if(J.robe){g.beginPath();g.moveTo(-8,-32.5);g.quadraticCurveTo(0,-34,8,-32.5);g.lineTo(12.5,-5);g.lineTo(-12.5,-5);g.closePath();cF(J.b,-12,-34,12,-5);cP(-12.5,-8,25,3.4,1.2);cF(J.b2,-12,-8,12,-4.6)}
 else{g.beginPath();g.moveTo(-8,-32.5);g.quadraticCurveTo(0,-34,8,-32.5);g.lineTo(8.5,-12);g.lineTo(-8.5,-12);g.closePath();cF(J.b,-8,-34,8,-12)}
 switch(c){""",""" tBase(c,o,t,J);
 switch(c){""")
rep("cP(-8.5,-15,17,3,1);cF('#3a1e14',-8,-15,8,-12);break}}}","cP(-8.5,-15,17,3,1);cF('#3a1e14',-8,-15,8,-12);break}}tShade(c,o,t,J)}")
rep("const VER='0.9.35',NEWSD='11 ธ.ค.',NEWSN=22;","const VER='0.9.36',NEWSD='11 ธ.ค.',NEWSN=23;")
rep("ชายเสื้อและพู่ปลิวตามจังหวะ'];","ชายเสื้อและพู่ปลิวตามจังหวะ','👕 ชุดใหม่ครบทุกอาชีพ: เสื้อคลุมยาวบานและพลิ้วตามก้าว ชายเสื้อ/เกราะกระโปรงใต้เข็มขัด และแสงเงาบนชุด'];")
open(P,'w').write(s);print('ok')
