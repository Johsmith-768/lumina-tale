# v0.9.955 ten mini bosses with their own look (src/js/38o_minis.js) + the forest bear lord gets his own card (c_kbear).
import os,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');sys.path.insert(0,R+'/tools')
M=(('จ่าฝูงหมาป่าเพลิง','mnfwolf',106),('ราชันย์หมีป่า','mnbear',160),('แม่หนอนทราย','mnworm',164),('ขุนพลโครงกระดูก','mngener',158),('จ่าฝูงหมาป่าน้ำแข็ง','mniwolf',126),('ซาลาแมนเดอร์ยักษ์','mnsalam',88),('หัวหน้ากองทัพเงือก','mnmer',156),('ดรอนผู้บัญชาการ','mndrone',146),('ราชันตัวนิ่มหินผา','mnarma',108),('ราชาหมีเห็ดเรืองแสง','mnmbear',146))
d=open(R+'/handoff/drafts/mini10_draft.js',encoding='utf-8').read();d=d[d.index('const MNA='):]
SC={'mnarma':.9,'mngener':.96,'mndrone':.96,'mnbear':.88,'mnworm':.9,'mnmer':.92}
for n,k,h in M:
    a="'"+n+"':";assert d.count(a)==1,n;i=d.index(a)+len(a);j=min(x for x in(d.find(',',i),d.find('}',i)) if x>0);fn=d[i:j]
    d=d[:i-len(a)]+k+':'+('(t,ph)=>at(0,0,0,%s,%s,()=>%s(t,ph))'%(SC[k],SC[k],fn) if k in SC else fn)+d[j:]
open(R+'/src/js/38o_minis.js','w',encoding='utf-8').write('''/* ===== v0.9.955 mini bosses with their own look (owner 23 ธ.ค. "ทำเลย"). T.dv: mnfwolf mnbear mnworm mngener mniwolf mnsalam mnmer mndrone mnarma mnmbear, set by name; T.d stays. Drawn before the ×1.35 of T.sc. Same rules as 38j_ghosts.js. ===== */
'''+d.rstrip()+'''
Object.assign(NMOB,MNA);for(const k in MNA){GHK.add(k);XHAT[k]=null}
for(const[n,k,h]of['''+','.join("['%s','%s',%d]"%x for x in M)+''']){const T=MT.find(T=>T.mini&&T.n===n);if(T){T.dv=k;delete T.hue;T.h=h}}
''')
o=R+'/src/order.txt';q=open(o).read()
if '38o_minis' not in q:open(o,'w').write(q.replace('js/38n_imps_dragons.js\n','js/38n_imps_dragons.js\njs/38o_minis.js\n'))
from srcpatch import rep,done
rep("const VER='0.9.954',NEWSD='23 ธ.ค.',NEWSN=109;","const VER='0.9.955',NEWSD='23 ธ.ค.',NEWSN=110;")
rep("และโกเลมอุกกาบาต ก็มีหน้าตาของตัวเองแล้ว'];","และโกเลมอุกกาบาต ก็มีหน้าตาของตัวเองแล้ว','👑 มินิบอส 10 ตัววาดใหม่ทั้งหมด ไม่ใช่ตัวธรรมดาขยายใหญ่อีกแล้ว · แก้บั๊ก: ราชันย์หมีป่ามีการ์ดของตัวเองแล้ว (เสียบเสื้อ STR +2 · MaxHP +4%) เดิมได้การ์ดราชาหมีเห็ดแทน'];")
# the mushwood map (25c) reused the id c_mbear, so the forest bear dropped the mushroom king's card
rep("mk('forest','bear','ราชันย์หมีป่า','c_mbear','',0,'brute');","mk('forest','bear','ราชันย์หมีป่า','c_kbear','',0,'brute');IT.c_kbear={n:'การ์ดราชันย์หมีป่า',k:'card',for:'armor',ic:'card',c:'#6e9a48',str:2,hpP:4,w:1,s:3000,d:'เสียบเสื้อ: STR +2 · MaxHP +4%'};")
# album: c_mbear moves from the forest page to the mushroom page; nobody loses a finished page (once per save, flag kbf)
rep("s.cdx=[...C].filter(id=>IT[id]&&IT[id].k==='card')}","if(!s.kbf){if(C.has('c_mbear'))C.add('c_kbear');else if(kbMush().every(id=>C.has(id)))C.add('c_mbear');s.kbf=1}s.cdx=[...C].filter(id=>IT[id]&&IT[id].k==='card')}")
rep("cdx:Array.isArray(me.cdx)?me.cdx:[],cq:","cdx:Array.isArray(me.cdx)?me.cdx:[],kbf:1,cq:")
rep("function adoptMob(m){","const kbMush=()=>{const L=(MAPS.mushwood&&MAPS.mushwood.bands||[]).flatMap(b=>b.t.flatMap(e=>(MT[e[0]].dr||[]).map(d=>d[0]))).filter(id=>IT[id]&&IT[id].k==='card');return L.length?L:['-']};\nfunction adoptMob(m){")
done()
