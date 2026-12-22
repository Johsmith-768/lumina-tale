# v0.9.944 bug hunt: arena + story maps (tests/t305.py failed 14 checks before this).
import os,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');sys.path.insert(0,R+'/tools')
from srcpatch import rep,done
rep("const VER='0.9.943',NEWSD='23 ธ.ค.',NEWSN=98;","const VER='0.9.944',NEWSD='23 ธ.ค.',NEWSN=99;")
rep("ถึงเวลากลับไปรายงานจะเห็น ?'];","ถึงเวลากลับไปรายงานจะเห็น ?','🔧 แก้บั๊กลานประลองและเนื้อเรื่อง: โล่และสกิลป้องกันใช้ได้ในลานประลอง · ฮีลไม่ติดคู่ต่อสู้ · ลูกศรกลับไปหาลูมิชี้ถูกทุกแมพ · เพื่อนมองเห็นไพค์แล้ว'];")
# 1 two fields named pk in the presence: Pike never reached friends, and showed on everybody inside the arena
rep("skn:sknOf(me),pk:me.pike&&me.pkOn?1:0,...(()=>","skn:sknOf(me),pik:me.pike&&me.pkOn?1:0,...(()=>")
rep("pk:p.pk?1:0,","pk:p.pik?1:0,")
# 2 PvP: guards count, one skill use is capped as a whole, traps do not stick, the loser leaves the dash behind
rep("function pvPd(m,pct,el,cr){","/* all hits of one skill use together stay under 30% of the target's MaxHP (what the target would accept) */\nlet PVB=null;\nfunction pvCap(m,d){if(!PVB){PVB={};queueMicrotask(()=>{PVB=null})}const u=PVB[m.id]||0,v=Math.max(u?0:1,Math.min(Math.round(d),Math.ceil(m.mhp*.3)-u));PVB[m.id]=u+v;return v}\nfunction pvPd(m,pct,el,cr){")
rep("return Math.max(1,Math.round(Math.min(d*.6,m.mhp*.3)))}","return pvCap(m,d*.6)}")
rep("return Math.max(1,Math.round(Math.min(d,m.mhp*.3)))}","return pvCap(m,d)}")
rep("m.x=m.rx=o.rx;m.y=m.ry=o.ry;m.sn=null;","m.x=m.rx=o.rx;m.y=m.ry=o.ry;m.sn=null;m.st=0;")
rep("d=cl(Math.round(+d||0),1,Math.ceil(D.mhp*.3));me.hp-=d;","d=cl(Math.round(+d||0),1,Math.ceil(D.mhp*.3));if(!me.lfk){d=pvGuard(peer,d);if(!(d>0))return}me.sit=false;me.hp-=d;")
rep("function pvDie(peer,o){","/* the same guards as against monsters: dash dodge, parry, shield block, moon blessing, party cuts, โล่ศรัทธา. returns the damage left (0 = nothing got through) */\nfunction pvGuard(peer,d){const say=(s,c)=>{num(me.x,me.y-50,s,c,.9);sfx('equip',.6);return 0},jg=jyGuard(MT[PVT],mobs.get(PVID.get(peer)));if(jg)return say(jg,'#9fe6ff');const z=tpHurt(d);if(z<0)return say(z===-2?'อมตะ':'Block',z===-2?'#cfe0ff':'#ffe08a');d=z;const k=me.buffs.kyrie;if(k&&k.until>now()&&k.v>0){const ab=Math.min(k.v,d);k.v-=ab;d-=ab;if(k.v<=0)delete me.buffs.kyrie;if(!(d>0))return say('Block','#bfe8ff')}return d}\nfunction pvDie(peer,o){me.jyDs=null;me.jyS=0;me.hid=0;me.sit=false;me.melee=0;GZ.length=0;zones.length=0;")
# clay and falcon ignore DEF and skipped the PvP rate
rep("mm=>Math.round(per*n*(.9+R()*.2)),380)","mm=>{const d=Math.round(per*n*(.9+R()*.2));return mm.pv?pvCap(mm,d*.6):d},380)")
rep("mm=>Math.round(base*(.9+R()*.2)*elemK('f',MT[mm.t].el)),160)","mm=>{const d=Math.round(base*(.9+R()*.2)*elemK('f',MT[mm.t].el));return mm.pv?pvCap(mm,d*.6):d},160)")
# party skills reached the opponent
rep("for(const[k,o]of others){const p=o.p;if(p.dead||dist(+p.x,+p.y,me.x,me.y)>420)continue;","for(const[k,o]of others){const p=o.p;if(p.dead||dist(+p.x,+p.y,me.x,me.y)>420||inArena(o.rx,o.ry))continue;")
rep("for(const[k,o]of others){const p=o.p;if(!p.dead&&dist(+p.x,+p.y,z.x,z.y)<120)","for(const[k,o]of others){const p=o.p;if(!p.dead&&!inArena(o.rx,o.ry)&&dist(+p.x,+p.y,z.x,z.y)<120)")
# 3 story: "back to Lumi" used the town list on every map
rep("if(S.k==='talk'){let b=null,bd=1e9;for(const n of NPC)if","if(S.k==='talk'){let b=null,bd=1e9;for(const n of NPCS||[])if")
rep("return b?{x:b.x,y:b.y}:null}\n if(S.map&&S.map!==MAP.id){const h=mapHop(MAP.id,S.map),p=(MAP.portals||[]).find(p=>p.to===(h||S.map));return p?{x:p.x,y:p.y}:null}","return b?{x:b.x,y:b.y}:sqWay('field')}\n if(S.map&&S.map!==MAP.id)return sqWay(S.map)")
rep("function sqTarget(){","/* the portal that leads toward a map */\nfunction sqWay(to){const h=mapHop(MAP.id,to),p=(MAP.portals||[]).find(p=>p.to===(h||to));return p?{x:p.x,y:p.y}:null}\nfunction sqTarget(){")
rep("nv:q.nv?1:0,nd:q.nd?1:0}}","nv:q.nv?1:0,nd:q.nd?1:0};const C=SQC[s.sq.c];if(C&&s.sq.s>=C.steps.length)s.sq.s=C.steps.length-1}")
done()
