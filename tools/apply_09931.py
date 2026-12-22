# v0.9.931 friendlier solo/online messages (owner "2"): "โหมดเล่นคนเดียว" everywhere; details behind a tap; reason depends on where the game runs (GitHub Pages = connection failed, Claude link = owner-only + public link).
import os,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');sys.path.insert(0,R+'/tools')
from srcpatch import rep,done
rep("const VER='0.9.930',NEWSD='22 ธ.ค.',NEWSN=84;","const VER='0.9.931',NEWSD='22 ธ.ค.',NEWSN=85;")
rep("'ยอดเขาสายลมโหลดเร็วขึ้น ไม่มีจอเขียวตอนเข้าแมพแล้ว'];","'ยอดเขาสายลมโหลดเร็วขึ้น ไม่มีจอเขียวตอนเข้าแมพแล้ว','ข้อความโหมดเล่นคนเดียว/ออนไลน์อ่านง่ายขึ้น'];")
rep('<button class="lbOff" id="lbOff" data-sx="lhelp" hidden><b>🔌 ลิงก์นี้เล่นออนไลน์ได้เฉพาะเจ้าของเกม</b><small>ตอนนี้เล่นคนเดียว · แตะดูรายละเอียด</small></button>',
    '<button class="lbOff" id="lbOff" data-sx="lhelp" hidden><b>🎮 โหมดเล่นคนเดียว</b><small>เล่นได้ครบทุกอย่าง · แตะดูรายละเอียด</small></button>')
rep("setNet('เล่นคนเดียว<br><span style=\"opacity:.75\">ลิงก์นี้เล่นออนไลน์ได้เฉพาะเจ้าของเกม</span>');return}","setNet('โหมดเล่นคนเดียว');return}")
rep("roomOK===false?'เล่นคนเดียว (ไม่ได้เชื่อมต่อ)':","roomOK===false?'🎮 โหมดเล่นคนเดียว':")
rep("""const OFFH=`<div class="lbDh">เล่นออนไลน์<button data-sx="lclose">ปิด</button></div><div class="lbDb" style="line-height:1.6"><b>ลิงก์นี้เล่นออนไลน์ได้เฉพาะเจ้าของเกม</b><br>ระบบออนไลน์ของ Claude เปิดให้เฉพาะเจ้าของลิงก์ คนที่เข้าผ่านลิงก์แชร์จะเล่นแบบคนเดียว ล็อกอินแล้วก็ยังต่อออนไลน์ไม่ได้<br><br>เล่นคนเดียวได้ครบทุกอย่างตามปกติ เซฟเก็บไว้ในเครื่องนี้<br><span style="opacity:.75">กด "สำรอง/กู้เซฟ" เพื่อย้ายตัวละครไปเครื่องอื่น</span></div>`""",
"""const ISPUB=/github\\.io$/.test(location.hostname),PUBL='johsmith-768.github.io/lumina-tale';
const OFFH=`<div class="lbDh">🎮 โหมดเล่นคนเดียว<button data-sx="lclose">ปิด</button></div><div class="lbDb" style="line-height:1.6"><b>เล่นได้ครบทุกอย่างตามปกติ</b><br>เซฟเก็บไว้ในเครื่องนี้<br><span style="opacity:.75">กด "สำรอง/กู้เซฟ" เพื่อย้ายตัวละครไปเครื่องอื่น</span><details style="margin-top:10px"><summary style="cursor:pointer"><b>ทำไมเล่นออนไลน์ไม่ได้?</b></summary><div style="margin-top:6px">${ISPUB?'เชื่อมต่อเซิร์ฟเวอร์ไม่สำเร็จ ลองเช็กอินเทอร์เน็ต แล้วโหลดหน้านี้ใหม่':'ลิงก์นี้เปิดผ่าน Claude ซึ่งเล่นออนไลน์ได้เฉพาะเจ้าของลิงก์<br>อยากเล่นกับเพื่อน เปิดเกมที่ <b>'+PUBL+'</b>'}</div></details></div>`""")
rep("เพื่อนต้องเปิดลิงก์ที่คุณแชร์ (ล็อกอิน Claude) ถึงจะเล่นด้วยกันได้","เล่นกับเพื่อน: ส่งลิงก์ johsmith-768.github.io/lumina-tale ให้เพื่อน แล้วเข้าห้องเดียวกัน")
done()
