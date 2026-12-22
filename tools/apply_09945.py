# v0.9.945 six mysterious wings (src/js/26b_wings6.js, items group wings6). GM spawn only.
import os,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');sys.path.insert(0,R+'/tools')
from srcpatch import rep,done
rep("const VER='0.9.944',NEWSD='23 ธ.ค.',NEWSN=99;","const VER='0.9.945',NEWSD='23 ธ.ค.',NEWSN=100;")
rep("เพื่อนมองเห็นไพค์แล้ว'];","เพื่อนมองเห็นไพค์แล้ว','🪽 มีคนเห็นเงาปีกแปลกตาหกคู่บินผ่านฟ้าลูมินา… ยังไม่มีใครรู้ว่ามาจากไหน'];")
# faint line around wings: the layer kept old pixels just outside the cleared part
rep("q.clearRect(0,0,pw,ph);q.setTransform(ks,0,0,ks,-X0*ks,-Y0*ks);q.rotate(rot)","q.clearRect(0,0,pw+4,ph+4);q.save();q.beginPath();q.rect(0,0,pw,ph);q.clip();q.setTransform(ks,0,0,ks,-X0*ks,-Y0*ks);q.rotate(rot)")
rep("else{const G=g;g=q;try{W.draw(t,far)}finally{g=G}}","else{const G=g;g=q;try{W.draw(t,far)}finally{g=G}}q.restore();")
done()
