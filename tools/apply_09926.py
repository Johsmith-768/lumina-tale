# v0.9.926 bug: a used-up item could not be taken off the hotbar (the only remove button lived in the item's inventory window, which is gone when the item runs out).
# Fix: long-press a slot and drop it anywhere outside the bar → slot cleared (any slot type). Tooltip says so; the "used up" toast tells how.
import os,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');sys.path.insert(0,R+'/tools')
from srcpatch import rep,done
rep("if(o===lp.el&&isBA(me.hot[k])){const a=me.hot[k].slice(2);endLp();baDo(a,true);return}}",
    "if(o===lp.el&&isBA(me.hot[k])){const a=me.hot[k].slice(2);endLp();baDo(a,true);return}\n   if(!o&&me.hot[k]&&!(t&&t.closest('#bar'))){me.hot[k]='';save();toast('เอาออกจากช่องลัดแล้ว');endLp();renderBar();return}}")
rep("<br><small>ลากไปวางช่องอื่นเพื่อย้าย</small>`:h?","<br><small>ลากไปวางช่องอื่นเพื่อย้าย · ลากออกนอกแถบเพื่อเอาออก</small>`:h?")
rep("'<br><small>ลากไปวางช่องอื่นเพื่อย้าย · วางบนปุ่มหน้าเพื่อย้ายไปอีกหน้า</small>'","'<br><small>ลากไปวางช่องอื่นเพื่อย้าย · วางบนปุ่มหน้าเพื่อย้ายไปอีกหน้า · ลากออกนอกแถบเพื่อเอาออก</small>'")
rep("if(!x){toast(`${I.n}หมด — ซื้อได้ที่ร้านยาในเมือง`);return}","if(!x){toast(`${I.n}หมด — ซื้อได้ที่ร้านยาในเมือง · กดค้างแล้วลากออกนอกแถบเพื่อเอาออกจากช่องลัด`);return}")
rep("const VER='0.9.925',NEWSD='20 ธ.ค.',NEWSN=80;","const VER='0.9.926',NEWSD='20 ธ.ค.',NEWSN=81;")
rep("ลองแอบฟังดูสิ'];","ลองแอบฟังดูสิ','แก้บั๊ก: ไอเทมที่หมดแล้วเอาออกจากช่องลัดไม่ได้ · ตอนนี้กดค้างที่ช่องแล้วลากออกนอกแถบเพื่อเอาออกได้ทุกช่อง'];")
done()
