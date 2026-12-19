# v0.9.84 Nilwan Forest: Lumi (rest point) + Lumina flag moved into the Moonlight Butterfly Garden,
# and Lumi's warp to the forest now lands inside the garden (MAPS.forest.kwa). The forest entrance (arrive) is unchanged.
import os,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
sys.path.insert(0,R+'/tools')
from srcpatch import rep,done
rep("const A=M.arrive,side=A.x<400;KOUT[M.id]={n:'ลูมิ (จุดพัก)',k:'kout',x:side?A.x+60:A.x+95,y:side?A.y-95:A.y-15,",
    "const A=M.arrive,side=A.x<400,G=M.garden;KOUT[M.id]={n:'ลูมิ (จุดพัก)',k:'kout',x:G?G.x+90:side?A.x+60:A.x+95,y:G?G.y+62:side?A.y-95:A.y-15,")
rep("me.lw=w[0];save(true);closeDlg();const A=MAPS[w[0]].arrive;warp(w[0],A.x+R()*60-30,A.y)}",
    "me.lw=w[0];save(true);closeDlg();const A=MAPS[w[0]].kwa||MAPS[w[0]].arrive;warp(w[0],A.x+R()*60-30,A.y)}")
rep("MAPS.forest.garden={x:1200,y:1200,r:210};","MAPS.forest.garden={x:1200,y:1200,r:210};MAPS.forest.kwa={x:1200,y:1320};")
rep("const VER='0.9.83',NEWSD='19 ธ.ค.',NEWSN=67;","const VER='0.9.84',NEWSD='19 ธ.ค.',NEWSN=68;")
rep("มอนสเตอร์เข้ามาไม่ได้'];","มอนสเตอร์เข้ามาไม่ได้','ป่านิลวัน: ลูมิ (จุดพัก) และธงลูมินาย้ายเข้าไปอยู่ในสวนผีเสื้อแล้ว วาร์ปไปป่านิลวันจะโผล่ในสวนเลย'];")
done()
