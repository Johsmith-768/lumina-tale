"""v0.9.14: boss framework round 3 — Corpse King (curse mark that explodes on whoever stands near the cursed player, life drain, wraith adds),
Ancient Dragon world boss (fire breath cone, tail swipe behind, meteor rain), Leviathan (tidal wave line, dive + burst under a player, whirlpool pull),
Fire Dragon King (breath, lava that leaves burning ground, fly-up + slam, dragon eggs that hatch), Astral Dragon (sweeping beams, star ring,
shadow clones that shield it, darkness where +7/+9/+10 weapons light a bigger circle). Events carry a target player id (e[10])."""
import sys,os
D=os.path.dirname(os.path.abspath(__file__))
P=sys.argv[1] if len(sys.argv)>1 else os.path.join(D,'..','index.html')
s=open(P).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:100],s.count(a));s=s.replace(a,b)
rep(open(os.path.join(D,'v0913.js')).read(),open(os.path.join(D,'v0914.js')).read())
rep("function bossEvent(k,x,y,r,delay,bt,a,L,mid){const e=[++bevSeq,k,x|0,y|0,r|0,delay|0,bt,Math.round((a||0)*1000),L|0,mid|0];",
    "function bossEvent(k,x,y,r,delay,bt,a,L,mid,tg){const e=[++bevSeq,k,x|0,y|0,r|0,delay|0,bt,Math.round((a||0)*1000),L|0,mid|0,String(tg||'').slice(0,6)];")
rep("if(!extraOnly){g.save();g.translate(m.rx+(hit?(R()-.5)*4:0),m.ry);","if(!extraOnly){g.save();g.translate(m.rx+(hit?(R()-.5)*4:0),m.ry);{const bo=(T.bk||T.shd)?bOff(m,t):null;if(bo){g.globalAlpha*=bo[0];g.translate(0,bo[1])}}")
rep("function darkness(){if(!MAP||!(MAP.dark||etHas('dark')))return;","function darkness(){if(!MAP||!(MAP.dark||etHas('dark')||bDarkOn()))return;")
rep("if(me)hole(me.x,me.y-20,330,1);","if(me)hole(me.x,me.y-20,(MAP.dark||etHas('dark'))?330:bDarkR(),1);")
rep("const VER='0.9.13',NEWSD='10 ธ.ค.',NEWSN=2;","const VER='0.9.14',NEWSD='10 ธ.ค.',NEWSN=3;")
i=s.find("const NEWS=[");j=s.find("];",i)
s=s[:j]+",'บอสโฉมใหม่ครบทุกตัว: ราชันย์ศพคำสาป · มังกรโบราณพ่นไฟและอุกกาบาต · ลีไวอาธานดำน้ำและน้ำวน · ราชามังกรอัคนีลาวาและไข่มังกร · มังกรดาราร่างเงาและลานมืด (อาวุธตีบวกช่วยส่องทาง)'"+s[j:]
open(P,'w').write(s)
print('ok v0.9.14')
