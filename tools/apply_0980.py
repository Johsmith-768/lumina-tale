# v0.9.80 own names only (owner: inspired by an older MMORPG — remove its distinctive names). Ids/save keys unchanged, saves are safe.
# Thai: news history คาฟร่า → ลูมิ (the NPC was already ลูมิ), English skill names in news → the game's Thai names, buff labels → Thai skill names,
# code comments. English (i18n/en.json): Kafra keys dropped, RO-identical English skill names renamed.
import sys,json,re;sys.path.insert(0,'tools')
from srcpatch import rep,done
rep("ic:'Concentration',thq:'Quicken',impo:'Impositio',kyrie:'Kyrie'","ic:'สมาธิพราน',thq:'เร่งดาบ',impo:'หัตถ์ประทานพลัง',kyrie:'โล่ศรัทธา'")
rep("/* ---------- Kafra storage: shared by all 3 characters of this player ---------- */","/* ---------- Lumi storage: shared by all 3 characters of this player ---------- */")
rep("/* 5 Baphomet's Horn -> iron goat */","/* 5 goat horns -> iron goat */")
rep("const VER='0.9.79',NEWSD='19 ธ.ค.',NEWSN=63;","const VER='0.9.80',NEWSD='19 ธ.ค.',NEWSN=64;")
rep("ต่อยสองมือพร้อมกันตรงจังหวะ'];","ต่อยสองมือพร้อมกันตรงจังหวะ','ชื่อทุกอย่างในเกมเป็นของลูมินาเทลเอง: ป้ายบัฟเป็นชื่อสกิลไทย · ชื่อสกิลภาษาอังกฤษใหม่หลายตัว (เซฟเดิมไม่กระทบ)'];")
done()
# news history edited after done(): srcpatch caches the parts it loaded
p='src/js/39_start_news.js';s=open(p).read()
n=s.count('คาฟร่า');s=s.replace('คาฟร่า','ลูมิ')
s=s.replace('Storm Gust/LoV/Meteor ค้างเป็นระลอก','พายุหิมะ/อสนีถล่มฟ้า/ฝนอุกกาบาต ค้างเป็นระลอก')
s=s.replace('Fire Ball 250% · Meteor Storm ลูกละ 150% · Lord of Vermilion ครั้งละ 400%','บอลเพลิง 250% · ฝนอุกกาบาต ลูกละ 150% · อสนีถล่มฟ้า ครั้งละ 400%')
s=s.replace('บอลเพลิง 250% · Meteor Storm ลูกละ 150% · Lord of Vermilion ครั้งละ 400%','บอลเพลิง 250% · ฝนอุกกาบาต ลูกละ 150% · อสนีถล่มฟ้า ครั้งละ 400%')
open(p,'w').write(s);print('news คาฟร่า',n)
e='i18n/en.json';d=json.load(open(e))
drop=[k for k,v in d.items() if 'คาฟร่า' in k or 'Kafra' in str(v) or 'Storm Gust' in str(v) or 'Lord of Vermilion' in str(v) or ('Meteor Storm' in str(v) and 'ปรับสมดุล' in k)]
for k in drop:del d[k]
R={"ศรเพลิง":"Flame Arrow","ศรน้ำแข็ง":"Frost Arrow","ศรสายฟ้า":"Spark Arrow","ตานกฮูก":"Keen Eye","สายตาแร้ง":"Far Sight","หลบไว":"Swift Step",
 "ฟื้นพลังชีวิต":"HP Regeneration","ฟื้นพลังเวท":"SP Regeneration","แบกหนัก":"Heavy Lifter","ต่อราคา":"Haggle","ขายแพง":"Sell High","วิจัยอาวุธ":"Weapon Study",
 "ปราบมาร":"Demon Slayer","พรคุ้มกัน":"Guardian Blessing","อดทน":"Steadfast","พลังทุบ":"Power Surge","ตีสองครั้ง":"Twin Strike","แทงลับหลัง":"Backstrike",
 "ฝนธนู":"Arrow Rain","แสงศักดิ์สิทธิ์":"Holy Ray","เขตศักดิ์สิทธิ์":"Holy Ground","พายุฟ้าคะนอง":"Storm Call","ซ่อนกาย":"Vanish"}
for k,v in R.items():
    assert k in d,k
    d[k]=v
json.dump(d,open(e,'w'),indent=1,ensure_ascii=False)
print('dropped',len(drop))
# (second pass) Thai text that used the English spell names: Fire/Cold/Lightning Bolt → ศรเพลิง/ศรน้ำแข็ง/ศรสายฟ้า; en.json values: → Flame/Frost/Spark Arrow, Quicken → Blade Haste, Ignition Break → Flame Ring
import glob
M={'Fire Bolt':'ศรเพลิง','Cold Bolt':'ศรน้ำแข็ง','Lightning Bolt':'ศรสายฟ้า'}
for p in glob.glob('src/js/*.js')+glob.glob('src/data/*.json'):
    s=open(p).read();o=s
    for a,b in M.items():s=s.replace(a,b)
    if s!=o:open(p,'w').write(s)
d=json.load(open('i18n/en.json'))
V={'Fire Bolt':'Flame Arrow','Cold Bolt':'Frost Arrow','Lightning Bolt':'Spark Arrow','Two-Hand Quicken':'Blade Haste','Ignition Break':'Flame Ring','Quicken':'Blade Haste'}
for k in list(d):
    v=d[k]
    for a,b in V.items():v=v.replace(a,b)
    d[k]=v
json.dump(d,open('i18n/en.json','w'),indent=1,ensure_ascii=False)
d=json.load(open('i18n/en.json'));[d.pop(k) for k in [k for k in d if any(w in k for w in ['Fire Bolt','Cold Bolt','Lightning Bolt','Storm Gust','Meteor Storm','Lord of Vermilion','Kafra','คาฟร่า'])]];json.dump(d,open('i18n/en.json','w'),indent=1,ensure_ascii=False)
