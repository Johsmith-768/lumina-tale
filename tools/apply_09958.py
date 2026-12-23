# v0.9.958 the first eight monsters (field + forest) redrawn (src/js/38p_first8.js).
import os,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');sys.path.insert(0,R+'/tools')
M=(('กลูป','f8gloop',.88,50,8),('เห็ดพิษ','f8shroom',.88,50,8),('ผึ้งยักษ์','f8bee',.88,64,10),('หมาป่าเพลิง','f8wolf',.9,58,14),('ราชาโกเลม','f8golem',.95,146,14),('ภูตต้นไม้','f8ent',.9,96,14),('ผีเสื้อพิษ','f8moth',.86,62,14),('หมีป่า','f8bear',.9,64,14))
d=open(R+'/handoff/drafts/first8_draft.js',encoding='utf-8').read();d=d[d.index('const F8A='):]
for n,k,z,h,bx in M:
    a="'"+n+"':";assert d.count(a)==1,n;i=d.index(a)+len(a);j=min(x for x in(d.find(',',i),d.find('}',i)) if x>0);d=d[:i-len(a)]+k+':(t,ph)=>at(0,0,0,%s,%s,()=>%s(t,ph))'%(z,z,d[i:j])+d[j:]
open(R+'/src/js/38p_first8.js','w',encoding='utf-8').write('''/* ===== v0.9.958 the first eight monsters (ทุ่งลูมินา + ป่านิลวัน) redrawn (owner 23 ธ.ค. "ทำเลย"). T.dv: f8gloop f8shroom f8bee f8wolf f8golem f8ent f8moth f8bear, set by name at load (rainbow copies start with the same name); T.d stays, so pets, quests and boss code follow. T.bx = extra half width of the sprite box. Same rules as 38j_ghosts.js. ===== */
'''+d.rstrip()+'''
Object.assign(NMOB,F8A);for(const k in F8A)GHK.add(k);
Object.assign(XHAT,{f8gloop:[-8,-31,16,-.3],f8shroom:[1,-41,19,-.06],f8bee:[13,-39,12,.1],f8wolf:[22,-40,12,-.12],f8ent:[-13,-70,18,-.3],f8moth:[1,-43,10,0],f8bear:[26,-47,15,.1],f8golem:null});
for(const[n,k,h,bx]of['''+','.join("['%s','%s',%d,%d]"%(n,k,h,bx) for n,k,z,h,bx in M)+'''])for(const T of MT)if(T.n.startsWith(n)&&!T.mini){T.dv=k;T.h=T.un?Math.round(h*1.75):h;T.bx=bx}
''')
o=R+'/src/order.txt';q=open(o).read()
if '38p_first8' not in q:open(o,'w').write(q.replace('js/38o_minis.js\n','js/38o_minis.js\njs/38p_first8.js\n'))
from srcpatch import rep,done
rep("const VER='0.9.957',NEWSD='23 ธ.ค.',NEWSN=112;","const VER='0.9.958',NEWSD='23 ธ.ค.',NEWSN=113;")
rep("แต่ละคนมีเรื่องเล่า 3 ขั้นและน้ำใจพิเศษไม่ซ้ำกัน'];","แต่ละคนมีเรื่องเล่า 3 ขั้นและน้ำใจพิเศษไม่ซ้ำกัน','🌱 มอนทุ่งลูมินาและป่านิลวันวาดใหม่ทั้ง 8 ตัว: กลูป เห็ดพิษ ผึ้งยักษ์ หมาป่าเพลิง ราชาโกเลม ภูตต้นไม้ ผีเสื้อพิษ และหมีป่า'];")
rep("(T.r*1.7+24+(mini&&GHK.has(T.dv)?18:0))*sc)","(T.r*1.7+24+(T.bx||(mini&&GHK.has(T.dv)?18:0)))*sc)")
done()
