# v0.9.50: item data moved to src/data/items.json (tools/extract_items.js, run once) + 10 full helmets (src/js/17b_helmets10.js, items group helmets10)
import sys;sys.path.insert(0,'tools')
from srcpatch import rep,done
# helmet hides hair, face, hats and face accessories; a skin item (o.skn) still wins
rep("function drawChar0(c,o,t){SKO=o;const SK=","function drawChar0(c,o,t){SKO=o;const HZK=!(o.skn&&SKN[o.skn])&&typeof o.hv==='string'&&HMZ[o.hv]||null,SK=")
rep("if(!(SK&&SK.full))cHair(o,true);","if(!(SK&&SK.full)&&!HZK)cHair(o,true);")
rep("if(!(SK&&SK.full)&&c!=='as'&&c!=='gx'){cFace(c,o,t)}","if(!(SK&&SK.full)&&!HZK&&c!=='as'&&c!=='gx'){cFace(c,o,t)}")
rep("if(SK){if(!SK.full)cHair(o,false);SK.head(t)}else{","if(HZK){if(o.hrf>=7)glowOn(o.hrf|0,t);HZK(t);if(o.hrf>=7)glowOff();if(o.hrf>=10)hatSparks(o.hrf|0,t)}else if(SK){if(!SK.full)cHair(o,false);SK.head(t)}else{")
rep("if(!(SK&&SK.full)){if(o.ey||o.mo)cFaceAcc(o);","if(!(SK&&SK.full)&&!HZK){if(o.ey||o.mo)cFaceAcc(o);")
# icon: the helmet on a bare head
rep("case'ribbon':case'bandana':case'cap':case'crown':if(I.hv&&HY[I.hv])","case'ribbon':case'bandana':case'cap':case'crown':if(I.hv&&HMZ[I.hv]){g.scale(.92,.92);g.translate(-2,50);g.beginPath();g.arc(0,-42,11,0,7);g.fillStyle='#ffe2cc';g.fill();HMZ[I.hv](0)}else if(I.hv&&HY[I.hv])")
# where to get them: crafter (coin exchange monthly / prism craft)
rep("CRR.push(['xh_abyss',",open('tools/v0950_crr.txt').read()+"CRR.push(['xh_abyss',")
rep("const VER='0.9.49',NEWSD='12 ธ.ค.',NEWSN=35;","const VER='0.9.50',NEWSD='12 ธ.ค.',NEWSN=36;")
rep("ดูได้ที่หน้าสถานะ'];","ดูได้ที่หน้าสถานะ','⛑️ หมวกปิดหัวใหม่ 10 แบบ (Lv100): สุริยะ · อเวจีมรณะ · ไวเวิร์นเพลิง · จักรกลอีจิส · เขาแพะเหล็ก · โชกุนอสูร · เซราฟผู้พิพากษา · พรานพงไพร · เหล็กยักษ์ · ฮู้ดผู้ทอดารา แลกเหรียญหรือทำได้ที่ช่างประดิษฐ์'];")
done()
