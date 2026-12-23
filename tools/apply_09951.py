# v0.9.951 three knights with their own look (src/js/38k_knights.js, dv keys kn*).
import os,sys,re
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');sys.path.insert(0,R+'/tools')
p=R+'/src/data/mobs.json';s=open(p,encoding='utf-8').read()
for n,k,h in(('อัศวินน้ำแข็ง','knice',74),('อัศวินศพ','kndead',60),('อัศวินดารา','knstar',80)):
    s,c=re.subn(r'(\{"n":"'+n+r'"[^\n]*?"d":"fknight")(,"hue":\d+)?,"r":18,"h":56',r'\1,"dv":"'+k+'","r":18,"h":'+str(h),s);assert c==1,(n,c)
open(p,'w',encoding='utf-8').write(s)
d=open(R+'/handoff/drafts/knights3_draft.js',encoding='utf-8').read();d=d[d.index('const KNA='):]
a='return{c_fknight:ice,c_dkn:dead,c_stk:star}})();';assert d.count(a)==1
open(R+'/src/js/38k_knights.js','w',encoding='utf-8').write('''/* ===== v0.9.951 three knights with their own look (owner 23 ธ.ค. "ทำเลย"). T.dv picks the art: knice kndead knstar; T.d stays "fknight". Same rules as 38j_ghosts.js: motion on ph (one 6.2832 loop), GHK = thin outer line.
   The raid boss อัศวินผู้คุมหอคอย keeps the old knight (nFknight). The chief นักล่าดาวตก is a copy of อัศวินดารา and follows its look. ===== */
'''+d.replace(a,'return{knice:ice,kndead:dead,knstar:star}})();').rstrip()+'''
Object.assign(NMOB,KNA);for(const k in KNA)GHK.add(k);Object.assign(XHAT,{knice:null,knstar:null,kndead:[4,-58,17,.08]});
''')
o=R+'/src/order.txt';q=open(o).read()
if '38k_knights' not in q:open(o,'w').write(q.replace('js/38j_ghosts.js\n','js/38j_ghosts.js\njs/38k_knights.js\n'))
from srcpatch import rep,done
rep("const VER='0.9.950',NEWSD='23 ธ.ค.',NEWSN=105;","const VER='0.9.951',NEWSD='23 ธ.ค.',NEWSN=106;")
rep("ตีแล้วดูด SP และดรอปการ์ดของตัวเอง'];","ตีแล้วดูด SP และดรอปการ์ดของตัวเอง','⚔️ อัศวินน้ำแข็ง อัศวินศพ และอัศวินดารา มีหน้าตาของตัวเองแล้ว ทั้งในแมพและบนการ์ด'];")
done()
