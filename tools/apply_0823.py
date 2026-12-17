P='/home/claude/work/proj/'
s=open(P+'index.html').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:100],s.count(a));s=s.replace(a,b)
rep("if(o.hv&&c!=='as'&&c!=='gx'){if(hood||helm)cHair(o,false);drawHead(o.hv,t)}else cHat(c,o,t,J);","if(o.hv){if(hood||helm)cHair(o,false);if(c==='as'||c==='gx')cMaskAs(c,J);drawHead(o.hv,t)}else cHat(c,o,t,J);")
rep("function cHat(",open(P+'tools/asmask.js').read()+"function cHat(")
rep("const VER='0.8.22',NEWSD='4 ธ.ค.',NEWSN=1;","const VER='0.8.23',NEWSD='4 ธ.ค.',NEWSN=1;")
NEWS=["แก้นักฆ่า/กิลโลตินครอส ใส่หมวกแล้วไม่โชว์: ตอนนี้โชว์หมวกทุกแบบ (ถอดฮู้ดออก เหลือผ้าปิดหน้า)"]
i=s.index("NEWS=[");j=s.index("'];",i)
s=s[:j]+"','"+"','".join(NEWS)+s[j:]
open(P+'index.html','w').write(s);print('applied')
