import sys
sys.path.insert(0,'tools')
# src/js/38zr_blessing.js holds the new pictures
o=open('src/order.txt').read()
if '38zr_bless' not in o:open('src/order.txt','w').write(o.replace('js/38zq_tomb_wall.js\n','js/38zq_tomb_wall.js\njs/38zr_blessing.js\n'))
from srcpatch import rep,done,F,CH
f='js/20_dragon_wings_rainbow.js';t=F[f]
# old figures and beam go
i=t.index("function gdSpr(J){");j=t.index("function lvPos(e){");t=t[:i]+t[j:]
i=t.index("function lvRing(e,t,front){");j=t.index("function lvHash(i,s)");k=t.index("function lvTxt(");t=t[:i]+t[k:]
t=t.replace("function lvBack(e,t){lvRing(e,t,0)}","function lvBack(e,t){BLS.back(e,t)}")
i=t.index("g.save();g.translate(x,y);g.scale(u*LVK,u*LVK);const RW=54");j=t.index(" if(e.rs)return;g.save();g.translate(x,y);g.scale(u,u);");t=t[:i]+"BLS.front(e,t);\n"+t[j:]
t=t.replace("const LVK=.7;function lvU(){","function lvU(){").replace("],GDC=[];","];")
F[f]=t;CH.add(f)
rep("nm:'✦ เทพธิดามิเรลลาอวยพร'","nm:'✦ มิเรลลาอวยพร'")
rep("'✦ เทพธิดาลูมินาและมิเรลลาอวยพร'","'✦ ลูมินาและมิเรลลาอวยพร'")
# nobody in town knows who Lumi is
rep("L.push('ได้ยินว่าเธอรู้ความลับของลูมินาแล้วสินะ…');","if(n.k!=='stor')L.push('ช่วงนี้ลูมิดูอารมณ์ดีนะ มีเรื่องอะไรหรือเปล่า');")
rep("wt:'none',ax:[],skn:'lumina',x:n.x}","wt:'none',ax:[],skn:'lumina_g',x:n.x}")
rep("VER='0.9.9924',NEWSD='25 ธ.ค.',NEWSN=191;","VER='0.9.9925',NEWSD='25 ธ.ค.',NEWSN=192;")
rep("ภาพเขียนโบราณชุดใหม่ ไม่ซ้ำกันสักภาพ'];","ภาพเขียนโบราณชุดใหม่ ไม่ซ้ำกันสักภาพ','✨ เลเวลอัพโฉมใหม่: ลูมินามาเป็นร่างแสงพร้อมดาวกระจาย · Job ขึ้น มิเรลลามาพร้อมขนนกกระจาย'];")
done()
