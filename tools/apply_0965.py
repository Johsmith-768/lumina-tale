# v0.9.65: living scenery (new src/js/22b_scenery_life.js): trees/bushes sway in gusting wind, tall trees turn
# see-through while the hero is behind them, cached grass tufts that bend, drifting cloud shadows, falling
# leaves/petals in front (high graphics). Grass/forest maps; settings ☰ → ตั้งค่า → ฉากเคลื่อนไหว (lumina-scn).
import sys;sys.path.insert(0,'tools')
from srcpatch import rep,done
rep("function drawDeco(d){if(DANIM[d.k])","function drawDeco0(d){if(DANIM[d.k])")
# grass tufts sit on the ground layer (under skill rings), cloud shadows over the ground before objects
rep("function drawGround(t){\n","function drawGround(t){\n scnTufts(t);\n")
rep(" const Ls=[];for(const d of deco)if(vis(d.x,d.y))Ls.push([d.y,()=>drawDeco(d)]);"," scnClouds(t);\n const Ls=[];for(const d of deco)if(vis(d.x,d.y))Ls.push([d.y,()=>drawDeco(d)]);")
rep("PF.p=pt0;try{draw0()}catch(e){","PF.p=pt0;try{draw0();scnLeaves()}catch(e){")
# settings
rep("ถ้ามือถือกระตุกให้ลดลง</p>",
    "ถ้ามือถือกระตุกให้ลดลง</p><p style=\"margin:12px 0 6px\"><b>ฉากเคลื่อนไหว</b></p><div class=\"ia\" style=\"gap:6px\"><button data-scn=\"on\" class=\"${SCN.on?'sel':''}\" style=\"flex:1\">ลม หญ้า เงาเมฆ: ${SCN.on?'เปิด':'ปิด'}</button></div><div class=\"ia\" style=\"gap:6px;margin-top:6px\"><button data-scn=\"lf\" class=\"${SCN.lf?'sel':''}\" style=\"flex:1\">ใบไม้ปลิว: ${SCN.lf?'เปิด':'ปิด'}</button></div><p class=\"note\" style=\"margin:4px 0 0\">ต้นไม้ไหวตามลม หญ้าเป็นกอ เงาเมฆลอยผ่าน (ทุ่งหญ้าและป่า) · ใบไม้ปลิวเฉพาะกราฟิกสูง · กราฟิกต่ำปิดทั้งหมด · ต้นไม้จางลงเมื่อเดินไปข้างหลังเปิดเสมอ</p>")
rep(" else if(d.dno){"," else if(d.scn){SCN[d.scn]=SCN[d.scn]?0:1;scnSave();soundUI()}\n else if(d.dno){")
rep("const VER='0.9.64',NEWSD='14 ธ.ค.',NEWSN=50;","const VER='0.9.65',NEWSD='17 ธ.ค.',NEWSN=51;")
rep("แตะกล่องอัปเดตเพื่อดูประวัติ'];","แตะกล่องอัปเดตเพื่อดูประวัติ','ฉากมีชีวิต: ต้นไม้ไหวตามลม หญ้าเป็นกอ เงาเมฆลอยผ่าน ใบไม้ปลิว · ต้นไม้จางลงเมื่อเดินไปข้างหลัง · ปิดได้ที่ ตั้งค่า → ฉากเคลื่อนไหว'];")
done()
