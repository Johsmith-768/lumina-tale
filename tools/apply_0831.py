P='/home/claude/work/proj/'
s=open(P+'index.html').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:100],s.count(a));s=s.replace(a,b)
rep("const isSig=id=>!!(WSX[id]||WSB[id])",open(P+'tools/v0831.js').read()+"\nObject.assign(WSX,{lg_great:t=>AST.great(t),lg_staff:t=>AST.staff(t),lg_scep:t=>AST.scepter(t),lg_katar:t=>AST.katar(t),lg_dag:t=>AST.dagger(t),lg_ham:t=>AST.hammer(t),lg_bow:t=>{}});\nconst isSig=id=>!!(WSX[id]||WSB[id])")
rep("else if(wt==='bow'&&o.ws&&WSB[o.ws])","else if(wt==='bow'&&o.ws==='lg_bow'){if(o.wr>=7&&GFX>0)glowOn(o.wr,t,11);AST.bow(t,o);glowOff()}else if(wt==='bow'&&o.ws&&WSB[o.ws])")
D="ไอเทมตำนาน · ผูกตัวละคร · ตีปกติ 8% เรียกดาวตกถล่มเป้าและรอบข้าง · คราฟต์ได้เมื่อผ่านหอคอยไร้ที่สิ้นสุดชั้น 100"
ALL="str:6,agi:6,vit:6,int:6,dex:6,luk:6,atkP:8,matkP:8,acM:8,cs:2,nt:1,uq:1,s:1,lv:120"
ITS=[("lg_great","ดาบใหญ่ห้วงจักรวาล","sword","sword","atk:380,two:1,w:220","sw"),
 ("lg_staff","คทาเนบิวลา","staff","staff","atk:110,matkP:150,w:70","mg"),
 ("lg_bow","ธนูกลุ่มดาว","bow","bow","atk:250,two:1,w:80","ar"),
 ("lg_scep","คทาดาวศักดิ์สิทธิ์","mace","mace","atk:240,healP:15,w:110","ac"),
 ("lg_katar","คาทาร์สุริยคราส","katar","katar","atk:270,crit:8,two:1,w:140","as"),
 ("lg_dag","มีดดาวตก","dagger","dagger","atk:230,crit:12,w:60","th"),
 ("lg_ham","ค้อนดาวนิวตรอน","mace","mace","atk:260,w:120","mc")]
data="Object.assign(IT,{\n astcore:{n:'แก่นดารา',k:'etc',ic:'gem',c:'#7a5cff',w:1,s:500,d:'แก่นพลังจากมังกรดาราอนันต์ · ใช้คราฟต์อาวุธตำนานแอสทรัล'},\n"+",\n".join(f" {i}:{{n:'{n}',k:'eq',sl:'weapon',wt:'{wt}',ic:'{ic}',c:'#7a5cff',{x},{ALL.replace('matkP:8,','matkP:8,' if 'matkP' not in x else '')},jobs:'{j}',d:'{D}'}}" for i,n,wt,ic,x,j in ITS)+"});\n"
# staff already has matkP:150 -> drop duplicate key matkP:8
data=data.replace("matkP:150,w:70,str:6,agi:6,vit:6,int:6,dex:6,luk:6,atkP:8,matkP:8,","matkP:158,w:70,str:6,agi:6,vit:6,int:6,dex:6,luk:6,atkP:8,")
rep("const SETS=[",data+"const SETS=[")
crr="CRR.push("+",".join(f"['{i}',1,[['astcore',5],['pshard',800]],500000,'prism','et:100']" for i,*_ in ITS)+");"
i=s.index("CRR.push(['pshard',10,");j=s.index('\n',i);s=s[:j]+"\n"+crr+s[j:]
rep("function crOpen(r){if(String(r[5]).startsWith('uk:'))","function crOpen(r){if(String(r[5]).startsWith('et:'))return etBest(me)>=+String(r[5]).slice(3);if(String(r[5]).startsWith('uk:'))")
rep("['xh_bone',.08],['xs_bone',.08]],mvp:[","['xh_bone',.08],['xs_bone',.08],['astcore',.2]],mvp:[['astcore',1],")
rep("const VER='0.8.30',NEWSD='4 ธ.ค.',NEWSN=1;","const VER='0.8.31',NEWSD='4 ธ.ค.',NEWSN=3;")
NEWS=["🌌 อาวุธตำนาน \"แอสทรัล ไซเฟอร์\" 7 สายอาชีพ (Lv120): ดาบใหญ่ · คทาเนบิวลา · ธนูกลุ่มดาว · คทาดาวศักดิ์สิทธิ์ · คาทาร์สุริยคราส · มีดดาวตก · ค้อนดาวนิวตรอน","ทุกชิ้น: ทุกสเตตัส +6 · ATK/MATK +8% · 2 ช่องการ์ด · ตีปกติ 8% เรียกดาวตกถล่ม · ผูกตัวละคร","วิธีได้: ผ่านหอคอยไร้ที่สิ้นสุดชั้น 100 → คราฟต์ที่แท็บปริซึม (แก่นดารา x5 จากมังกรดาราอนันต์ + เศษปริซึม 800 + 500,000 z)"]
i=s.index("NEWS=[");j=s.index("'];",i)
s=s[:j]+"','"+"','".join(x.replace("'","\\'") for x in NEWS)+s[j:]
rep("`🔒 ปลดล็อกเมื่อไปถึง ${esc(MAPS[mp].n)}`","(String(mp).startsWith('et:')?`🔒 ผ่านหอคอยไร้ที่สิ้นสุดชั้น ${String(mp).slice(3)} ก่อน (ตอนนี้ ${etBest(me)})`:`🔒 ปลดล็อกเมื่อไปถึง ${esc((MAPS[mp]||{n:mp}).n)}`)")
s=s.replace('atk:110,matkP:150,w:70','atk:110,matkP:158,w:70')
open(P+'index.html','w').write(s);print('ok')
