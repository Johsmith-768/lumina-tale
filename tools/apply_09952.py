# v0.9.952 skeletons, two skeleton kings and the chief นักล่าดาวตก with their own look (src/js/38l_skeletons.js, dv keys sk*).
import os,sys,re
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');sys.path.insert(0,R+'/tools')
p=R+'/src/data/mobs.json';s=open(p,encoding='utf-8').read()
for n,d,k,h0,h in(('ทหารโครงกระดูก','skel','sksold',52,62),('โครงกระดูกผู้แสวงบุญ','skel','skpilg',52,68),('ทหารองครักษ์ศพ','skel','skguard',52,76),('ราชาโครงกระดูก','sking','sksand',112,140),('ราชันย์ศพ','sking','skcorp',112,152)):
    s,c=re.subn(r'(\{"n":"'+n+r'"[^\n]*?"d":"'+d+r'")(,"hue":\d+)?,"r":(\d+),"h":'+str(h0)+r'\b',r'\1,"dv":"'+k+r'","r":\3,"h":'+str(h),s);assert c==1,(n,c)
open(p,'w',encoding='utf-8').write(s)
d=open(R+'/handoff/drafts/skel6_draft.js',encoding='utf-8').read();d=d[d.index('const SKA='):]
a='return{c_skel:sold,c_pilg:pilg,_guard:guard,c_skking:kingS,c_ckng:kingC,c_shunt:hunt}})();';assert d.count(a)==1
open(R+'/src/js/38l_skeletons.js','w',encoding='utf-8').write('''/* ===== v0.9.952 skeletons, kings and the meteor hunter with their own look (owner 23 ธ.ค. "ทำเลย"). T.dv picks the art: sksold skpilg skguard sksand skcorp skhunt; T.d stays skel / sking / fknight. Same rules as 38j_ghosts.js: motion on ph (one 6.2832 loop), GHK = thin outer line.
   Copies follow their base: chief ขุนพลโครงกระดูก, the king's called soldiers, rainbow forms. ===== */
'''+d.replace(a,'return{sksold:sold,skpilg:pilg,skguard:guard,sksand:kingS,skcorp:kingC,skhunt:hunt}})();').rstrip()+'''
Object.assign(NMOB,SKA);for(const k in SKA)GHK.add(k);Object.assign(XHAT,{sksold:null,skguard:null,skhunt:null,skpilg:[3,-61,17,.05]});
{const B=MINI.starfall&&MT[MINI.starfall.t];if(B){B.dv='skhunt';B.h=98}}
''')
o=R+'/src/order.txt';q=open(o).read()
if '38l_skeletons' not in q:open(o,'w').write(q.replace('js/38k_knights.js\n','js/38k_knights.js\njs/38l_skeletons.js\n'))
from srcpatch import rep,done
rep("const VER='0.9.951',NEWSD='23 ธ.ค.',NEWSN=106;","const VER='0.9.952',NEWSD='23 ธ.ค.',NEWSN=107;")
rep("และอัศวินดารา มีหน้าตาของตัวเองแล้ว ทั้งในแมพและบนการ์ด'];","และอัศวินดารา มีหน้าตาของตัวเองแล้ว ทั้งในแมพและบนการ์ด','💀 โครงกระดูก 3 ตัว ราชาโครงกระดูก ราชันย์ศพ และนักล่าดาวตก มีหน้าตาใหม่ของตัวเอง ทั้งในแมพและบนการ์ด'];")
done()
