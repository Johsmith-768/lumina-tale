# v0.9.954 three imps, two golems, two dragon bosses with their own look (src/js/38n_imps_dragons.js).
import os,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');sys.path.insert(0,R+'/tools')
d=open(R+'/handoff/drafts/fire7_draft.js',encoding='utf-8').read();d=d[d.index('const FRA='):]
open(R+'/src/js/38n_imps_dragons.js','w',encoding='utf-8').write('''/* ===== v0.9.954 imps, golems and the two dragon bosses with their own look (owner 23 ธ.ค. "ทำเลย3กลุ่ม"). T.dv: imfire imflame imshade lgvolc lgmete fdking fdstar; T.d stays imp / lgolem / fdragon. These monsters are made in 02_data.js, so the keys are set here by name (rainbow copies start with the same name). Same rules as 38j_ghosts.js.
   ร่างเงามังกรดารา (the shadow the star dragon calls) wears its master's look. ===== */
'''+d.rstrip()+'''
Object.assign(NMOB,FRA);for(const k in FRA)GHK.add(k);Object.assign(XHAT,{imfire:[2,-45,17,-.05],imflame:null,imshade:null,lgvolc:[9,-70,20,.05],lgmete:null});
for(const[n,k,h]of[['อิมป์เพลิง','imfire',64],['วิญญาณเปลวเพลิง','imflame',70],['ปีศาจเงา','imshade',70],['โกเลมลาวา','lgvolc',104],['โกเลมอุกกาบาต','lgmete',122],['ราชามังกรอัคนี','fdking',160],['มังกรดาราอนันต์','fdstar',172],['ร่างเงามังกรดารา','fdstar',172]])for(const T of MT)if(T.n.startsWith(n)&&['imp','lgolem','fdragon'].includes(T.d)){T.dv=k;delete T.hue;T.h=T.un?Math.round(h*1.75):h}
''')
o=R+'/src/order.txt';q=open(o).read()
if '38n_imps' not in q:open(o,'w').write(q.replace('js/38m_bats_cores.js\n','js/38m_bats_cores.js\njs/38n_imps_dragons.js\n'))
from srcpatch import rep,done
rep("const VER='0.9.953',NEWSD='23 ธ.ค.',NEWSN=108;","const VER='0.9.954',NEWSD='23 ธ.ค.',NEWSN=109;")
rep("และแกนพลังทั้งสองแบบ มีหน้าตาใหม่ของตัวเองครบแล้ว'];","และแกนพลังทั้งสองแบบ มีหน้าตาใหม่ของตัวเองครบแล้ว','🐉 บอสมังกรสองตัววาดใหม่ทั้งหมด: ราชามังกรอัคนีกางปีกเพลิง และมังกรดาราอนันต์ที่ขดตัวเป็นอนันต์ · อิมป์เพลิง วิญญาณเปลวเพลิง ปีศาจเงา โกเลมลาวา และโกเลมอุกกาบาต ก็มีหน้าตาของตัวเองแล้ว'];")
done()
