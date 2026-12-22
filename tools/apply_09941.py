# v0.9.941 bug fixes after the 3rd job release.
import os,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');sys.path.insert(0,R+'/tools')
from srcpatch import rep,done
rep("const VER='0.9.940',NEWSD='22 ธ.ค.',NEWSN=95;","const VER='0.9.941',NEWSD='22 ธ.ค.',NEWSN=96;")
rep("สกินไผ่หยกกลายเป็นเทพกระบี่บัวหยก'];","สกินไผ่หยกกลายเป็นเทพกระบี่บัวหยก','🔧 แก้บั๊กปรมาจารย์กระบี่: เปลี่ยนสีผมที่ช่างทำผมแล้วเห็นผลจริง · ฝึกสกิลกระบี่เหินฟ้าแล้วแรงขึ้นจริง · คอมโบข้ามสกิลที่ยังไม่พร้อมทันที'];")
# 1 flying swords ignored skill mastery (they hit outside exec, where CPK is 1). 2 they kept attacking while driving a robot
rep("if(!jyArm(me)||stunned(t))return;const c=me.at","if(!jyArm(me)||stunned(t)||me.lfk||me.sit)return;const c=me.at")
rep("const d=pd(m,20+4*l);me.jmFi","const d=pd(m,(20+4*l)*skmK('jmf'));me.jmFi")
# 3 salon preview showed silver (or the wrong colour) and a paid colour change was invisible under the silver hair
rep("hair:HAIR[hairSel.hr],hs:hairSel.hs},1000)","hair:HAIR[hairSel.hr],hs:hairSel.hs,jh:me.jmh||hairSel.hr!==me.hr?1:0},1000)")
rep("me.z-=cost;me.hr=hairSel.hr;","me.z-=cost;if(me.c==='jm'&&hairSel.hr!==me.hr)me.jmh=1;me.hr=hairSel.hr;")
# 4 title screen forgot the player's own hair colour
rep("ax:axOf(s),skn:sknOf(s)}}","ax:axOf(s),skn:sknOf(s),jh:s.jmh?1:0}}")
# 5 after-images of the dash had the wrong hair colour
rep("chT:0,emo:0,jyA:null}),t)","chT:0,emo:0,jyA:null},o.c==='jm'&&!o.skn&&!o.jh?{hair:JMHAIR}:null),t)")
# 6 combos waited 1.5 s and repeated the same message for a skill on its own cooldown
rep("if(!s||!l||me.sp<SV(s.sp,l)){skip();return}","if(!s||!l||me.sp<SV(s.sp,l)||(JYCD[id]&&(me[JYCD[id][0]]||0)>t+1200)||((id==='jyp'||id==='jmu')&&(me.jyS|0)<4)){skip();return}")
# 7 text
rep("'ถอดโล่ก่อน จอมยุทธใช้กระบี่มือเดียว'","`ถอดโล่ก่อน ${CLS[me.c].n}ใช้กระบี่มือเดียว`")
done()
