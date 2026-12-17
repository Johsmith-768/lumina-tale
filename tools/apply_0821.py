P='/home/claude/work/proj/'
s=open(P+'index.html').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:100],s.count(a));s=s.replace(a,b)
# title + guild name were still drawn at the floating body, landing on top of the (ground-level) name plate
rep("if(o.ttl)label('«'+o.ttl+'»',x,y+39,","if(o.ttl)label('«'+o.ttl+'»',x,y+39+(o.__fy||0),")
rep("if(o.gd){const yy=y+(o.ttl?13:0);","if(o.gd){const yy=y+(o.__fy||0)+(o.ttl?13:0);")
rep("const VER='0.8.20',NEWSD='4 ธ.ค.',NEWSN=1;","const VER='0.8.21',NEWSD='4 ธ.ค.',NEWSN=1;")
NEWS=["แก้ป้ายชื่อตอนใส่ปีก: ชื่อกิลด์และฉายาไม่ซ้อนทับชื่อตัวละครแล้ว"]
i=s.index("NEWS=[");j=s.index("'];",i)
s=s[:j]+"','"+"','".join(NEWS)+s[j:]
open(P+'index.html','w').write(s);print('applied')
