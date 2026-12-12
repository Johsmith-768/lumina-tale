# v0.9.58: invisible floating joystick on touch screens (src/js/32b_joystick.js)
import sys;sys.path.insert(0,'tools')
from srcpatch import rep,done
rep("cv.addEventListener('pointerdown',e=>{if(!me||me.dead)return;cv.setPointerCapture&&cv.setPointerCapture(e.pointerId);","cv.addEventListener('pointerdown',e=>{if(!me||me.dead)return;joyDown(e);try{cv.setPointerCapture(e.pointerId)}catch(_){}")
# a second finger can tap things, but only the joystick finger moves the hero
rep(" if(me.cast){me.cast=null;toast('ยกเลิกการร่าย')}{const tn=now();if(me.at&&me.lk"," if(JS&&JS.on&&JS.id!==e.pointerId)return;if(me.cast){me.cast=null;toast('ยกเลิกการร่าย')}{const tn=now();if(me.at&&me.lk")
rep("cv.addEventListener('pointermove',e=>{if(!hold","cv.addEventListener('pointermove',e=>{if(joyMove(e))return;if(!hold")
rep("addEventListener('pointerup',()=>hold=false);addEventListener('pointercancel',()=>hold=false);","addEventListener('pointerup',e=>{hold=false;joyUp(e)});addEventListener('pointercancel',e=>{hold=false;joyUp(e)});")
rep("function updMe(dt){if(me&&!me.dead){","function updMe(dt){if(me&&!me.dead){joyTick();")
# settings
rep("โชว์ตัวเลขของเพื่อน: ${DNO.o?'เปิด':'ปิด'}</button></div>`+`<p style=\"margin:12px 0 6px\"><b>เสียง</b></p>","โชว์ตัวเลขของเพื่อน: ${DNO.o?'เปิด':'ปิด'}</button></div><p style=\"margin:12px 0 6px\"><b>การควบคุม (จอสัมผัส)</b></p><div class=\"ia\" style=\"gap:6px\"><button data-joy=\"1\" class=\"${JOYON?'sel':''}\" style=\"flex:1\">อนาล็อกเมื่อแตะแล้วลาก: ${JOYON?'เปิด':'ปิด'}</button></div><p class=\"note\" style=\"margin:4px 0 0\">เปิด: แตะสั้นๆ ใช้เหมือนเดิม · แตะพื้นแล้วลาก = เดินตามทิศที่ลาก ปล่อยนิ้วแล้วหยุด · ปิด: ลากแล้วเดินตามนิ้วแบบเดิม</p>`+`<p style=\"margin:12px 0 6px\"><b>เสียง</b></p>")
rep("else if(d.dno){DNO[d.dno]=DNO[d.dno]?0:1;","else if(d.joy){JOYON=!JOYON;try{localStorage.setItem('lumina-joy',JOYON?'1':'0')}catch(e){}joyUp();soundUI()}\n else if(d.dno){DNO[d.dno]=DNO[d.dno]?0:1;")
rep("<b>การเล่น</b> แตะพื้นเพื่อเดิน · ","<b>การเล่น</b> แตะพื้นเพื่อเดิน (หรือแตะแล้วลากเป็นอนาล็อก) · ")
rep("const VER='0.9.57',NEWSD='13 ธ.ค.',NEWSN=43;","const VER='0.9.58',NEWSD='13 ธ.ค.',NEWSN=44;")
rep("มังกรดาราอนันต์)'];","มังกรดาราอนันต์)','🕹️ อนาล็อกล่องหน (มือถือ): แตะพื้นแล้วลาก = เดินตามทิศ ปล่อยนิ้วหยุด แตะสั้นๆ ใช้เหมือนเดิม · ปิดได้ใน ☰ → ตั้งค่า'];")
done()
