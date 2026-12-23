# v0.9.953 the last monsters that shared art get their own look (src/js/38m_bats_cores.js, dv keys btcave btnight stspark mrguard drguard crreact crstone).
import os,sys,re
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');sys.path.insert(0,R+'/tools')
M=(('ค้างคาวถ้ำ','btcave',60),('ค้างคาวราตรี','btnight',66),('ประกายดารา','stspark',58),('มนุษย์เงือกองครักษ์','mrguard',90),('ดรอนคุ้มกัน','drguard',72),('แกนปฏิกรณ์','crreact',62),('แกนหินเรือง','crstone',58))
p=R+'/src/data/mobs.json';s=open(p,encoding='utf-8').read()
for n,k,h in M:
    s,c=re.subn(r'(\{"n":"'+n+r'"[^\n]*?"d":"\w+")(,"hue":\d+)?((?:,"alt":1)?,"r":\d+,"h":)\d+',r'\1,"dv":"'+k+r'"\g<3>'+str(h),s);assert c==1,(n,c)
open(p,'w',encoding='utf-8').write(s)
d=open(R+'/handoff/drafts/bats4_draft.js',encoding='utf-8').read();d=d[d.index('const BTA='):]
for n,k,h in M:
    a="'"+n+"':";assert d.count(a)==1,n;d=d.replace(a,k+':')
# the night bat is wider than its sprite box: a little smaller
a='btnight:night,';assert d.count(a)==1;d=d.replace(a,'btnight:(t,ph)=>at(0,0,0,.9,.9,()=>night(t,ph)),')
open(R+'/src/js/38m_bats_cores.js','w',encoding='utf-8').write('''/* ===== v0.9.953 the last monsters that shared art (owner 23 ธ.ค. "ทำเลย,ทำที่เหลือด้วย"). T.dv picks the art: btcave btnight stspark mrguard drguard crreact crstone; T.d stays. Same rules as 38j_ghosts.js: motion on ph (one 6.2832 loop), GHK = thin outer line.
   เกล็ดน้ำแข็ง (nShard), มนุษย์เงือกทหาร (nMerman) and ดรอนนักล่า (RBM.drone) keep their art. ===== */
'''+d.rstrip()+'''
Object.assign(NMOB,BTA);for(const k in BTA)GHK.add(k);Object.assign(XHAT,{btcave:[2,-47,15,-.05],btnight:[2,-52,12,0],stspark:null,mrguard:null,drguard:null,crreact:null,crstone:null});
''')
o=R+'/src/order.txt';q=open(o).read()
if '38m_bats' not in q:open(o,'w').write(q.replace('js/38l_skeletons.js\n','js/38l_skeletons.js\njs/38m_bats_cores.js\n'))
from srcpatch import rep,done
rep("const VER='0.9.952',NEWSD='23 ธ.ค.',NEWSN=107;","const VER='0.9.953',NEWSD='23 ธ.ค.',NEWSN=108;")
rep("และนักล่าดาวตก มีหน้าตาใหม่ของตัวเอง ทั้งในแมพและบนการ์ด'];","และนักล่าดาวตก มีหน้าตาใหม่ของตัวเอง ทั้งในแมพและบนการ์ด','🦇 ค้างคาวถ้ำ ค้างคาวราตรี ประกายดารา เงือกองครักษ์ ดรอนคุ้มกัน และแกนพลังทั้งสองแบบ มีหน้าตาใหม่ของตัวเองครบแล้ว'];")
done()
