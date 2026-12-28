"""v0.99614 day music with soft instruments and the choice between new and classic tunes (38zzh_night_music.js, src/snd/day_*.mp3)."""
import json
def ed(p,L):
    s=open(p).read()
    for a,b in L:
        assert s.count(a)==1,(p,s.count(a),a[:70]);s=s.replace(a,b)
    open(p,'w').write(s)
ed('src/js/38zc_windows2.js',[("id=\"vs\"></label></div>${wTg('mute'","id=\"vs\"></label></div>${wOp('mus',[['n','แบบใหม่'],['c','แบบคลาสสิก']],AU.old?'c':'n','แบบเพลง','แบบคลาสสิก: เพลงเสียงเกมตลับแบบเดิม ทั้งกลางวันและกลางคืน')}${wTg('mute'"),
 ('เพลงทุกแมพแต่งใหม่สำหรับเกมนี้และสร้างสดในเบราว์เซอร์ · เสียงบรรยากาศมีที่','เพลงทุกเพลงแต่งขึ้นเพื่อเกมนี้ · เพลงแบบใหม่และเสียงบรรยากาศมีที่')])
p='src/js/39_start_news.js';s=open(p).read();s=s.replace("VER='0.99613'","VER='0.99614'").replace("NEWSN=256","NEWSN=258")
a="'🎹 เพลงกลางคืนใหม่ 3 เพลงที่ทุ่งลูมินา ป่านิลวัน และยอดเขา จากทำนองเดิมแบบช้าและนุ่ม'";assert s.count(a)==1
N=[('🎸','เพลงกลางวันที่ทุ่งลูมินา ป่านิลวัน และยอดเขา บรรเลงใหม่ด้วยกีตาร์ ขลุ่ย เปียโน และพิณ','The day tunes of Lumina Field, Nilwan Forest and the mountain top are now played on guitar, flute, piano and harp'),('📼','ใครชอบเพลงเดิม เลือกแบบคลาสสิกได้ในตั้งค่า หน้าเสียง','If you like the first tunes better, choose "Classic" in Settings, Sound')]
s=s.replace(a,a+''.join(",'%s %s'"%(i,t) for i,t,_ in N));open(p,'w').write(s)
p='i18n/en.json';d=json.load(open(p))
for i,t,e in N:d[t]=e;d[i+' '+t]=i+' '+e
d.update({'แบบใหม่':'New','แบบคลาสสิก':'Classic','แบบเพลง':'Music style','แบบคลาสสิก: เพลงเสียงเกมตลับแบบเดิม ทั้งกลางวันและกลางคืน':'Classic: the first tunes, with the sound of cartridge games, by day and by night','เพลงทุกเพลงแต่งขึ้นเพื่อเกมนี้ · เพลงแบบใหม่และเสียงบรรยากาศมีที่เมืองลูมินา ป่านิลวัน และยอดเขาสายลม':'All music was composed for this game · New tunes and background sounds: Lumina town, Nilwan Forest and Windsong Peak'})
open(p,'w').write(json.dumps(d,ensure_ascii=False,indent=1))
