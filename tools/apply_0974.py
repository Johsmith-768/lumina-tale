# v0.9.74: 3 new skins (src/js/25d_skins3.js from tools/skins3_draft.js; items sk_bmoon/sk_neon/sk_void in items.json "skins").
# Boss drops 1% + MVP 4%: Corpse Monarch Lv75 → bmoon, Slumbering Leviathan Lv112 → void, Astra Lv135 → neon.
import sys;sys.path.insert(0,'tools')
from srcpatch import rep,done
rep("const VER='0.9.73',NEWSD='19 ธ.ค.',NEWSN=57;","const VER='0.9.74',NEWSD='19 ธ.ค.',NEWSN=58;")
rep("(ไม่มีมอนตัวไหนถูกลด)'];","(ไม่มีมอนตัวไหนถูกลด)','สกินใหม่ 3 แบบ ดรอปจากบอส: 🌑 โชกุนจันทร์เลือด (ราชันย์ศพ) · 🌌 จักรพรรดิดาราอเวจี (ลีไวอาธานผู้หลับใหล) · ⚡ ไซเบอร์นีออน (จอมจักรกลอัสตรา) · ดรอป 1% ฮีโร่ 4%'];")
done()
