import sys
sys.path.insert(0,'tools')
from srcpatch import rep,done
def drep(f,a,b):
    t=open('src/data/'+f).read();assert t.count(a)==1,(f,t.count(a));open('src/data/'+f,'w').write(t.replace(a,b))
drep('items.json','"c_twfurn":{','"c_twkeep":{"n":"การ์ดอัศวินผู้คุมหอคอย","k":"card","for":"armor","ic":"card","c":"#8fa4c8","vit":3,"def":6,"de_w":15,"w":1,"s":12000,"d":"เสียบเสื้อ: VIT +3 · DEF +6 · ลดดาเมจจากธาตุน้ำ 15%"},\n  "c_flame":{"n":"การ์ดวิญญาณเปลวเพลิง","k":"card","for":"acc","ic":"card","c":"#ff8a3a","int":2,"matkP":3,"de_f":5,"w":1,"s":1200,"d":"เสียบเครื่องประดับ: INT +2 · MATK +3% · ลดดาเมจจากธาตุไฟ 5%"},\n  "c_twfurn":{')
drep('mobs.json','["frostblade",0.1],["c_fknight",0.06]],"mvp":[["blue",1],["c_fknight",0.1],','["frostblade",0.1],["c_twkeep",0.04]],"mvp":[["blue",1],')
rep("minion:1,dr:[['impwing',.3],['c_imp',.02]]","minion:1,dr:[['impwing',.3],['c_flame',.02]]")
rep("c_twgate:'tower',c_twfurn:'tower'","c_twgate:'tower',c_twkeep:'tower',c_twfurn:'tower'")
rep("c_twgate:'stone',c_twfurn:'lava'","c_twgate:'stone',c_twkeep:'ice',c_twfurn:'lava'")
# a page that was complete once (its title is unlocked) keeps its bonus when a new card joins the page
rep("function albDone(p,mid){const L=albCards()[mid]||[];return L.length>0&&","function albDone(p,mid){const L=albCards()[mid]||[];if(p.ach&&ALBB[mid]&&p.ach[ALBB[mid][1]])return true;return L.length>0&&")
rep("done=L.length&&k>=L.length,","done=L.length&&albDone(me,albTab),")
rep("VER='0.9.985',NEWSD='24 ธ.ค.',NEWSN=152;","VER='0.9.986',NEWSD='24 ธ.ค.',NEWSN=153;")
rep("ต้นคริสต์มาสย้ายมาข้างรูปปั้น'];","ต้นคริสต์มาสย้ายมาข้างรูปปั้น','🎴 การ์ดใหม่ 2 ใบ: อัศวินผู้คุมหอคอย และวิญญาณเปลวเพลิง · ใครเคยเก็บครบหมวดแล้ว โบนัสเดิมยังอยู่'];")
done()
