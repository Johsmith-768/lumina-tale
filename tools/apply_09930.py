# v0.9.930 peak loads without the flat-green flash (owner): flower/tuft stamps (cached sprites) make tile bakes much faster; a 0.3× preview of the whole meadow (PKM.PV) is shown for tiles not baked yet. Direct edit of 22f_peak.js.
import os,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');sys.path.insert(0,R+'/tools')
from srcpatch import rep,done
rep("const VER='0.9.929',NEWSD='20 ธ.ค.',NEWSN=83;","const VER='0.9.930',NEWSD='22 ธ.ค.',NEWSN=84;")
rep("และผีเสื้อเรืองแสงมากขึ้น'];","และผีเสื้อเรืองแสงมากขึ้น','ยอดเขาสายลมโหลดเร็วขึ้น ไม่มีจอเขียวตอนเข้าแมพแล้ว'];")
done()
