# v0.9.75 gear gaps (owner chose A+B+C+D): src/js/25e_gear_tiers.js + items.json groups crag_gear / mushwood_gear.
# A: Lv65 weapons for all 6 types (canyon mobs .004, canyon mini 5%, Salamander/Fire Imp .003, Snow Queen 6%).
# B: เซ็ตหุบผาวายุ armor/cape/boots (2: HP+4% FLEE+5 · 3: ATK/MATK+4% AGI+2). D: เซ็ตป่าเห็ด hat (HY.mwhat art)/cape/boots/shield.
# C: dragon-scale weapons (Lv80 req, drop from Lv100+) were weaker than the abyss Lv85 set → buffed above it.
import sys,json;sys.path.insert(0,'tools')
from srcpatch import rep,done
p='src/data/items.json';s=open(p).read()
R=[('"dsword":{"n":"ดาบเกล็ดมังกร","k":"eq","sl":"weapon","wt":"sword","ic":"sword","c":"#ff6a3a","atk":175,','"dsword":{"n":"ดาบเกล็ดมังกร","k":"eq","sl":"weapon","wt":"sword","ic":"sword","c":"#ff6a3a","atk":200,'),
 ('"dbow":{"n":"ธนูเขามังกร","k":"eq","sl":"weapon","wt":"bow","ic":"bow","c":"#a8281c","atk":150,','"dbow":{"n":"ธนูเขามังกร","k":"eq","sl":"weapon","wt":"bow","ic":"bow","c":"#a8281c","atk":168,'),
 ('"ddag":{"n":"มีดเขี้ยวมังกร","k":"eq","sl":"weapon","wt":"dagger","ic":"dagger","c":"#ff6a3a","atk":135,','"ddag":{"n":"มีดเขี้ยวมังกร","k":"eq","sl":"weapon","wt":"dagger","ic":"dagger","c":"#ff6a3a","atk":150,'),
 ('"dkatar":{"n":"คาทาร์เขี้ยวมังกร","k":"eq","sl":"weapon","wt":"katar","ic":"katar","c":"#c8321e","atk":170,','"dkatar":{"n":"คาทาร์เขี้ยวมังกร","k":"eq","sl":"weapon","wt":"katar","ic":"katar","c":"#c8321e","atk":188,'),
 ('"lmace":{"n":"ค้อนลาวา","k":"eq","sl":"weapon","wt":"mace","ic":"mace","c":"#ff9a3d","atk":150,','"lmace":{"n":"ค้อนลาวา","k":"eq","sl":"weapon","wt":"mace","ic":"mace","c":"#ff9a3d","atk":170,'),
 ('"istaff":{"n":"คทาอัคนี","k":"eq","sl":"weapon","wt":"staff","ic":"staff","c":"#ff7a3a","atk":70,"matkP":95,','"istaff":{"n":"คทาอัคนี","k":"eq","sl":"weapon","wt":"staff","ic":"staff","c":"#ff7a3a","atk":76,"matkP":104,')]
for a,b in R:
    assert s.count(a)==1,a
    s=s.replace(a,b)
json.loads(s);open(p,'w').write(s)
rep("const VER='0.9.74',NEWSD='19 ธ.ค.',NEWSN=58;","const VER='0.9.75',NEWSD='19 ธ.ค.',NEWSN=59;")
rep("ดรอป 1% ฮีโร่ 4%'];","ดรอป 1% ฮีโร่ 4%','อุปกรณ์ใหม่: อาวุธ Lv65 ครบ 6 แบบ + เซ็ตหุบผาวายุ (เกราะ ผ้าคลุม รองเท้า) จากหุบผาวายุ ภูเขาไฟ และราชินีหิมะ · เซ็ตป่าเห็ด (หมวกดอกเห็ด ผ้าคลุม รองเท้า โล่) · อาวุธเกล็ดมังกรแรงขึ้น'];")
done()
# (second step) shield look letter N for โล่ดอกเห็ดหมี (M is the moonlight shield)
from srcpatch import rep as rep2,done as done2
rep2("SDRE=/^[wkdA-JKMS]","SDRE=/^[wkdA-JKMNS]")
done2()
