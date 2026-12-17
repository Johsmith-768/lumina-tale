"""v0.9.12: boss framework — shaped telegraphs (circle / line / safe-ring), 3 phases by HP, stagger window (+50% dmg),
stone armor (-80% dmg until the glowing core dies), big boss HP bar + intro / phase / victory banners.
Giant Snowman: rolling snowball lines, blizzard (slow), phase 2 roll-charge then dizzy, snow-sprite minions, phase 3 triple balls.
Golem King: stomp, falling rocks, phase 2 stone armor + core, phase 3 stomp + outer quake ring then dizzy."""
import sys,os
D=os.path.dirname(os.path.abspath(__file__))
P=sys.argv[1] if len(sys.argv)>1 else os.path.join(D,'..','index.html')
s=open(P).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:100],s.count(a));s=s.replace(a,b)
JS=open(os.path.join(D,'v0912.js')).read()
# events carry angle / length / mob id
rep("function bossEvent(k,x,y,r,delay,bt){const e=[++bevSeq,k,x|0,y|0,r|0,delay|0,bt];",
    "function bossEvent(k,x,y,r,delay,bt,a,L,mid){const e=[++bevSeq,k,x|0,y|0,r|0,delay|0,bt,Math.round((a||0)*1000),L|0,mid|0];")
rep("seenEv.add(key);","seenEv.add(key);if(bCtl(e))return;")
rep("bt:e[6],done:0})}","bt:e[6],done:0,a:(+e[7]||0)/1000,L:cl(+e[8]||0,0,900),mid:+e[9]||0});if(BZK[e[1]])bWarnStart(lev[lev.length-1])}")
rep("if(!v.done&&t>=v.at){v.done=1;const fi=","if(!v.done&&t>=v.at&&BZK[v.k]){v.done=1;bFire(v,t)}else if(!v.done&&t>=v.at){v.done=1;const fi=")
rep("function drawWarn(v,t){","function drawWarn(v,t){if(BZK[v.k])return bWarn(v,t);")
# host AI + movement
rep("  if(T.raid&&tg){const enr=","  if(T.bk&&tg)bAI(m,T,t,pl);\n  if(T.raid&&tg){const enr=")
rep("if(MAP.endless&&etHas('fast'))sp*=1.5;if(m.st===1||m.st===2)sp=0;","if(T.bk){const o=bMove(m,T,t,gx,gy,sp);gx=o[0];gy=o[1];sp=o[2]}if(MAP.endless&&etHas('fast'))sp*=1.5;if(m.st===1||m.st===2)sp=0;")
# clients: dizzy bosses / cores don't swing; armor and stagger change the damage you deal
rep("if(mm.tg!==my6()||mm.st===1)continue;","if(mm.tg!==my6()||mm.st===1||bNoAtk(mm))continue;")
rep("dmg=uHitMod(m,dmg);","dmg=bHitMod(m,uHitMod(m,dmg));")
rep("const s=Math.min(dd,165*dt*(1+((me._eb||{}).mvs||0)/100));","const s=Math.min(dd,165*dt*(1+((me._eb||{}).mvs||0)/100)*(me.slowU>t?.55:1));")
rep("lev.length=0;bev.length=0;seenEv.clear();","lev.length=0;bev.length=0;seenEv.clear();bReset();")
# drawing
rep("for(const v of lev)if(!v.done)drawWarn(v,t);","for(const v of lev)if(!v.done)drawWarn(v,t);bGround(t);")
rep("if(bodyOnly)return;","if(bodyOnly)return;if(T.bk||T.core)bDecor(m,T,t);")
rep("if(T.boss){shake=10;if(mvp)sfx('mvp')}}","if(T.boss){shake=10;if(mvp)sfx('mvp');bDeath(dp,T)}}")
# code block after the snowman definitions
a="const XBP=[[2350,1250],[900,1150],[1250,2350],[2300,2250]],XBFIRST=180000,XBRE=2400000;let XBA=0;"
rep(a,a+"\n"+JS)
# version + news
rep("const VER='0.9.11',NEWSD='5 ธ.ค.',NEWSN=1;","const VER='0.9.12',NEWSD='10 ธ.ค.',NEWSN=1;")
i=s.find("const NEWS=[");j=s.find("];",i)
s=s[:j]+",'บอสโฉมใหม่: วงเตือนหลายรูปทรง · 3 เฟส · ช่วงมึนตีแรงขึ้น · แถบเลือดบอสใหญ่ · ท่าใหม่มนุษย์หิมะยักษ์และราชาโกเลม'"+s[j:]
open(P,'w').write(s)
print('ok v0.9.12')
