# v0.9.76 looks match icons (owner: ทำเลย ก ข ค): new src/js/25f_look_fix.js (crown variants HY.crown_stone/star/levi, HY.dhorn,
# sgBall/sgHam signature looks for mace/chain/w4mac/hammer, signature looks for the 6 Lv65 cg_* weapons). Icons of built-in hat looks
# are now drawn from the hat art itself (drawHeadNew), so a hat icon is always what you wear.
import sys;sys.path.insert(0,'tools')
from srcpatch import rep,done
rep("else if(I.hv&&HY[I.hv]){g.scale(1.05,1.05);g.translate(-2,46);g.beginPath();g.arc(0,-42,11,0,7);g.fillStyle='#ffe2cc';g.fill();g.lineWidth=1.2;g.strokeStyle=OL;g.stroke();HY[I.hv](0)}",
    "else if(I.hv&&(HY[I.hv]||HVS.includes(I.hv))){g.scale(1.05,1.05);g.translate(-2,46);g.beginPath();g.arc(0,-42,11,0,7);g.fillStyle='#ffe2cc';g.fill();g.lineWidth=1.2;g.strokeStyle=OL;g.stroke();drawHeadNew(I.hv,0)}")
rep("const VER='0.9.75',NEWSD='19 ธ.ค.',NEWSN=59;","const VER='0.9.76',NEWSD='19 ธ.ค.',NEWSN=60;")
rep("อาวุธเกล็ดมังกรแรงขึ้น'];","อาวุธเกล็ดมังกรแรงขึ้น','หน้าตาอุปกรณ์ตรงกับไอคอนแล้ว: มงกุฎหิน มงกุฎดารา มงกุฎลีไวอาธาน หมวกเขามังกร หมวกกะโหลกราชันย์ · กระบองและค้อนธรรมดา · อาวุธ Lv65 หุบผาวายุ ได้หน้าตาเฉพาะของตัวเอง'];")
done()
