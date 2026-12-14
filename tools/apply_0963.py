# v0.9.63: balance — canyon monsters hit to the level curve (data/mobs.json: atk 232/236/270/300 -> 270/275/315/340, Gale Sprite hp 7800 -> 8800);
# mastery cooldown cut halved to -1% per rank (max -5%), damage stays +2% per rank
import sys;sys.path.insert(0,'tools')
from srcpatch import rep,done
rep("me.acd=t+Math.round((s.acd||500)*(1-.02*skmN(id)));","me.acd=t+Math.round((s.acd||500)*(1-.01*skmN(id)));")
rep("<span>คูลดาวน์ ${(s.acd*(1-.02*skmN(id))/1000).toFixed(1)} วิ</span>","<span>คูลดาวน์ ${(s.acd*(1-.01*skmN(id))/1000).toFixed(1)} วิ</span>")
rep("ดาเมจ +${skmN(id)*2}% · คูลดาวน์ −${skmN(id)*2}%${skmN(id)<SKM_MAX?` · ใช้แต้มสกิลที่เหลืออัปเพิ่มได้ (+2% / −2% ต่อแต้ม)`","ดาเมจ +${skmN(id)*2}% · คูลดาวน์ −${skmN(id)}%${skmN(id)<SKM_MAX?` · ใช้แต้มสกิลที่เหลืออัปเพิ่มได้ (+2% / −1% ต่อแต้ม)`")
rep("ดาเมจ +${me.skm[id]*2}% · คูลดาวน์ −${me.skm[id]*2}%`","ดาเมจ +${me.skm[id]*2}% · คูลดาวน์ −${me.skm[id]}%`")
rep("ขั้นละ ดาเมจ +2% · คูลดาวน์ −2%'","ขั้นละ ดาเมจ +2% · คูลดาวน์ −1%'")
rep("const VER='0.9.62',NEWSD='14 ธ.ค.',NEWSN=48;","const VER='0.9.63',NEWSD='14 ธ.ค.',NEWSN=49;")
rep("'🎵 เพลงใหม่ 3 เพลง: วิหาร · ดาวตก · โรงงานจักรกล (เดิมเงียบ)',","'🎵 เพลงใหม่ 3 เพลง: วิหาร · ดาวตก · โรงงานจักรกล (เดิมเงียบ)','⚖️ ปรับสมดุล: มอนหุบผาวายุตีแรงขึ้นให้เท่าแมพข้างเคียง · ภูตลมเลือดมากขึ้น · ชำนาญสกิลลดคูลดาวน์เหลือ −1% ต่อขั้น',")
done()
