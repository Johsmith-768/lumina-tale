import sys
sys.path.insert(0,'tools')
o=open('src/order.txt').read()
if '38zs_prol' not in o:open('src/order.txt','w').write(o.replace('js/38zr_blessing.js\n','js/38zr_blessing.js\njs/38zs_prologue.js\n'))
from srcpatch import rep,done
rep("if(k==='new'){$('#sxHave').hidden=!sxFirst();","if(k==='new'){if(!prlSeen())prlShow(1);$('#sxHave').hidden=!sxFirst();")
rep("['jr','📖','บันทึก'],['ny'","['jr','📖','บันทึก'],['prl','🌌','บทนำ'],['ny'")
rep("else if(a==='jr')jrUI();","else if(a==='jr')jrUI();else if(a==='prl')prlShow(0);")
rep('<button data-sx="help">📖 วิธีเล่น</button>','<button data-sx="help">📖 วิธีเล่น</button><button data-sx="prl">🌌 ดูบทนำ</button>')
rep("else if(k==='help'){sxMenu=false;","else if(k==='prl'){sxMenu=false;renderSlots();prlShow(0)}else if(k==='help'){sxMenu=false;")
rep("VER='0.9.9925',NEWSD='25 ธ.ค.',NEWSN=192;","VER='0.9.9926',NEWSD='25 ธ.ค.',NEWSN=193;")
rep("มิเรลลามาพร้อมขนนกกระจาย'];","มิเรลลามาพร้อมขนนกกระจาย','🌌 บทนำใหม่ 5 ภาพ เล่าที่มาของดินแดนนี้ · ขึ้นตอนสร้างตัวละครใหม่ · ดูได้ที่ ☰ เมนู › บทนำ'];")
done()
