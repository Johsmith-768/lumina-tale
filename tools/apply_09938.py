# v0.9.938 จอมยุทธ (src/js/25n_jomyut_look.js, 35d_jomyut.js, items "jomyut"). Hooks below.
import os,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');sys.path.insert(0,R+'/tools')
from srcpatch import rep,done
rep("const VER='0.9.937',NEWSD='22 ธ.ค.',NEWSN=91;","const VER='0.9.938',NEWSD='22 ธ.ค.',NEWSN=93;")
import re
s=open(R+'/src/js/39_start_news.js').read();i=s.index('const NEWS=');j=s.index("'];",i);tail=s[j-60:j+3]
rep(tail,tail[:-3]+"','⚔️ อาชีพใหม่ จอมยุทธ: นักดาบ Job 40 ไปหาครูฝึกอาชีพได้เลย กระบี่มือเดียว ตีเร็ว สะสมจังหวะเรียกกระบี่แสง 5 เล่ม แล้วปล่อยกระบี่พันกลีบ','👘 ชุดจอมยุทธ 3 แบบ: จันทร์คราม (ชุดประจำ) · เพลิงชาด (ล้มอสนีกาฬเอง) · ไผ่หยก (ใช้ท่าไม้ตายตอนจังหวะเต็ม 100 ครั้ง)'];")
# stats
rep("*(1-(eb.luas||0)/100),draw=(1400-s.agi*14-s.dex*4)*dm,","*(1-(eb.luas||0)/100),JX=jyDer(p,(1400-s.agi*14-s.dex*4)*dm),draw=(1400-s.agi*14-s.dex*4)*dm*(JX?JX[0]:1),")
rep("+L(p,'rpd')*4+act(p,'impo'))*(1+((eb.atkP||0)+act(p,'pwt')","+L(p,'rpd')*4+act(p,'impo')+(JX?JX[2]:0))*(1+((eb.atkP||0)+(JX?JX[1]:0)+act(p,'pwt')")
rep("+(eb.flee||0)+L(p,'idg')*3+xf,","+(eb.flee||0)+L(p,'idg')*3+xf+(JX?JX[3]:0),")
# hits, skills, damage taken, tick
rep("if(dmg>0){if(D.x9.str&&!m.pv&&R()<.1","if(dmg>0){jyHit();if(D.x9.str&&!m.pv&&R()<.1")
rep("case'gns':case'aeg':tpExec(id,m,l,T,tx,ty);break;","case'gns':case'aeg':tpExec(id,m,l,T,tx,ty);break;\n  case'jyb':case'jyd':case'jyp':jyExec(id,m,l,T,tx,ty);break;")
rep("function skReq(id){const D=der(me);","function skReq(id){if(id==='jyb'||id==='jyd'||id==='jyp')return jyReq(id);const D=der(me);")
rep("{const z=tpHurt(d);if(z<0)","{const jg=jyGuard(T,m);if(jg){num(me.x,me.y-50,jg,'#9fe6ff',.95);sfx(jg==='ปัด!'?'equip':'miss',.6);return}}{const z=tpHurt(d);if(z<0)")
rep("try{ahTick(dt)}catch(e){}\n if(me.dead)return;","try{ahTick(dt)}catch(e){}try{jyTick(t)}catch(e){}\n if(me.dead)return;")
# save
rep("nml:nmSer(),ln:lnSan(me.ln),","nml:nmSer(),ln:lnSan(me.ln),jyu:me.jyu|0,")
rep("s.ln=lnSan(s.ln);","s.ln=lnSan(s.ln);s.jyu=cl(s.jyu|0,0,9999);")
# presence
rep("lus:luFull(me)?1:0,ln:lnOut(),","lus:luFull(me)?1:0,jy:me.c==='jy'?(me.jyS|0)>>1:0,ln:lnOut(),")
rep("ln:p.ln|0,lnk:o,","ln:p.ln|0,jyn:p.jy|0,lnk:o,")
# look: plain sword, no full-body spin on hit 3
rep("if(SG){SG(t)}else if(wt==='dagger')","if(SG){SG(t)}else if(c==='jy'&&wt==='sword'){jyBlade(t,o,EP)}else if(wt==='dagger')")
rep("if(h.k==='sword'){const c=Math.cos(a*Math.PI*2);","if(h.k==='sword'){if(o.c==='jy')return;const c=Math.cos(a*Math.PI*2);")
rep("if(a>.15&&a<.85){g.save();g.globalAlpha=.35*(1-Math.abs(a-.5)*2);","if(a>.15&&a<.85&&c!=='jy'){g.save();g.globalAlpha=.35*(1-Math.abs(a-.5)*2);")
# job master
rep("function jobUI(n){if(isThird(me.c)){","function jobUI(n){if(me.c==='jy'){openDlg(n.n,`<p>\"${CLS.jy.n}… จังหวะกระบี่ของเจ้าคมขึ้นทุกวัน\"</p><p class=\"note\">Base Lv ${me.lv} · Job Lv ${me.jlv} / 50 · อาชีพขั้น 3 <b>ปรมาจารย์กระบี่</b> จะเปิดในอัปเดตถัดไป</p>${jyRow()}`,n,'job');return}if(isThird(me.c)){")
rep("if(c==='as'){const x=addItem('jur',1)","if(c==='jy'){if(me.eq.shield){me.eq.shield=null;logAdd('<span class=\"j\">ถอดโล่เก็บเข้ากระเป๋า (จอมยุทธใช้กระบี่มือเดียว)</span>')}if(!jyArm(me)){const x=addItem('sword',1);if(x&&equip(x))logAdd('<span class=\"j\">ได้ดาบมือเดียวติดตัวไว้ใช้</span>')}}if(c==='as'){const x=addItem('jur',1)")
# storm hunter reward
rep(" addItem('ah_fang');for(let i=0;i<6;i++)"," addItem('ah_fang');setTimeout(()=>{try{jyAsani()}catch(e){}},2600);for(let i=0;i<6;i++)")
done()
