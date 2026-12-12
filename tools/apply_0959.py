# v0.9.59 (part 2): Gale Canyon map wiring (module src/js/25b_canyon.js, data groups canyon in mobs.json/items.json)
import sys;sys.path.insert(0,'tools')
from srcpatch import rep,done
rep("if(MAP.id==='mfactory'){mfProps(t);fqMarks(t)}","if(MAP.id==='mfactory'){mfProps(t);fqMarks(t)}if(MAP.id==='canyon')cnProps(t);")
# warp unlock + save sanitising lists
rep("['forest','desert','dungeon','cathedral','icecastle','volcano','abyss','starfall','mfactory']","['forest','desert','dungeon','cathedral','icecastle','canyon','volcano','abyss','starfall','mfactory']",3)
rep("L={abyss:80,forest:14,desert:19,dungeon:25,cathedral:34,icecastle:40,volcano:70,","L={abyss:80,forest:14,desert:19,dungeon:25,cathedral:34,icecastle:40,canyon:56,volcano:70,")
rep("const VSMAPS=['field','forest','desert','dungeon','cathedral','icecastle','volcano',","const VSMAPS=['field','forest','desert','dungeon','cathedral','icecastle','canyon','volcano',")
rep("const ALBM=['field','forest','desert','dungeon','cathedral','icecastle','volcano',","const ALBM=['field','forest','desert','dungeon','cathedral','icecastle','canyon','volcano',")
rep("const ALBB={field:[{hpP:2},'al_field','นักสะสมแห่งทุ่ง','MaxHP +2%'],","const ALBB={field:[{hpP:2},'al_field','นักสะสมแห่งทุ่ง','MaxHP +2%'],canyon:[{agi:1,atkP:1},'al_canyon','ผู้ท้าลมหุบผา','AGI +1 · ATK +1%'],")
rep("const VER='0.9.58',NEWSD='13 ธ.ค.',NEWSN=44;","const VER='0.9.59',NEWSD='13 ธ.ค.',NEWSN=45;")
rep("ปิดได้ใน ☰ → ตั้งค่า'];","ปิดได้ใน ☰ → ตั้งค่า','🏜️ แมพใหม่ หุบผาวายุ (Lv56–70) ระหว่างปราสาทน้ำแข็งกับภูเขาไฟ: แพะหินผา · ภูตลมพ่นใบมีด (ยิงไกล) · ตัวนิ่มหินกลิ้ง · อินทรีพายุ · มินิบอสราชันตัวนิ่มหินผา · การ์ดใหม่ 5 ใบ','🎨 มอนทุกตัวเหลือเส้นขอบดำแค่ขอบนอก ดูสะอาดตาขึ้น'];")
done()
