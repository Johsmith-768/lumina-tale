import sys,re,json
sys.path.insert(0,'tools')
t=open('/home/claude/mock/jobs6/jobs6_draft.js').read();b=t[t.index("/*HELP*/")+8:].lstrip()
q=open('src/js/25q_jobs5_look.js').read()
H=q[q.index("{const hi=(w"):q.index("const D5={")]
names=re.findall(r"^\{?const (\w+)=",H,re.M)+['wing','baked','SL']
names=[n for n in dict.fromkeys(names) if re.search(r'(?<![\w.])%s\b'%n,b) or n=='baked']
if 'OH=' not in q:
    q=q.replace("D5.rgA.wolf=1}","D5.rgA.wolf=1;Object.assign(OH,{%s})}"%','.join(names)).replace("function stSlv(","/* drawing helpers handed on to 25r */\nconst OH={};\nfunction stSlv(",1).replace("BKD.size>7","BKD.size>11")
    open('src/js/25q_jobs5_look.js','w').write(q)
b=re.sub(r"^const SL=.*\n","",b,count=1,flags=re.M)
i=b.index("window.HAIRX=HAIR");b=b[:i].rstrip()
def r(a,c):
    global b
    assert b.count(a)==1,(b.count(a),a[:70]);b=b.replace(a,c)
r("SKN['j6_'+k]=d}","SKN[k]=d}")
# big still pieces: painted once, then only turned
r("wheel(29,8,Math.sin(t/1800)*.22,'#a8683a','#c8854c','#ffd870')","g.rotate(Math.sin(t/1800)*.22);baked('whl',-42,-42,84,84,()=>wheel(29,8,0,'#a8683a','#c8854c','#ffd870'))")
r("gearB(14,9,-t/2200,'#8a8088','#5a5058','#d8d0d8')","g.rotate(-t/2200);baked('gr1',-16,-16,32,32,()=>gearB(14,9,0,'#8a8088','#5a5058','#d8d0d8'))")
r("gearB(12.4,9,-t/2200+.3,'#8a8088','#5a5058','#d8d0d8')","g.rotate(-t/2200+.3);baked('gr2',-15,-15,30,30,()=>gearB(12.4,9,0,'#8a8088','#5a5058','#d8d0d8'))")
r("gearB(31,14,t/4200,'#c8783c','#7a4424','#ffd090');g.restore()","g.rotate(t/4200);baked('gr0',-33,-33,66,66,()=>gearB(31,14,0,'#c8783c','#7a4424','#ffd090'));g.restore()")
r("swirl(27,12,['#ffb0ca','#fffdf8','#ff7aa8','#fffdf8','#a8ecd8'],t/5200);g.strokeStyle","g.save();g.rotate(t/5200);baked('lol',-29,-29,58,58,()=>swirl(27,12,['#ffb0ca','#fffdf8','#ff7aa8','#fffdf8','#a8ecd8'],0));g.restore();g.strokeStyle")
a=b.index("nP(0,0,[-46.4,-8]");z=b.index("g.restore();const y=-52+",a);b=b[:a]+"baked('web',-56,-56,112,62,()=>{"+b[a:z]+"});"+b[z:]
r("const n=9;for(let i=0;i<n;i++){const u=i/(n-1)*2-1;card(u*6,-14+Math.sin(t/700+i*.8)*.7,u*1.36,17,37-Math.abs(u)*2,i%4,0)}","g.translate(0,Math.sin(t/700)*.7);baked('crd',-54,-56,108,66,()=>{const n=9;for(let i=0;i<n;i++){const u=i/(n-1)*2-1;card(u*6,-14,u*1.36,17,37-Math.abs(u)*2,i%4,0)}});")
r("vClip(()=>nP(-8,-34,[-8,-19],[8,-19],[8,-34]),()=>{});","")
head="""/* ===== v0.9.9912 assassin, rogue and smith lines: new outfits, two lines each, same format as 25q (its helpers come through OH). xxA = the job's own clothes (CLK), xxB = special outfit that grows with the job (jySkn, unlocked in 35h).
   asA/gxA แมงป่องราตรี · asB/gxB ใยจันทร์ (sk_asb) | roA/scA ไพ่มายา · roB/scB สลัดลมฟ้า (sk_rob) | bsA/mtA เตาหลอมทองแดง · bsB/mtB ร้านขนมหวาน (sk_bsb) ===== */
{const{%s}=OH;
"""%','.join(names)
open('src/js/25r_jobs6_look.js','w').write(head+b+"\nfor(const c of['as','gx','ro','sc','bs','mt'])CLK[c]=D6[c+'A']}\n")
o=open('src/order.txt').read()
if '25r_' not in o:open('src/order.txt','w').write(o.replace('js/25q_jobs5_look.js\n','js/25q_jobs5_look.js\njs/25r_jobs6_look.js\n'))
s=open('src/data/items.json').read();L=[x for x in s.split('\n') if '"sk_prb"' in x][0]
def I(k,n,c,j,d,w):return ' "%s":%s'%(k,json.dumps({"n":n,"k":"eq","sl":"skin","ic":"skin","skn":k[3:5]+'B',"c":c,"cs":0,"w":10,"s":0,"uq":1,"nt":1,"jobs":j,"d":d+' (เปลี่ยนหน้าตาอย่างเดียว ไม่มีสเตตัส) · ใส่หมวกโชว์ได้ · ได้จากการล้มบอสครบ 50 ตัวในสาย'+w},ensure_ascii=False,separators=(',',':')))
if 'sk_asb' not in s:
    s=s.replace(L,L.rstrip(',')+',\n '+',\n '.join([I('sk_asb','สกินใยจันทร์','#e8305a','as','ชุดขาวดำแดงลายใยแมงมุม เป็นเพชฌฆาตเงาแล้วมีพัดใยแมงมุมประดับจันทร์เสี้ยว','นักฆ่า'),I('sk_rob','สกินสลัดลมฟ้า','#24508a','ro','ชุดโจรสลัดน้ำเงินแดง เป็นจอมโจรมายาแล้วมีพังงาเรือกับก้อนเมฆ','นักเลงเงา'),I('sk_bsb','สกินร้านขนมหวาน','#ff7aa8','bs','ชุดเค้กสตรอว์เบอร์รี เป็นวิศวกรกลเกราะแล้วมีอมยิ้มยักษ์กับไม้เท้าลูกกวาด','ช่าง')])+(',' if L.endswith(',') else ''))
    json.loads(s);open('src/data/items.json','w').write(s)
from srcpatch import rep,done
rep("ab:'#ffb03a'};const CLK","ab:'#ffb03a',as:'#a04ae0',gx:'#c04aff',ro:'#c0306a',sc:'#e0407a',bs:'#d0702a',mt:'#ff8a2a'};const CLK")
# with any outfit on, the assassin line shows its face and the thief wears no cloth over it
rep("mask=c==='th'||c==='as'||c==='gx',ir=o.skn","mask=(c==='th'||c==='as'||c==='gx')&&!skOf(o,c),ir=o.skn")
rep("&&c!=='as'&&c!=='gx'){cFace(c,o,t)}","&&(SK||c!=='as'&&c!=='gx')){cFace(c,o,t)}")
rep("const jySkn=(p,k)=>p.c==='wl'","const jySkn=(p,k)=>p.c==='gx'&&k==='asB'?'gxB':p.c==='sc'&&k==='roB'?'scB':p.c==='mt'&&k==='bsB'?'mtB':p.c==='wl'")
rep("pr:['sk_prb','ไข่มุกสมุทร','พระ']},JK3={wl:'wz',rg:'ht',ab:'pr'}","pr:['sk_prb','ไข่มุกสมุทร','พระ'],as:['sk_asb','ใยจันทร์','นักฆ่า'],ro:['sk_rob','สลัดลมฟ้า','นักเลงเงา'],bs:['sk_bsb','ร้านขนมหวาน','ช่าง']},JK3={wl:'wz',rg:'ht',ab:'pr',gx:'as',sc:'ro',mt:'bs'}")
rep("special outfits of the mage, archer and priest lines: beat 50 bosses as the second or third job (me.jkb = {wz,ht,pr}). Outfits: 25q","special outfits of the mage, archer and priest lines (v0.9.9912: and assassin, rogue, smith): beat 50 bosses as the second or third job (me.jkb = {wz,ht,pr,as,ro,bs}). Outfits: 25q, 25r")
rep("VER='0.9.9911',NEWSD='25 ธ.ค.',NEWSN=166;","VER='0.9.9912',NEWSD='25 ธ.ค.',NEWSN=169;")
rep("เห็นทรงผมเต็มๆ'];","เห็นทรงผมเต็มๆ','👀 แก้หน้าว่างไม่มีตา ตอนนักฆ่าใส่ชุดพิเศษแบบเปิดหน้า','👘 ชุดพิเศษ 3 ชุด ใยจันทร์ สลัดลมฟ้า ร้านขนมหวาน: ล้มบอสครบ 50 ตัวในสายของตัวเอง · ดูความคืบหน้าที่ครูฝึกอาชีพ','✨ สายนักฆ่า นักเลงเงา และช่าง ขั้น 2 กับขั้น 3 ได้ชุดใหม่ทั้งหมด นักฆ่าเปิดหน้าให้เห็นแล้ว'];")
done()
