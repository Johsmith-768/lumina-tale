# v0.9.934 letters from the townsfolk + letters to your future self. New file src/js/38e_letters.js (written directly, in order.txt after 38d), hooks below.
import os,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');sys.path.insert(0,R+'/tools')
from srcpatch import rep,done
rep("const VER='0.9.933',NEWSD='22 ธ.ค.',NEWSN=86;","const VER='0.9.934',NEWSD='22 ธ.ค.',NEWSN=87;")
rep("และบางที อาจมีใครบางคนมาช่วย'];","และบางที อาจมีใครบางคนมาช่วย','💌 ชาวเมืองเขียนจดหมายหาคุณได้แล้ว: ลูมิ ช่างตีบวก ป้าพยาบาล… และจดหมายที่ไม่ลงชื่อ · เขียนถึงตัวเองในอนาคตได้ด้วย เปิดอ่านในอีก 7, 30 หรือ 100 วัน (☰ → จดหมาย)'];")
rep("ml:Array.isArray(me.ml)?me.ml.slice(-50):[],","ml:Array.isArray(me.ml)?mlTrim(me.ml):[],nml:nmSer(),")
rep("me.ml=me.ml.slice(-50);save(true);mailBar(true);return true}","me.ml=mlTrim(me.ml);save(true);mailBar(true);return true}")
rep("if(m.got&&t-(m.at||0)>ML_KEEP)continue;L.push(Object.assign({from:'ระบบ'}","if(m.got&&!m.fv&&t-(m.at||0)>ML_KEEP)continue;L.push(Object.assign({from:'ระบบ'}")
rep("family=Mitr:wght@400;500;600&display=swap","family=Mitr:wght@400;500;600&family=Mali:wght@500;600&family=Charmonman:wght@700&display=swap")
rep("else if(a==='ahst'){","else if(a==='nmall'||a==='nmfut'){msg=nmGm(a)}else if(a==='ahst'){")
rep("ถ้าเปิดโหมดอมตะ จะไม่โดนตะครุบ</p>`+","ถ้าเปิดโหมดอมตะ จะไม่โดนตะครุบ</p>`+H('💌 จดหมายชาวเมือง')+`<div ${row}><button data-gma=\"nmall\">ส่งทดสอบ 4 แบบ</button><button data-gma=\"nmfut\">เปิดจดหมายที่ฝากไว้ตอนนี้</button></div>`+")
rep("(d.mlo||d.mlc||d.mlb||d.mlall)&&mailClick(d)","(d.mlo||d.mlc||d.mlb||d.mlall||d.mlt||d.mlw||d.mld||d.mls||d.mlf)&&mailClick(d)")
done()
