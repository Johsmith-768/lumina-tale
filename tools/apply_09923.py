# v0.9.923 บันทึกการเดินทาง (journal): src/js/38b_journal.js + hooks (boss kill, death, menu button, save fields).
import os,sys,shutil
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
o=open(R+'/src/order.txt').read()
if 'js/38b_journal.js' not in o:open(R+'/src/order.txt','w').write(o.replace('js/38_anticheat_shop.js\n','js/38_anticheat_shop.js\njs/38b_journal.js\n'))
shutil.copy('/tmp/v89/38b_journal.js',R+'/src/js/38b_journal.js')
sys.path.insert(0,R+'/tools')
from srcpatch import rep,done
rep("if(T.boss)cnt('b');","if(T.boss){cnt('b');jrBoss(T)}")
rep("function die(){me.sts={};","function die(){jrDeath();me.sts={};")
rep('<button data-act="pet">สัตว์เลี้ยง</button>','<button data-act="pet">สัตว์เลี้ยง</button><button data-act="jr">📖 บันทึกการเดินทาง</button>')
rep("else if(a==='pet')petUI();","else if(a==='pet')petUI();else if(a==='jr')jrUI();")
rep("pdex:me.pdex&&typeof me.pdex==='object'?me.pdex:{},","pdex:me.pdex&&typeof me.pdex==='object'?me.pdex:{},jr:Array.isArray(me.jr)?me.jr.slice(-150):[],jdy:me.jdy||null,jf:me.jf||{},jmp:me.jmp||[],jbs:me.jbs||[],jc:me.jc||'',jsq:me.jsq|0,jlm:me.jlm|0,")
rep("for(const p of s.pens){o[p.d]=1;if(p.rc)o[p.d+'*']=1}s.pdex=o}","for(const p of s.pens){o[p.d]=1;if(p.rc)o[p.d+'*']=1}s.pdex=o}\n s.jr=(Array.isArray(s.jr)?s.jr:[]).filter(e=>e&&typeof e==='object'&&typeof e.s==='string').slice(-150).map(e=>({t:+e.t||0,k:String(e.k||'f').slice(0,3),m:String(e.m||'').slice(0,24),s:e.s.slice(0,60),n:String(e.n||'').slice(0,80),b:e.b?1:0}));\n {const d=s.jdy;s.jdy=d&&typeof d==='object'?{n:Math.max(1,d.n|0),l:String(d.l||'').slice(0,12),g:d.g&&typeof d.g==='object'?d.g:{}}:null}s.jf=s.jf&&typeof s.jf==='object'?s.jf:{};s.jmp=Array.isArray(s.jmp)?s.jmp.filter(x=>typeof x==='string').slice(0,60):[];s.jbs=Array.isArray(s.jbs)?s.jbs.filter(x=>typeof x==='string').slice(-80):[];s.jc=typeof s.jc==='string'?s.jc:'';s.jsq=s.jsq|0;s.jlm=s.jlm|0;")
rep("const VER='0.9.922',NEWSD='20 ธ.ค.',NEWSN=77;","const VER='0.9.923',NEWSD='20 ธ.ค.',NEWSN=78;")
rep("จิ้งจอกทรายตะวันออกมาตอนคาราวานอยู่ที่โอเอซิส'];","จิ้งจอกทรายตะวันออกมาตอนคาราวานอยู่ที่โอเอซิส','📖 บันทึกการเดินทาง (เมนู ☰): เกมจดเรื่องราวของตัวละครให้อัตโนมัติ ทั้งครั้งแรก บอส เพื่อน สัตว์เลี้ยง และของที่ระลึกตอนครบวัน'];")
done()
