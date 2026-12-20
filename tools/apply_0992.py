# v0.9.92 ดาบขนนกอรุณ lu_sword (mysterious unique 1H sword): items.json group lumina_sword, code in src/js/35c_lumina_set.js (WSX.lu_sword sgFeather, luswProc, MFX.lusw).
# der: luas multiplies attack delay; when the delay is at the 250 ms cap, luas becomes ATK %. Proc chained after msProc in the normal-hit card procs.
import os,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');sys.path.insert(0,R+'/tools')
from srcpatch import rep,done
rep("const dm=(wt==='sword'&&act(p,'thq')?.7:1)*(act(p,'adrn')?.7:1),","const dm=(wt==='sword'&&act(p,'thq')?.7:1)*(act(p,'adrn')?.7:1)*(1-(eb.luas||0)/100),")
rep("(1+((eb.atkP||0)+act(p,'pwt')+(X9.str?5:0))/100)","(1+((eb.atkP||0)+act(p,'pwt')+(X9.str?5:0)+(eb.luas&&draw<250?eb.luas:0))/100)")
rep("ac('acM','fball','f','Meteor')||msProc(m,e)}","ac('acM','fball','f','Meteor')||msProc(m,e)||luswProc(m,e)}")
rep("const VER='0.9.91',NEWSD='20 ธ.ค.',NEWSN=74;","const VER='0.9.92',NEWSD='20 ธ.ค.',NEWSN=75;")
rep("ยังไม่มีใครรู้ว่าจะหาได้จากที่ไหน'];","ยังไม่มีใครรู้ว่าจะหาได้จากที่ไหน','บางคนบอกว่าเคยเห็นดาบสีขาวทองที่มีผีเสื้อแสงบินวนรอบ… \"ดาบขนนกอรุณ\"'];")
done()
