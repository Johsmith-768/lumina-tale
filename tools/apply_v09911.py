import sys,os,json
sys.path.insert(0,'tools')
# --- new parts first (order.txt is read by srcpatch on import) ---
K=open('src/js/25p_knight_look.js').read();H=K[K.index("{const hi=(w"):K.index("Object.assign(SKN,{\nknA")]
drop=('/*','const chest=','const tass=','const rose=','const thorn=','const scales=','const horn=')
H='\n'.join(l for l in H.split('\n') if l.strip() and not l.startswith(drop)).replace(",lo=(w,...P)=>jS('rgba(16,18,46,.34)',w,...P)","")
t=open('/home/claude/mock/jobs5/jobs5_draft.js').read();b=t[t.index("/*HELP*/")+8:]
i=b.index("/* wide sleeves in the staff");j=b.index("const D5={");b=b[:i]+b[j:]
a="tab(t,'#2f8f86','10,60,66',5.8,12.4,'#f0c65a',s=>{fea(s*.6,-8,Math.PI,0,0,'#fff','#fff')});";assert a in b;b=b.replace(a,"tab(t,'#2f8f86','10,60,66',5.8,12.4,'#f0c65a');")
i=b.index("window.HAIRX=HAIR");b=b[:i]
a="SKN['j5_'+k]=d}";assert a in b;b=b.replace(a,"SKN[k]=d}")
b=b.rstrip()+"\nfor(const c of['wz','wl','ht','rg','pr','ab'])CLK[c]=D5[c+'A'];\nD5.rgA.wolf=1}\n"
head="""/* ===== v0.9.9911 mage, archer and priest lines: new outfits, two lines each, same format as 25p. xxA = the job's own clothes (CLK), xxB = special outfit that grows with the job (jySkn, unlocked in 35h).
   wzA/wlA โหรดารา · wzB/wlB ผลึกเหมันต์ (sk_wzb) | htA/rgA ปักษาวายุ · htB/rgB จิ้งจอกสนธยา (sk_htb) | prA/abA กระจกรุ่งอรุณ · prB/abB ไข่มุกสมุทร (sk_prb)
   slv = wide sleeves put over the arms in a weapon stance (stSlv) · wolf = keeps the wolf at the side · skn 'job0' = the old job clothes (NPCs) ===== */
function stSlv(o,c,x0,y0,x1,y1){const S=skOf(o,c),q=S&&S.slv;if(q)jSleeve(x0,y0,x1,y1+.6,q.L,q.col,q.hem,q.trim,q.pat)}
"""
open('src/js/25q_jobs5_look.js','w').write(head+H+b)
open('src/js/35h_job_skins.js','w').write("""/* ===== v0.9.9911 special outfits of the mage, archer and priest lines: beat 50 bosses as the second or third job (me.jkb = {wz,ht,pr}). Outfits: 25q ===== */
const JKN=50,JKL={wz:['sk_wzb','ผลึกเหมันต์','จอมเวท'],ht:['sk_htb','จิ้งจอกสนธยา','นักธนู'],pr:['sk_prb','ไข่มุกสมุทร','พระ']},JK3={wl:'wz',rg:'ht',ab:'pr'},jkLine=c=>JK3[c]||(Object.hasOwn(JKL,c)?c:''),
 jkN=o=>{const r={};for(const k in JKL)r[k]=cl((o&&typeof o==='object'&&o[k])|0,0,9999);return r};
function jkBoss(){if(!me||me.gm)return;const l=jkLine(me.c);if(!l)return;const[id,,w]=JKL[l],q=me.jkb=jkN(me.jkb);q[l]=Math.min(9999,q[l]+1);if(jyHas(id))return;if(q[l]>=JKN)jySkin(id,'ล้มบอสครบ 50 ตัวในสาย'+w);else if(q[l]%10===0)toast(`👘 ล้มบอสในสาย${w} ${q[l]}/${JKN}`)}
const jkRow=()=>{const l=me&&jkLine(me.c);if(!l)return'';const[id,n,w]=JKL[l],h=jyHas(id);return`<div class="req"><div><span>👘 ${n} · ล้มบอสในสาย${w}</span><span class="${h?'ok':'no'}">${h?'ได้แล้ว':`${Math.min(JKN,jkN(me.jkb)[l])}/${JKN}`}</span></div></div>`};
""")
o=open('src/order.txt').read()
for x,y in(('js/25p_knight_look.js','js/25q_jobs5_look.js'),('js/35g_knight_skins.js','js/35h_job_skins.js')):
    if y not in o:o=o.replace(x+'\n',x+'\n'+y+'\n')
open('src/order.txt','w').write(o)
from srcpatch import rep,done
# one place decides which clothes are worn
rep("const CLK={};","const CLK={};const skOf=(o,c)=>o.skn&&SKN[o.skn]||(o.skn==='job0'?null:CLK[c])||null;")
rep("SK=o.skn&&SKN[o.skn]||CLK[c]||null,J=SK?Object.assign({},CJ[c]||CJ.nv,SK.p):(CJ[c]||CJ.nv),P=J,wt=","SK=skOf(o,c),J=SK?Object.assign({},CJ[c]||CJ.nv,SK.p):(CJ[c]||CJ.nv),P=J,wt=")
rep("{const SK=o.skn&&SKN[o.skn]||CLK[c]||null,J=SK?","{const SK=skOf(o,c),J=SK?")
rep("if(LC[c])bracer(c);","if(LC[c]&&!SK)bracer(c);")
rep("if(!o.dead&&!SK)cExtra(c,o,t);","if(!o.dead&&!SK)cExtra(c,o,t);if(SK&&SK.wolf&&!o.dead&&!o.sit)petWolf(t,o.mv,idPh(o)*3);")
# sleeves over the arms; elbow and cuff were black because shd() could not read its own rgb() answer
rep("if(bx!=null)stArm2(-6.5,-30.5,bx,by,shd(col,-.18),0,rel);","if(bx!=null){stArm2(-6.5,-30.5,bx,by,shd(col,-.18),0,rel);stSlv(o,c,-6.5,-30.5,bx,by)}")
rep("{stArm2(7.6,-30,fx,fy,col,0,1,1);","{stArm2(7.6,-30,fx,fy,col,0,1,1);stSlv(o,c,7.6,-30,fx,fy);")
rep("else stArm2(6.5,-30.5,fx,fy,col,0,rel);","else{stArm2(6.5,-30.5,fx,fy,col,0,rel);stSlv(o,c,6.5,-30.5,fx,fy)}")
rep("const hx3=c=>{c=String(c||'#ccc').replace('#','');","const hx3=c=>{c=String(c||'#ccc');if(c.startsWith('rgb')){const q=c.match(/[\\d.]+/g)||[];return[0,1,2].map(i=>Math.round(+q[i])||0)}c=c.replace('#','');")
rep("ir=o.skn&&SKN[o.skn]&&SKN[o.skn].ir||(c==='gx'?","ir=o.skn&&SKN[o.skn]&&SKN[o.skn].ir||(o.skn!=='job0'&&JIR[c]||(c==='gx'?")
rep("c==='ab'?'#ffd84a':FIRIS[L])||'#6a4a30'","c==='ab'?'#ffd84a':FIRIS[L]))||'#6a4a30'")
rep("const CLK={};","const JIR={wz:'#7a6af0',wl:'#a06aff',ht:'#2aa08a',rg:'#e0a020',pr:'#c0709a',ab:'#ffb03a'};const CLK={};")
rep("const CPQN={n:'บาทหลวงเฝ้าวิหาร',k:'cpq',x:1205,y:2480,c:'pr',","const CPQN={n:'บาทหลวงเฝ้าวิหาร',k:'cpq',x:1205,y:2480,c:'pr',skn:'job0',")
# unlock, save, job master
rep("const jySkn=(p,k)=>p.c==='rk'?","const jySkn=(p,k)=>p.c==='wl'&&k==='wzB'?'wlB':p.c==='rg'&&k==='htB'?'rgB':p.c==='ab'&&k==='prB'?'abB':p.c==='rk'?")
rep("try{knBoss(T)}catch(e){}","try{knBoss(T);jkBoss()}catch(e){}")
rep("knb:me.knb|0,","knb:me.knb|0,jkb:jkN(me.jkb),")
rep("s.knb=cl(s.knb|0,0,9999);","s.knb=cl(s.knb|0,0,9999);s.jkb=jkN(s.jkb);")
rep("me.c==='rk'?knRow():''","me.c==='rk'?knRow():jkRow()")
rep("me.c==='kn'?knRow():''","me.c==='kn'?knRow():jkRow()")
I=lambda k,n,c,j,d:' "%s":%s'%(k,json.dumps({"n":n,"k":"eq","sl":"skin","ic":"skin","skn":k[3:5]+'B',"c":c,"cs":0,"w":10,"s":0,"uq":1,"nt":1,"jobs":j,"d":d+' (เปลี่ยนหน้าตาอย่างเดียว ไม่มีสเตตัส) · ใส่หมวกโชว์ได้ · ได้จากการล้มบอสครบ 50 ตัวในสาย'+{'wz':'จอมเวท','ht':'นักธนู','pr':'พระ'}[j]},ensure_ascii=False,separators=(',',':')))
s=open('src/data/items.json').read();m='ได้จากการล้มมังกรโบราณในฐานะอัศวิน"}';assert s.count(m)==1
if 'sk_wzb' not in s:
    s=s.replace(m,m+',\n '+',\n '.join([I('sk_wzb','สกินผลึกเหมันต์','#7accf0','wz','ชุดคลุมน้ำแข็งขอบขนนุ่ม เป็นปราชญ์วิญญาณแล้วมีมงกุฎและพัดผลึก'),I('sk_htb','สกินจิ้งจอกสนธยา','#e07a38','ht','ชุดหูจิ้งจอกลายใบเมเปิล เป็นพรานพายุแล้วมีเก้าหาง'),I('sk_prb','สกินไข่มุกสมุทร','#6ad4e0','pr','ชุดฟ้าทะเลประดับไข่มุก เป็นนักบุญรุ่งอรุณแล้วมีเปลือกหอยใหญ่ข้างหลัง')]))
    json.loads(s);open('src/data/items.json','w').write(s)
    import srcpatch
    for f in srcpatch.F:
        if f.endswith('items.json'):srcpatch.F[f]=s
rep("VER='0.9.9910',NEWSD='24 ธ.ค.',NEWSN=163;","VER='0.9.9911',NEWSD='25 ธ.ค.',NEWSN=166;")
rep("และใส่หมวกได้ทุกใบ'];","และใส่หมวกได้ทุกใบ','💪 แก้ข้อศอกเป็นสีดำตอนถือคทา ธนู และอาวุธสองมือ','👘 ชุดพิเศษ 3 ชุด ผลึกเหมันต์ จิ้งจอกสนธยา ไข่มุกสมุทร: ล้มบอสครบ 50 ตัวในสายของตัวเอง · ดูความคืบหน้าที่ครูฝึกอาชีพ','✨ สายจอมเวท นักธนู และพระ ขั้น 2 กับขั้น 3 ได้ชุดใหม่ทั้งหมด เห็นทรงผมเต็มๆ'];")
done()
