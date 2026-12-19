# v0.9.77 weapon stances: src/js/25g_stances.js (from tools/stance_draft.js). 13_draw_chars: poseOf → poseOf0, cWeapon → cWeapon0
# (the new file wraps both), bow string pull reads CPZ.pull. tsword gets a signature look so its two-handed stance reaches other players.
import sys;sys.path.insert(0,'tools')
from srcpatch import rep,done
p='src/js/13_draw_chars.js';s=open(p).read()
A="const pull=a?Math.sin(a*Math.PI)*-7:0;";assert s.count(A)==3
s=s.replace(A,"const pull=CPZ&&CPZ.pull!=null?CPZ.pull:a?Math.sin(a*Math.PI)*-7:0;")
for a,b in [("function cWeapon(wt,o,t,c){","function cWeapon0(wt,o,t,c){"),("function poseOf(o,t,wt,c){","function poseOf0(o,t,wt,c){")]:
    assert s.count(a)==1;s=s.replace(a,b)
open(p,'w').write(s)
rep("const VER='0.9.76',NEWSD='19 ธ.ค.',NEWSN=60;","const VER='0.9.77',NEWSD='19 ธ.ค.',NEWSN=61;")
rep("ได้หน้าตาเฉพาะของตัวเอง'];","ได้หน้าตาเฉพาะของตัวเอง','ท่าถืออาวุธใหม่ เห็นแขนและศอกชัด: กาตาร์สวมสองมือ · ธนูง้างสายพร้อมลูกธนู · ดาบสองมือและค้อนใหญ่พาดบ่า จับสองมือ · ไม้เท้าตั้งตรง ชูขึ้นตอนร่าย'];")
done()
# step 2: skip the hidden back arm while a stance is active (rotating it forward was slow on some outfits, and it is covered anyway)
import sys;sys.path.insert(0,'tools')
from srcpatch import rep as rep2,done as done2
rep2(" /* back arm */\n g.save();g.translate(-8.4,-31);"," /* back arm (not drawn while a weapon stance draws both arms itself) */\n if(!(PZ&&PZ.st)){g.save();g.translate(-8.4,-31);")
rep2("cF(CSK,-3,12,3,18);cAccH(o,t);g.restore();\n if(SK)SK.torso","cF(CSK,-3,12,3,18);cAccH(o,t);g.restore()}\n if(SK)SK.torso")
done2()
