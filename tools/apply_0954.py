# v0.9.54: LUK 99 → drops +10% (relative). Drops are already rolled on each participant's own client (rollDrops in the kill path), so the bonus is per player.
import sys;sys.path.insert(0,'tools')
from srcpatch import rep,done
rep("function rollDrops(T,x,y,ex){for(const[id,ch]of T.dr||[])if(IT[id]&&R()<ch*gmDropK()*(ex&&IT[id].k==='card'?2:1))","function rollDrops(T,x,y,ex){const lk=me&&me.st&&me.st.luk>=99?1.1:1;for(const[id,ch]of T.dr||[])if(IT[id]&&R()<ch*gmDropK()*lk*(ex&&IT[id].k==='card'?2:1))")
rep("'luk','🍀','CRIT +5 · คริติคอลแรงขึ้น (x1.4 → x1.5)'","'luk','🍀','CRIT +5 · คริแรงขึ้น (x1.4 → x1.5) · ดรอปไอเทมดีขึ้น 10%'")
rep("const VER='0.9.53',NEWSD='12 ธ.ค.',NEWSN=39;","const VER='0.9.54',NEWSD='12 ธ.ค.',NEWSN=40;")
rep("'📱 หน้าเลือกตัวละครพอดีจอมือถือ ไม่ต้องเลื่อน'];","'📱 หน้าเลือกตัวละครพอดีจอมือถือ ไม่ต้องเลื่อน','🍀 LUK พื้นฐาน 99: โอกาสดรอปไอเทมดีขึ้น 10% (นับเฉพาะของที่คุณได้เอง)'];")
done()
