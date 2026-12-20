# v0.9.89 pets: pen (me.pens, 6), pet book (me.pdex), skill at closeness 900 (PSKD heal/mana/bite), 6 late pets. New src/js/32b_petpen.js.
import os,sys,shutil
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
o=open(R+'/src/order.txt').read()
if 'js/32b_petpen.js' not in o:
    assert 'js/32_input_pets_vending.js\n' in o
    open(R+'/src/order.txt','w').write(o.replace('js/32_input_pets_vending.js\n','js/32_input_pets_vending.js\njs/32b_petpen.js\n'))
shutil.copy('/tmp/v89/32b_petpen.js',R+'/src/js/32b_petpen.js')
sys.path.insert(0,R+'/tools')
from srcpatch import rep,done
rep("if(me.pet){toast('มีสัตว์เลี้ยงอยู่แล้ว ปล่อยตัวเดิมก่อน (เมนู ☰ → สัตว์เลี้ยง)');return false}",
    "if(me.pet&&penArr().length>=PEN_MAX){toast('มีสัตว์เลี้ยงอยู่แล้วและคอกเต็ม (6 ตัว) ปล่อยตัวเดิมก่อน (เมนู ☰ → สัตว์เลี้ยง)');return false}")
rep("if(R()*100<ch){me.pet={d:T.d,n:T.n,cl:250,hu:70};","if(R()*100<ch){if(me.pet)penArr().push(me.pet);pdexAdd(T.d);me.pet={d:T.d,n:T.n,cl:250,hu:70};")
rep("pet:me.pet||null,","pet:me.pet||null,pens:Array.isArray(me.pens)?me.pens:[],pdex:me.pdex&&typeof me.pdex==='object'?me.pdex:{},")
rep("rb:s.pet.rb?1:0}}","rb:s.pet.rb?1:0}}s.pens=(Array.isArray(s.pens)?s.pens:[]).filter(p=>p&&typeof p==='object'&&PETS[p.d]).slice(0,6).map(p=>({d:p.d,n:clip(String(p.n||''),12)||'สัตว์เลี้ยง',cl:cl(+p.cl||0,0,1000),hu:cl(+p.hu||0,0,100),rb:p.rb?1:0}));{const o={},q=s.pdex&&typeof s.pdex==='object'?s.pdex:{};for(const d in PETS)if(q[d])o[d]=1;if(s.pet)o[s.pet.d]=1;for(const p of s.pens)o[p.d]=1;s.pdex=o}")
rep("  bfgRegen(D,dt);","  bfgRegen(D,dt);petSkTick(D);")
rep(" else if(d.pfeed){"," else if(d.pstore){penStore();petUI()}\n else if(d.ppen!=null){penSwap(+d.ppen);petUI()}\n else if(d.pfeed){")
rep("const VER='0.9.88',NEWSD='19 ธ.ค.',NEWSN=72;","const VER='0.9.89',NEWSD='20 ธ.ค.',NEWSN=73;")
rep("(มุมซ้ายบน)'];","(มุมซ้ายบน)','สัตว์เลี้ยง: คอกเก็บได้ 6 ตัว สลับได้ · สมุดสัตว์เลี้ยง · สนิทถึง 900 ได้สกิล (ฮีล/ส่งพลังเวท/ช่วยตี) · สัตว์เลี้ยงใหม่ 6 ชนิด เช่น อินทรีพายุ แมงกะพรุนวิญญาณ ดรอนนักล่า'];")
done()
