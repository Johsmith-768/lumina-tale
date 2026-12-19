# v0.9.71: new map ป่าเห็ดเรืองแสง (mushwood) Lv34-41 — src/js/25c_mushwood.js + data groups "mushwood" (mobs.json /
# items.json). Portals: Sand Crypt (top edge) ⇄ mushwood ⇄ Cursed Cathedral (east edge). Warp/visit lists, album page
# + title al_mush, music, ground props, VSMAPS.
import sys;sys.path.insert(0,'tools')
from srcpatch import rep,done
L="['forest','desert','dungeon','cathedral','icecastle','canyon','volcano','abyss','starfall','mfactory']"
N="['forest','desert','dungeon','mushwood','cathedral','icecastle','canyon','volcano','abyss','starfall','mfactory']"
rep("KWIDS="+L+",KWMIN={abyss:80,cathedral:34,","KWIDS="+N+",KWMIN={abyss:80,cathedral:34,mushwood:34,")
rep("['dungeon',1200],['cathedral',1600]","['dungeon',1200],['mushwood',1400],['cathedral',1600]")
rep("{const W="+L+",L={abyss:80,forest:14,desert:19,dungeon:25,cathedral:34,","{const W="+N+",L={abyss:80,forest:14,desert:19,dungeon:25,mushwood:34,cathedral:34,")
rep("if("+L+".includes(MAP.id))","if("+N+".includes(MAP.id))")
rep("const VSMAPS=['field','forest','desert','dungeon','cathedral',","const VSMAPS=['field','forest','desert','dungeon','mushwood','cathedral',")
rep("const ALBM=['field','forest','desert','dungeon','cathedral',","const ALBM=['field','forest','desert','dungeon','mushwood','cathedral',")
rep("mfactory:[{atkP:1,def:3},'al_mfac','นักสะสมจักรกล','ATK +1% · DEF +3']","mfactory:[{atkP:1,def:3},'al_mfac','นักสะสมจักรกล','ATK +1% · DEF +3'],mushwood:[{luk:1,hpP:1},'al_mush','นักสำรวจป่าเห็ด','LUK +1 · MaxHP +1%']")
rep(" mfactory:{bpm:132,"," mushwood:{bpm:84,lead:'triangle',lv:.08,mel:'E5 - G5 - B5 - A5 G5|E5 - - - D5 - . .|C5 - E5 - G5 - A5 -|B5 - - - - - . .|A5 - G5 - E5 - D5 -|C5 - D5 - E5 - G5 -|F#5 - E5 - D5 - B4 -|E5 - - - - - . .',ch:'Em C G D Am C D Em',arp:1},\n mfactory:{bpm:132,")
rep("if(MAP.id==='canyon')cnProps(t);","if(MAP.id==='canyon')cnProps(t);if(MAP.id==='mushwood')mwProps(t);")
rep("const VER='0.9.70',NEWSD='19 ธ.ค.',NEWSN=54;","const VER='0.9.71',NEWSD='19 ธ.ค.',NEWSN=55;")
rep("ชี้มอนหรือบอสที่ต้องล่า'];","ชี้มอนหรือบอสที่ต้องล่า','แมพใหม่ ป่าเห็ดเรืองแสง Lv 34–41: เห็ดกระโดด ผีเสื้อสปอร์ ทากเรืองแสง หมีเห็ด + มินิบอส ราชาหมีเห็ดเรืองแสง · ทางเข้าจากสุสานทราย (ขอบบน) และวิหารต้องสาป (ขอบขวา)'];")
done()
