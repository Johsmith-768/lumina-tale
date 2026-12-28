"""v0.99616 tunes and background sounds of the windy canyon, the volcano and the sunken city (tools/map_music2.py, tools/amb_make.py)."""
import json
def ed(p,L):
    s=open(p).read()
    for a,b in L:
        assert s.count(a)==1,(p,s.count(a),a[:70]);s=s.replace(a,b)
    open(p,'w').write(s)
ed('src/js/38zzg_place_sound.js',[("['desert','mushwood','icecastle']","['desert','mushwood','icecastle','canyon','volcano','abyss']")])
ed('src/js/38zzh_night_music.js',[("tune_icecastle:40*6*30/112}","tune_icecastle:40*6*30/112,tune_canyon:24*8*30/98,tune_volcano:32*8*30/112,tune_abyss:80}")])
p='src/js/39_start_news.js';s=open(p).read();s=s.replace("VER='0.99615'","VER='0.99616'").replace("NEWSN=259","NEWSN=260")
a="'🎶 ทะเลทรายสุริยา ป่าเห็ดเรืองแสง และปราสาทน้ำแข็ง มีเพลงแบบใหม่และเสียงบรรยากาศแล้ว'";assert s.count(a)==1
p2='i18n/en.json';d=json.load(open(p2));t='หุบผาวายุ ภูเขาไฟอัคนี และซากเมืองใต้สมุทร มีเพลงแบบใหม่และเสียงบรรยากาศแล้ว';e=f"{d['หุบผาวายุ']}, {d['ภูเขาไฟอัคนี']} and {d['ซากเมืองใต้สมุทร']} now have new tunes and background sounds";print(e)
open(p,'w').write(s.replace(a,a+",'🌊 "+t+"'"));d[t]=e;d['🌊 '+t]='🌊 '+e;open(p2,'w').write(json.dumps(d,ensure_ascii=False,indent=1))
