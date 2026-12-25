import sys
sys.path.insert(0,'tools')
s=open('handoff/drafts/mats23_draft.js').read();s=s[s.index('const MATI='):s.index('window.__mats=')].rstrip()+'\n'
open('src/js/38zp_mats.js','w').write("/* ===== v0.9.9923 pictures of the 23 materials that shared one diamond (owner 25 ธ.ค.). MATI[id]() draws in the 48x48 icon box, middle 0,0; drawIcon runs it through icOut, which adds the one outer line. ===== */\n"+s)
o=open('src/order.txt').read()
if '38zp_mats' not in o:open('src/order.txt','w').write(o.replace('js/38zo_guild2.js\n','js/38zo_guild2.js\njs/38zp_mats.js\n'))
from srcpatch import rep,done
rep("if(GA[id]){g.scale(1.08,1.08);GA[id](0);throw 0}","if(MATI[id]){MATI[id]();throw 0}if(GA[id]){g.scale(1.08,1.08);GA[id](0);throw 0}")
rep("VER='0.9.9922',NEWSD='25 ธ.ค.',NEWSN=189;","VER='0.9.9923',NEWSD='25 ธ.ค.',NEWSN=190;")
rep("โล่เหล็กเปลี่ยนเป็นลายหัวใจ'];","โล่เหล็กเปลี่ยนเป็นลายหัวใจ','🧺 วัตถุดิบ 23 ชิ้นมีรูปของตัวเองแล้ว เช่น ไข่มุกดำ กุญแจทองแดงเก่า ขนนกพายุ เขี้ยวอสนี'];")
done()
