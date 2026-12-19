# v0.9.79: (8) hit-3 body pose never showed — the look objects given to drawPlayer did not carry h3P (h3Play sets me.h3P / o.h3P).
# Now own + remote look objects pass h3P, so h3Pose (sword spin, mace hop, katar dash …) plays; katar stance uses it for the two-handed hit 3.
import sys;sys.path.insert(0,'tools')
from srcpatch import rep,done
rep("atkA:me.atkA,name:","atkA:me.atkA,h3P:me.h3P,name:")
rep("atkA:o.atkA,name:","atkA:o.atkA,h3P:o.h3P,name:")
rep("const n=o.stN!=null?o.stN:Math.floor((o.atkA||0)/97)%3,","const n=o.stN!=null?o.stN:o.h3P&&t-o.h3P.t<420?2:Math.floor((o.atkA||0)/97)%2,")
rep("const VER='0.9.78',NEWSD='19 ธ.ค.',NEWSN=62;","const VER='0.9.79',NEWSD='19 ธ.ค.',NEWSN=63;")
rep("ถือในมือหน้าตาเหมือนไอคอน'];","ถือในมือหน้าตาเหมือนไอคอน','แก้บั๊ก: ท่าตีจังหวะ 3 (ดาบหมุน ค้อนกระโดดทุบ กาตาร์พุ่ง ฯลฯ) ไม่แสดงบนตัวละคร ตอนนี้แสดงแล้ว · กาตาร์จังหวะ 3 ต่อยสองมือพร้อมกันตรงจังหวะ'];")
done()
