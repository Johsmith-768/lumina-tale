P='/home/claude/work/proj/'
s=open(P+'index.html').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:100],s.count(a));s=s.replace(a,b)
rep("\nfunction cShield(sd,c,o,t){","\n"+open(P+'tools/v0829.js').read()+"function cShield(sd,c,o,t){")
rep("SHV={guard:'w',bshield:'k',dshield:'d',","SHV={guard:'w',bshield:'k',dshield:'d',kshield:'K',stshield:'S',")
rep("SDRE=/^[wkdA-J]\\d{1,2}$/","SDRE=/^[wkdA-JKS]\\d{1,2}$/")
rep("const VER='0.8.28',NEWSD='4 ธ.ค.',NEWSN=2;","const VER='0.8.29',NEWSD='4 ธ.ค.',NEWSN=1;")
NEWS=["🛡️ แก้โล่อัศวินศพกับโล่ดาราที่ใส่แล้วหน้าตาเป็นโล่เหล็ก — ตอนนี้มีหน้าตาของตัวเองแล้ว (คนอื่นเห็นด้วย)"]
i=s.index("NEWS=[");j=s.index("'];",i)
s=s[:j]+"','"+"','".join(NEWS)+s[j:]
open(P+'index.html','w').write(s);print('ok')
