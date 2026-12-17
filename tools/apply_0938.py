import sys
P=sys.argv[1] if len(sys.argv)>1 else 'index.html'
s=open(P).read()
def rep(a,b,n=1):
    global s;c=s.count(a);assert c==n,(a[:70],c);s=s.replace(a,b)
rep("\nfunction drawChar0(c,o,t){SKO=o;","\n"+open('tools/v0938.js').read()+"\nfunction drawChar0(c,o,t){SKO=o;")
rep("const VER='0.9.37',NEWSD='11 ธ.ค.',NEWSN=24;","const VER='0.9.38',NEWSD='11 ธ.ค.',NEWSN=25;")
rep("หมาป่าของพรานพายุมีเส้นขอบแค่ด้านนอก'];","หมาป่าของพรานพายุมีเส้นขอบแค่ด้านนอก','👕 ชุดใหม่ครบทุกอาชีพแล้ว: พรีสต์ นักบุญรุ่งอรุณ โจร นักฆ่า เพชฌฆาตเงา นักเลงเงา จอมโจรมายา พ่อค้า ช่างตีเหล็ก วิศวกรกลเกราะ'];")
open(P,'w').write(s);print('ok')
