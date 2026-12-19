# v0.9.73: Lv 39-55 balance. Sim (tools/bal_sim.py, kn/ht/as with level gear, basic attacks): Snow Spirit Lv46 was the best farm
# from Lv42 to Lv54 and Lv50-55 mobs were never worth it. Buffs only (no nerfs): Glow Slug/Shroom Bear/Frost Wolf EXP,
# Ice Golem + Corpse Knight lower HP / more EXP, Frost Knight EXP. min/level stays ~3.5-4.4 for Lv40-54.
import sys,json;sys.path.insert(0,'tools')
from srcpatch import rep,done
p='src/data/mobs.json';s=open(p).read()
R=[('"n":"หมาป่าน้ำแข็ง","lv":42,"hp":4200,"atk":150,"exp":2600,"jx":2100','"n":"หมาป่าน้ำแข็ง","lv":42,"hp":4200,"atk":150,"exp":2900,"jx":2340'),
 ('"n":"โกเลมน้ำแข็ง","lv":50,"hp":9000,"atk":210,"exp":5200,"jx":4200','"n":"โกเลมน้ำแข็ง","lv":50,"hp":7200,"atk":210,"exp":6400,"jx":5120'),
 ('"n":"อัศวินน้ำแข็ง","lv":55,"hp":8000,"atk":240,"exp":6500,"jx":5200','"n":"อัศวินน้ำแข็ง","lv":55,"hp":8000,"atk":240,"exp":7400,"jx":5920'),
 ('"n":"อัศวินศพ","lv":51,"hp":7800,"atk":205,"exp":4900,"jx":3900','"n":"อัศวินศพ","lv":51,"hp":6850,"atk":205,"exp":6100,"jx":4880'),
 ('"n": "ทากเรืองแสง", "lv": 39, "hp": 5000, "atk": 138, "exp": 2150, "jx": 1720','"n": "ทากเรืองแสง", "lv": 39, "hp": 5000, "atk": 138, "exp": 2600, "jx": 2080'),
 ('"n": "หมีเห็ด", "lv": 41, "hp": 6000, "atk": 166, "exp": 2600, "jx": 2080','"n": "หมีเห็ด", "lv": 41, "hp": 6000, "atk": 166, "exp": 3200, "jx": 2560')]
for a,b in R:
    assert s.count(a)==1,a
    s=s.replace(a,b)
json.loads(s);open(p,'w').write(s)
rep("const VER='0.9.72',NEWSD='19 ธ.ค.',NEWSN=56;","const VER='0.9.73',NEWSD='19 ธ.ค.',NEWSN=57;")
rep("มอนป่าเห็ดให้ EXP/ดรอป +30%'];","มอนป่าเห็ดให้ EXP/ดรอป +30%','ปรับสมดุล Lv 39–55: ทากเรืองแสง หมีเห็ด หมาป่าน้ำแข็ง อัศวินน้ำแข็ง ได้ EXP มากขึ้น · โกเลมน้ำแข็ง และ อัศวินศพ เลือดลดลง EXP มากขึ้น (ไม่มีมอนตัวไหนถูกลด)'];")
done()
