import sys
P=sys.argv[1] if len(sys.argv)>1 else 'index.html'
s=open(P).read()
def rep(a,b,n=1):
    global s;c=s.count(a);assert c==n,(a[:70],c);s=s.replace(a,b)
# BUG: the weekly challenge stored its state in me.wk, which is also the walk-cycle phase.
# After the weekly box was created, walking turned me.wk into a string -> NaN leg positions -> a canvas
# gradient threw every frame and the character (and name) vanished while moving.
rep("function wkToday(){if(!me.wk||me.wk.k!==weekKey())me.wk={k:weekKey(),have:0,need:1,cl:0};return me.wk}",
    "function wkToday(){if(me.wk&&typeof me.wk==='object'){if(!me.wkq)me.wkq=me.wk;me.wk=0}if(!me.wkq||me.wkq.k!==weekKey())me.wkq={k:weekKey(),have:0,need:1,cl:0};return me.wkq}")
rep("wk:me.wk||null","wkq:me.wkq||(me.wk&&typeof me.wk==='object'?me.wk:null)")
rep("const dx=me.tx-me.x,dy=me.ty-me.y,dd=Math.hypot(dx,dy);me.mv=dd>2&&!me.cast;",
    "if(typeof me.wk!=='number'||!isFinite(me.wk)){if(me.wk&&typeof me.wk==='object'&&!me.wkq)me.wkq=me.wk;me.wk=0}const dx=me.tx-me.x,dy=me.ty-me.y,dd=Math.hypot(dx,dy);me.mv=dd>2&&!me.cast;")
# drawing never trusts the walk phase
rep("const mv=o.mv,ph=o.wk,","const mv=o.mv,ph=+o.wk||0,")
rep("const q=((o.wk/6.283+k)%1+1)%1","const q=(((+o.wk||0)/6.283+k)%1+1)%1")
rep("P.arm=.12-Math.sin(o.wk)*.6;P.wy=Math.sin(o.wk)*1.2;","P.arm=.12-Math.sin(+o.wk||0)*.6;P.wy=Math.sin(+o.wk||0)*1.2;")
rep("const VER='0.9.31',NEWSD='11 ธ.ค.',NEWSN=18;","const VER='0.9.32',NEWSD='11 ธ.ค.',NEWSN=19;")
rep("ชุดเปลี่ยนเป็นจันทราศักดิ์สิทธิ์'];","ชุดเปลี่ยนเป็นจันทราศักดิ์สิทธิ์','🛠️ แก้บั๊กตัวละครหายตอนเดิน (เกิดหลังเปิดภารกิจรายสัปดาห์) · ภารกิจรายสัปดาห์ยังอยู่ครบ'];")
open(P,'w').write(s);print('ok')
