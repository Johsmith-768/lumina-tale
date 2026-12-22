# v0.9.940 ปรมาจารย์กระบี่ (src/js/25o_jm_look.js, 35e_jm.js; 25n + 35d now serve both jobs through jyJob). Hooks below.
import os,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');sys.path.insert(0,R+'/tools')
from srcpatch import rep,done
rep("const VER='0.9.939',NEWSD='22 ธ.ค.',NEWSN=93;","const VER='0.9.940',NEWSD='22 ธ.ค.',NEWSN=95;")
rep("(ใช้ท่าไม้ตายตอนจังหวะเต็ม 100 ครั้ง)'];","(ใช้ท่าไม้ตายตอนจังหวะเต็ม 100 ครั้ง)','🗡️ อาชีพขั้น 3 ปรมาจารย์กระบี่: จอมยุทธ Lv 60 + Job 45 ไปหาครูฝึกอาชีพได้เลย กระบี่แสง 7 เล่มบินสู้เอง พุ่งฟันทั้งแถว และกระบี่ยักษ์จากฟ้า','👘 ชุดขั้น 3: เซียนจันทรา (ชุดประจำ) · สกินเพลิงชาดกลายเป็นจักรพรรดิอสนี · สกินไผ่หยกกลายเป็นเทพกระบี่บัวหยก'];")
rep("if(o.c==='jy')return;const c=Math.cos","if(jyJob(o.c))return;const c=Math.cos")
rep("if(a>.15&&a<.85&&c!=='jy'){","if(a>.15&&a<.85&&!jyJob(c)){")
rep("else if(c==='jy'&&wt==='sword'){jyBlade(t,o,EP)}","else if(jyJob(c)&&wt==='sword'){jyBlade(t,o,EP,c)}")
rep("jy:me.c==='jy'?(me.jyS|0)>>1:0,","jy:jyJob(me.c)?Math.min(7,(me.jyS|0)>>1)|(me.jmh?8:0):0,")
rep("case'jyb':case'jyd':case'jyp':jyExec(id,m,l,T,tx,ty);break;","case'jyb':case'jyd':case'jyp':jyExec(id,m,l,T,tx,ty);break;\n  case'jmf':case'jmd':case'jmu':jmExec(id,m,l,T);break;")
rep("if(id==='jyb'||id==='jyd'||id==='jyp')return jyReq(id);","if(id==='jyb'||id==='jyd'||id==='jyp'||id==='jmf'||id==='jmd'||id==='jmu')return jyReq(id);")
rep("jyu:me.jyu|0,","jyu:me.jyu|0,jmh:me.jmh?1:0,")
rep("s.jyu=cl(s.jyu|0,0,9999);","s.jyu=cl(s.jyu|0,0,9999);s.jmh=s.jmh?1:0;")
rep("return I&&I.skn&&SKN[I.skn]?I.skn:(msFull(p)?'lset':'')}","return I&&I.skn&&SKN[I.skn]?jySkn(p,I.skn):(msFull(p)?'lset':'')}")
rep("cd.style.width=(me.cast&&","cd.style.width=jyCdW(id,t)||(me.cast&&")
s=open(R+'/src/js/31_dialogs_quests_trade.js').read();i=s.index("if(me.c==='jy'){openDlg(n.n,");j=s.index("return}",i)+7
rep(s[i:j],"")
rep("Job Lv ${me.jlv} / 50</p>`,n);return}\n if(isSecond(me.c))","Job Lv ${me.jlv} / 50</p>${me.c==='jm'?jyRow()+jmRow():''}`,n,'job');return}\n if(isSecond(me.c))")
rep("และมีสกิลใหม่ 3 อย่าง ลองไปปราสาทน้ำแข็งหรือหอคอยบททดสอบเพื่อเก็บเลเวล</p>`)","และมีสกิลใหม่ 3 อย่าง ลองไปปราสาทน้ำแข็งหรือหอคอยบททดสอบเพื่อเก็บเลเวล</p>`)+(me.c==='jy'?jyRow():'')")
done()
