P='/home/claude/work/proj/'
s=open(P+'index.html').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:100],s.count(a));s=s.replace(a,b)
rep("function rtHit(m){if(!m||!me||!AUTORT||me.gm&&me.god)return;","function rtHit(m){if(!m||!me||!AUTORT||me.dead)return;")
rep("const VER='0.8.35',NEWSD='4 ธ.ค.',NEWSN=1;","const VER='0.8.36',NEWSD='4 ธ.ค.',NEWSN=1;")
NEWS=["🛠️ แก้ตัวละครไม่โต้กลับตอนโดนมอนตีในโหมด GM (อมตะ) · โต้กลับอัตโนมัติทำงานเหมือนตัวปกติแล้ว"]
i=s.index("NEWS=[");j=s.index("'];",i)
s=s[:j]+"','"+"','".join(NEWS)+s[j:]
open(P+'index.html','w').write(s);print('ok')
s=open(P+'index.html').read()
# a target that is only "locked" (player walked while having a target, then stopped) must not block fighting back
rep("(me.hb||(me.hb={}))[m.id]=now();if(me.at||rtBusy())return;rtStart(m)}","(me.hb||(me.hb={}))[m.id]=now();if(me.at&&!me.lk||rtBusy())return;rtStart(m)}")
s=s.replace("🛠️ แก้ตัวละครไม่โต้กลับตอนโดนมอนตีในโหมด GM (อมตะ) · โต้กลับอัตโนมัติทำงานเหมือนตัวปกติแล้ว","🛠️ แก้ตัวละครยืนเฉยไม่โต้กลับตอนโดนมอนตี (หลังเดินแล้วหยุดโดยยังมีเป้าค้างอยู่ และในโหมด GM อมตะ)")
open(P+'index.html','w').write(s);print('ok2')
