import sys
sys.path.insert(0,'tools')
o=open('src/order.txt').read()
if '25u_gear_art2' not in o:open('src/order.txt','w').write(o.replace('js/25t_gear_art.js\n','js/25t_gear_art.js\njs/25u_gear_art2.js\n'))
d=open('handoff/drafts/gear2_draft.js').read();d=d[d.index('\n')+1:]
open('src/js/25u_gear_art2.js','w').write("/* ===== v0.9.9916 own art of the other 32 armour pieces: armour 12, capes 11, boots 9 (first six: 25t). Used for the bag icon and on the smith's anvil. Box ±22, GA[id] = t => draw. A new piece of armour needs its own GA entry too. ===== */\n"+d)
from srcpatch import rep,done
rep("The other 32 still use the shared shapes (iconArmor, iconCape, iconShoes).","The other 32: 25u.")
rep("VER='0.9.9915',NEWSD='25 ธ.ค.',NEWSN=177;","VER='0.9.9916',NEWSD='25 ธ.ค.',NEWSN=178;")
rep("เจ้าของเกมส่งคืนทางจดหมายได้แล้ว'];","เจ้าของเกมส่งคืนทางจดหมายได้แล้ว','🧥 เกราะ ผ้าคลุม รองเท้าอีก 32 ชิ้นได้ภาพใหม่ ครบทุกชิ้นแล้ว ไม่ซ้ำแบบกันเลย'];")
done()
