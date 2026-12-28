"""v0.99612 sound of a place (38zzg_place_sound.js, src/snd): town, forest, mountain top; a slider in the settings; files go beside the page."""
import json
def ed(p,L):
    s=open(p).read()
    for a,b in L:
        assert s.count(a)==1,(p,s.count(a),a[:70]);s=s.replace(a,b)
    open(p,'w').write(s)
ed('src/order.txt',[('js/38zzf_clear_view.js\n','js/38zzf_clear_view.js\njs/38zzg_place_sound.js\n')])
ed('src/js/38zc_windows2.js',[('value="${b}" id="vb"></label>','value="${b}" id="vb"></label><label>เสียงบรรยากาศ <span><b id="vaV">${Math.round(AU.vol.amb*100)}%</b></span><input type="range" min="0" max="100" value="${Math.round(AU.vol.amb*100)}" id="va"></label>'),
 ('สร้างสดในเบราว์เซอร์</p>`)+','สร้างสดในเบราว์เซอร์ · เสียงบรรยากาศมีที่เมืองลูมินา ป่านิลวัน และยอดเขาสายลม</p>`)+')])
ed('online/build.py',[("out=sys.argv[3] if","import shutil\nsnd=lambda H:shutil.copytree(P+'src/snd',H+'snd',dirs_exist_ok=True)  # v0.99612 background sounds, fetched by the game when a place needs them\nout=sys.argv[3] if"),("    if test:\n        import shutil;shutil.copy(","    snd(H)\n    if test:\n        shutil.copy(")])
ed('online/sw.src.js',[(" if(/^js\\/(game|en)"," /* background sounds: the number in the name changes when a sound does, so they stay in a box of their own from release to release */\n if(/^snd\\/[\\w-]+\\.mp3$/.test(p)){e.respondWith((async()=>{const box=await caches.open('lumisnd'),h=await box.match(p);if(h)return h;const r=await fetch(q);if(r.status===200)box.put(p,r.clone()).catch(()=>{});return r})());return}\n if(/^js\\/(game|en)")])
ed('tools/ship.sh',[("&& rm -rf icons &&","&& rm -rf snd && cp -r $P/online/snd snd && rm -rf icons &&")])
p='src/js/39_start_news.js';s=open(p).read();s=s.replace("VER='0.99611'","VER='0.99612'").replace("NEWSN=253","NEWSN=255")
a="'🌌 พื้นวิหารดาราร้างสบายตาขึ้น'";assert s.count(a)==1
N=[('🐦','เมือง ป่านิลวัน และยอดเขามีเสียงบรรยากาศของตัวเอง ทั้งกลางวันและตอนค่ำ','The town, the Nilwan Forest and the mountain top have their own background sounds, by day and in the evening'),('🎚','ปรับหรือปิดเสียงบรรยากาศได้ในตั้งค่า หน้าเสียง','Background sounds can be turned down or off in Settings, Sound')]
s=s.replace(a,a+''.join(",'%s %s'"%(i,t) for i,t,_ in N));open(p,'w').write(s)
p='i18n/en.json';d=json.load(open(p))
for i,t,e in N:d[t]=e;d[i+' '+t]=i+' '+e
d['เสียงบรรยากาศ']='Background sounds'
open(p,'w').write(json.dumps(d,ensure_ascii=False,indent=1))
