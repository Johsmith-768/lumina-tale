# v0.9.956 every monster in the map gets the card line (fOut: thin outer line, soft inner lines, glows and smoke keep their colour).
import os,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');sys.path.insert(0,R+'/tools')
from srcpatch import rep,done
rep("const VER='0.9.955',NEWSD='23 ธ.ค.',NEWSN=110;","const VER='0.9.956',NEWSD='23 ธ.ค.',NEWSN=111;")
rep("เดิมได้การ์ดราชาหมีเห็ดแทน'];","เดิมได้การ์ดราชาหมีเห็ดแทน','✏️ มอนสเตอร์ทุกตัวในแมพใช้ลายเส้นแบบเดียวกับบนการ์ดแล้ว ขอบบางคมขึ้น ควันและประกายไฟเห็นเป็นสีจริง'];")
rep("const GH=GHK.has(T.dv),DR=","const GH=!window.__oldln,DR=")
rep("/* GHK: art keys drawn with fOut's thin outer line (38j) */","/* GHK: art keys of the redrawn monsters (38j…38o): wider mini box, soft core glow. Since v0.9.956 every monster is drawn with fOut's thin outer line; window.__oldln=1 shows the old ring (tests only) */")
done()
