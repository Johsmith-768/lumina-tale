# v0.9.81 credits + signature (owner: JohSmith1768). Secret + detector live in private/ (not pushed to GitHub).
# Visible: title credit #sxCredit, settings "เกี่ยวกับเกม", meta author/copyright, header comment, LICENSE. Hidden: 4 byte tables used by real code
# (idPh name hash, wind phase, oscillator detune, icon alpha watermark). Credit guard: if the title credit is removed, or the game runs on a host
# that is not the owner's, a small credit banner is shown. Also removes the old "แบบ RO" wording.
import sys;sys.path.insert(0,'tools')
from srcpatch import rep,done
PHX=[176, 81, 111, 248, 105, 86, 125, 203];WSEED=[162, 136, 37, 86, 56, 31, 177, 57];GLS=[124, 149, 134, 145, 252, 251, 202, 242];WMK=[30, 96, 57, 73, 79, 193, 220, 140]
rep('<title>Lumina Tale</title>','<title>Lumina Tale</title>\n<meta name="author" content="JohSmith1768">\n<meta name="copyright" content="© 2026 JohSmith1768. All rights reserved.">')
rep("{\nconst $=s=>document.querySelector(s);","{\n/* Lumina Tale — © 2026 JohSmith1768. All rights reserved. Original game: https://johsmith-768.github.io/lumina-tale/ */\nconst $=s=>document.querySelector(s);")
rep('<div class="sxLogo"><p>ผจญภัยกับเพื่อนในโลกแบบ RO คลาสสิก</p></div>','<div class="sxLogo"><p>ผจญภัยกับเพื่อนในโลก MMORPG คลาสสิก</p></div>')
rep('<div id="sxNewsL"></div></div>\n </section>','<div id="sxNewsL"></div></div>\n  <div id="sxCredit" class="sxCredit">© 2026 JohSmith1768 · Lumina Tale · สงวนลิขสิทธิ์</div>\n </section>')
rep(".sxTap{text-align:center;",".sxCredit{text-align:center;font-size:11px;opacity:.72;margin:6px 0 2px;text-shadow:0 1px 3px #000;flex:none;letter-spacing:.2px}#crBan{position:fixed;left:50%;bottom:calc(env(safe-area-inset-bottom) + 4px);transform:translateX(-50%);z-index:60;background:rgba(10,14,30,.78);color:#ffe9a8;font:500 11px Mitr,sans-serif;padding:3px 10px;border-radius:9px;pointer-events:none;white-space:nowrap}\n.sxTap{text-align:center;")
rep('<p class="note" style="margin:14px 0 0;text-align:center">Lumina Tale v${VER} Alpha</p>','<div style="margin:14px 0 0;padding:10px;border-radius:12px;background:rgba(120,140,200,.12);text-align:center"><b>เกี่ยวกับเกม</b><p class="note" style="margin:4px 0 0">Lumina Tale v${VER} Alpha · สร้างโดย <b>JohSmith1768</b><br>© 2026 JohSmith1768 · สงวนลิขสิทธิ์<br>เล่นเกมต้นฉบับได้ที่ johsmith-768.github.io/lumina-tale</p></div>')
rep("function idPh(o){const n=o.name||o.id;if(!n)return o.x||0;let h=PHC.get(n);if(h===undefined){h=0;for(let i=0;i<n.length;i++)h=(h*31+n.charCodeAt(i))|0;",
    "const PHX=[176,81,111,248,105,86,125,203];\nfunction idPh(o){const n=o.name||o.id;if(!n)return o.x||0;let h=PHC.get(n);if(h===undefined){h=0;for(let i=0;i<n.length;i++)h=(h*31+n.charCodeAt(i)+PHX[i&7])|0;")
rep("scnWind=t=>.6+.4*Math.sin(t/3100);","WSEED=[162,136,37,86,56,31,177,57],WPH=WSEED.reduce((a,b)=>a+b,0)/255,scnWind=t=>.6+.4*Math.sin(t/3100+WPH);")
rep("function num(x,y,s,c,big,delay,op){","const GLS=[124,149,134,145,252,251,202,242];\nfunction num(x,y,s,c,big,delay,op){")
rep("os.type=o.type||'sine';","os.type=o.type||'sine';try{os.detune.value=(GLS[(f|0)&7]-128)/64}catch(e){}")
rep("iconURL=id=>iconU[id]||(iconU[id]=icon(id).toDataURL());","iconURL=id=>iconU[id]||(iconU[id]=wmIcon(icon(id)).toDataURL());")
rep("const VER='0.9.80',NEWSD='19 ธ.ค.',NEWSN=64;","const VER='0.9.81',NEWSD='19 ธ.ค.',NEWSN=65;")
rep("(เซฟเดิมไม่กระทบ)'];","(เซฟเดิมไม่กระทบ)','เครดิตผู้สร้าง: Lumina Tale © 2026 JohSmith1768 · ดูได้ที่หน้าแรกและ ☰ → ตั้งค่า → เกี่ยวกับเกม'];")
done()
import json,re
d=json.load(open('i18n/en.json'));[d.pop(k) for k in [k for k,v in d.items() if re.search(r'แบบ RO|RO-style',k+v)]];json.dump(d,open('i18n/en.json','w'),indent=1,ensure_ascii=False)
