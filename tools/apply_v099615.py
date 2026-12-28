"""v0.99615 tunes and background sounds of the desert, the glowing mushroom wood and the ice castle (tools/map_music.py, tools/amb_make.py)."""
import json
def ed(p,L):
    s=open(p).read()
    for a,b in L:
        assert s.count(a)==1,(p,s.count(a),a[:70]);s=s.replace(a,b)
    open(p,'w').write(s)
ed('src/js/38zzg_place_sound.js',[("if(id==='peak')return['peak_'+(pkNight()?'n':'d'),1];return null}","if(id==='peak')return['peak_'+(pkNight()?'n':'d'),1];return PSN1.has(id)?[id,1]:null}"),
 ("const PSN={","/* maps with one background sound and one tune (tune_ID, see 38zzh) for the whole day */\nconst PSN1=new Set(['desert','mushwood','icecastle']);\nconst PSN={")])
ed('src/js/38zzh_night_music.js',[("night_peak:16*8*30/54}","night_peak:16*8*30/54,tune_desert:60,tune_mushwood:72,tune_icecastle:40*6*30/112}"),("if(id==='peak')return pkNight()?'night_peak':'day_peak';return null}","if(id==='peak')return pkNight()?'night_peak':'day_peak';return PSN1.has(id)?'tune_'+id:null}")])
ed('src/js/38zc_windows2.js',[('เพลงแบบใหม่และเสียงบรรยากาศมีที่เมืองลูมินา ป่านิลวัน และยอดเขาสายลม','แมพที่ยังไม่มีเพลงแบบใหม่จะเล่นเพลงเดิม')])
p='src/js/39_start_news.js';s=open(p).read();s=s.replace("VER='0.99614'","VER='0.99615'").replace("NEWSN=258","NEWSN=259")
a="'📼 ใครชอบเพลงเดิม เลือกแบบคลาสสิกได้ในตั้งค่า หน้าเสียง'";assert s.count(a)==1
t='ทะเลทรายสุริยา ป่าเห็ดเรืองแสง และปราสาทน้ำแข็ง มีเพลงแบบใหม่และเสียงบรรยากาศแล้ว';e='Suriya Desert, the Glowing Mushroom Wood and the Ice Castle now have new tunes and background sounds'
open(p,'w').write(s.replace(a,a+",'🎶 "+t+"'"))
p='i18n/en.json';d=json.load(open(p));g=lambda k,x:d.get(k,x)
e=f"{g('ทะเลทรายสุริยา','Suriya Desert')}, {g('ป่าเห็ดเรืองแสง','Glowing Mushroom Wood')} and {g('ปราสาทน้ำแข็ง','Ice Castle')} now have new tunes and background sounds";print(e)
d[t]=e;d['🎶 '+t]='🎶 '+e;d['เพลงทุกเพลงแต่งขึ้นเพื่อเกมนี้ · แมพที่ยังไม่มีเพลงแบบใหม่จะเล่นเพลงเดิม']='All music was composed for this game · Maps without a new tune play their first one'
open(p,'w').write(json.dumps(d,ensure_ascii=False,indent=1))
