"""v0.99610 the last scene of the main story has a new figure (38zze_finale_look.js)."""
import json
s=open('src/order.txt').read();s=s.replace('js/38zzd_side_story.js\n','js/38zzd_side_story.js\njs/38zze_finale_look.js\n');open('src/order.txt','w').write(s)
p='src/js/39_start_news.js';s=open(p).read();assert "VER='0.99609'" in s;s=s.replace("VER='0.99609'","VER='0.99610'").replace("NEWSN=249","NEWSN=250")
a="'🎨 ลูมิผมสีน้ำตาลแดงแล้ว'";assert s.count(a)==1
n='วาดฉากจบบทที่ 8 ใหม่ให้งดงามยิ่งขึ้น';e='The last scene of chapter 8 has been redrawn';s=s.replace(a,a+",'🌕 "+n+"'");open(p,'w').write(s)
p='i18n/en.json';d=json.load(open(p));d[n]=e;d['🌕 '+n]='🌕 '+e;open(p,'w').write(json.dumps(d,ensure_ascii=False,indent=1))
p='src/js/27_flight_frame.js';s=open(p).read();a="if(ssHas(n.k))emote(";assert s.count(a)==1;s=s.replace(a,"if(ssHas(n.k)&&!(n.k==='stor'&&sqGod()))emote(");open(p,'w').write(s)
