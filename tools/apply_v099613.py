"""v0.99613 night music (38zzh_night_music.js, src/snd/night_*.mp3)."""
import json
s=open('src/order.txt').read();a='js/38zzg_place_sound.js\n';assert s.count(a)==1;open('src/order.txt','w').write(s.replace(a,a+'js/38zzh_night_music.js\n'))
p='src/js/39_start_news.js';s=open(p).read();s=s.replace("VER='0.99612'","VER='0.99613'").replace("NEWSN=255","NEWSN=256")
a="'🎚 ปรับหรือปิดเสียงบรรยากาศได้ในตั้งค่า หน้าเสียง'";assert s.count(a)==1
t='เพลงกลางคืนใหม่ 3 เพลงที่ทุ่งลูมินา ป่านิลวัน และยอดเขา จากทำนองเดิมแบบช้าและนุ่ม';e='Three new night tunes for Lumina Field, Nilwan Forest and the mountain top: the tunes you know, slow and soft'
open(p,'w').write(s.replace(a,a+",'🎹 "+t+"'"))
p='i18n/en.json';d=json.load(open(p));d[t]=e;d['🎹 '+t]='🎹 '+e;open(p,'w').write(json.dumps(d,ensure_ascii=False,indent=1))
