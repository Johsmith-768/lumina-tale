# v0.9.83 Moonlight Butterfly Garden in the middle of Nilwan Forest (src/js/22c_garden.js).
# Clearing (no trees), flowers, pond, stone arch, glass-bell flowers, small glowing butterflies + fireflies.
# Inside the garden (3 s after the last hit) HP/SP regen x3 with +numbers; monsters are pushed out (host AI).
import os,shutil,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
shutil.copy('/tmp/22c_garden.js',R+'/src/js/22c_garden.js')
o=open(R+'/src/order.txt').read()
if 'js/22c_garden.js' not in o:open(R+'/src/order.txt','w').write(o.replace('js/22b_scenery_life.js\n','js/22b_scenery_life.js\njs/22c_garden.js\n'))
sys.path.insert(0,R+'/tools')
from srcpatch import rep,done
rep("||(M.boss&&dist(x,y,M.boss.x,M.boss.y)<140);","||(M.boss&&dist(x,y,M.boss.x,M.boss.y)<140)||(M.garden&&Math.hypot(x-M.garden.x,(y-M.garden.y)/.82)<M.garden.r+30);")
rep("if(MAP.id==='mushwood')mwProps(t);","if(MAP.id==='mushwood')mwProps(t);if(MAP.garden)bfgProps(t);")
rep("if(MAP&&MAP.id==='field'&&vis(SQS.x,SQS.y))Ls.push([SQS.y,()=>drawStatue(t)]);","if(MAP&&MAP.id==='field'&&vis(SQS.x,SQS.y))Ls.push([SQS.y,()=>drawStatue(t)]);if(MAP&&MAP.garden)bfgPush(Ls,t,vis);")
rep("pfm(2);tpOver(t,vis);","pfm(2);tpOver(t,vis);if(MAP.garden)bfgOver(t);else if(BFG.was)bfgHud(t);")
rep("me.hp=Math.min(D.mhp,me.hp+D.mhp*.01*dt);break}","me.hp=Math.min(D.mhp,me.hp+D.mhp*.01*dt);break}\n  bfgRegen(D,dt);")
rep("m.x=TOWN.x+(m.x-TOWN.x)*k;m.y=TOWN.y+(m.y-TOWN.y)*k}","m.x=TOWN.x+(m.x-TOWN.x)*k;m.y=TOWN.y+(m.y-TOWN.y)*k}bfgPush2(m);")
rep("const VER='0.9.82',NEWSD='19 ธ.ค.',NEWSN=66;","const VER='0.9.83',NEWSD='19 ธ.ค.',NEWSN=67;")
rep("ลองสังเกตรายละเอียดเล็ก ๆ ในภาพดูนะ'];","ลองสังเกตรายละเอียดเล็ก ๆ ในภาพดูนะ','สวนผีเสื้อแสงจันทร์ กลางป่านิลวัน: ยืนพักในสวนแล้ว HP/SP ฟื้นเร็วขึ้น 3 เท่า มอนสเตอร์เข้ามาไม่ได้'];")
done()
