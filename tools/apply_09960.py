# v0.9.960 ice castle monsters redrawn (src/js/38r_ice5.js).
import os,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');sys.path.insert(0,R+'/tools')
M=(('หมาป่าน้ำแข็ง','icwolf',.9,56,16),('โกเลมน้ำแข็ง','icgolem',.84,120,10),('ภูตหิมะ','icsnow',.86,54,14),('เกล็ดน้ำแข็ง','icshard',.88,56,8),('ราชินีหิมะ','icqueen',.88,150,10))
d=open(R+'/handoff/drafts/ice5_draft.js',encoding='utf-8').read();d=d[d.index('const F8B='):].replace('const F8B=','const IC5=',1)
for n,k,z,h,bx in M:
    a="'"+n+"':";assert d.count(a)==1,n;i=d.index(a)+len(a);j=min(x for x in(d.find(',',i),d.find('}',i)) if x>0);d=d[:i-len(a)]+k+':(t,ph)=>at(0,0,0,%s,%s,()=>%s(t,ph))'%(z,z,d[i:j])+d[j:]
open(R+'/src/js/38r_ice5.js','w',encoding='utf-8').write('''/* ===== v0.9.960 ice castle monsters redrawn (owner 23 ธ.ค. "ทำเลย ... มันสวยถูกใจมาก"). T.dv: icwolf icgolem icsnow icshard icqueen, set by name (boss minions too); same rules as 38p_first8.js. ===== */
'''+d.rstrip()+'''
Object.assign(NMOB,IC5);for(const k in IC5)GHK.add(k);
Object.assign(XHAT,{icwolf:[24,-35,12,.1],icgolem:null,icsnow:[1,-37,13,0],icshard:null,icqueen:null});
for(const[n,k,h,bx]of['''+','.join("['%s','%s',%d,%d]"%(n,k,h,bx) for n,k,z,h,bx in M)+'''])for(const T of MT)if(T.n.startsWith(n)&&!T.mini){T.dv=k;T.h=T.un?Math.round(h*1.75):h;T.bx=bx}
''')
o=R+'/src/order.txt';q=open(o).read()
if '38r_ice5' not in q:open(o,'w').write(q.replace('js/38q_desert4.js\n','js/38q_desert4.js\njs/38r_ice5.js\n'))
from srcpatch import rep,done
rep("const VER='0.9.959',NEWSD='23 ธ.ค.',NEWSN=114;","const VER='0.9.960',NEWSD='23 ธ.ค.',NEWSN=115;")
rep("แยกจากการ์ดผีเสื้อพิษได้ง่ายขึ้น'];","แยกจากการ์ดผีเสื้อพิษได้ง่ายขึ้น','❄️ มอนปราสาทน้ำแข็งวาดใหม่: หมาป่าน้ำแข็ง โกเลมน้ำแข็ง ภูตหิมะ เกล็ดน้ำแข็ง และราชินีหิมะ'];")
done()
