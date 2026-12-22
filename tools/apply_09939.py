# v0.9.939 ยาวิเศษ for testing (src/js/38g_magic_potion.js, items "magic_potion"). GM and owner only, so no public news line.
import os,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');sys.path.insert(0,R+'/tools')
from srcpatch import rep,done
rep("const VER='0.9.938'","const VER='0.9.939'")
rep("if(id==='uegg'){uEgg(x);return}","if(I.mp){mpAsk(id);return}if(id==='uegg'){uEgg(x);return}")
rep("else if(d.iuse){useItem(d.iuse);invUI()}","else if(d.iuse){useItem(d.iuse);if(dlgKind!=='mp')invUI()}")
rep(" H('อาชีพ')+`<div ${row}>"," H('🧪 ยาวิเศษ')+mpRow()+\n H('อาชีพ')+`<div ${row}>")
rep("h+=H('แจกของ (ส่งเข้ากล่องจดหมายของผู้เล่น","h+=H('🧪 ยาวิเศษสำหรับทดสอบ (เข้ากระเป๋าตัวละครนี้)')+mpRow()+H('แจกของ (ส่งเข้ากล่องจดหมายของผู้เล่น")
rep("Object.keys(IT).filter(id=>IT[id].k!=='quest').map(id=>","Object.keys(IT).filter(id=>IT[id].k!=='quest'&&!IT[id].mp).map(id=>")
rep(" case'skin':{"," case'mpot':{g.save();g.translate(0,3);g.scale(.62,.62);try{mpB(I.mp,2200)}catch(e){}g.restore();break}\n case'skin':{")
done()
