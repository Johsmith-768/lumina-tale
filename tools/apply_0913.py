"""v0.9.13: boss framework round 2 — Skeleton King (cone sweep, bone spikes, skeleton adds, one-time revive unless the bone pile is smashed),
Tower Knight (dash thrust, reflect shield, close-safe ring slash, double thrust when enraged), Snow Queen (ice pillar lines that freeze,
'keep moving' chill check, pulsing ice waves). Raid bosses with T.bk skip the generic nova/lance AI. Golem core now a golden crystal."""
import sys,os
D=os.path.dirname(os.path.abspath(__file__))
P=sys.argv[1] if len(sys.argv)>1 else os.path.join(D,'..','index.html')
s=open(P).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:100],s.count(a));s=s.replace(a,b)
rep(open(os.path.join(D,'v0912.js')).read(),open(os.path.join(D,'v0913.js')).read())
rep("function killMob(m){deadPos.set(","function killMob(m){if(bRez(m))return;deadPos.set(")
rep("  if(T.raid&&tg){const enr=","  if(T.raid&&tg&&!T.bk){const enr=")
rep("const VER='0.9.12',NEWSD='10 ธ.ค.',NEWSN=1;","const VER='0.9.13',NEWSD='10 ธ.ค.',NEWSN=2;")
i=s.find("const NEWS=[");j=s.find("];",i)
s=s[:j]+",'บอสโฉมใหม่รอบ 2: ราชาโครงกระดูกฟื้นคืนชีพได้ (ทุบกองกระดูกให้ทัน) · อัศวินผู้คุมหอคอยพุ่งแทงและโล่สะท้อน · ราชินีหิมะเสาน้ำแข็งและห้ามยืนนิ่ง'"+s[j:]
open(P,'w').write(s)
print('ok v0.9.13')
