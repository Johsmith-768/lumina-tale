import sys
P=sys.argv[1] if len(sys.argv)>1 else 'index.html'
s=open(P).read()
def rep(a,b,n=1):
    global s;c=s.count(a);assert c==n,(a[:70],c);s=s.replace(a,b)
rep("function tutLine(){",open('tools/v0923.js').read()+"function tutLine(){")
# kills, drawing, proximity
rep("if(me&&Array.isArray(ps)&&ps.includes(my6())){questKill(t);","if(me&&Array.isArray(ps)&&ps.includes(my6())){questKill(t);sqKill(T);")
rep("if(me&&me.tut&&me.tut<=5)Ls.push([me.y+1,()=>drawTutArrow(t)]);","if(me&&me.tut&&me.tut<=5)Ls.push([me.y+1,()=>drawTutArrow(t)]);if(me){sqTick();if(MAP&&MAP.id==='field'&&vis(SQS.x,SQS.y))Ls.push([SQS.y,()=>drawStatue(t)]);Ls.push([-1e9,()=>drawSqSpots(t,0)]);Ls.push([1e9,()=>drawSqSpots(t,1)]);if(!(me.tut&&me.tut<=5))Ls.push([1e9+1,()=>drawSqArrow(t)])}")
# HUD line
rep("setH($('#buffs'),tutLine()+","setH($('#buffs'),tutLine()+sqLine()+")
rep("$('#buffs').addEventListener('click',e=>{if(e.target.closest('[data-qh]')){qOpen=!qOpen;qAuto=0;hudT=0}});","$('#buffs').addEventListener('click',e=>{if(e.target.closest('[data-sqo]')){sqUI();return}if(e.target.closest('[data-qh]')){qOpen=!qOpen;qAuto=0;hudT=0}});")
# Lumi hub: story box + hint bubble
rep("const bub=kv==='hub'?(out?'เดินทางเหนื่อยไหมคะ? ให้ลูมิช่วยอะไรดี':'ยินดีต้อนรับสู่บริการลูมิค่ะ วันนี้ให้ช่วยอะไรดีคะ?')","const bub=kv==='hub'?(sqSt()&&sqSt().k!=='talk'&&R()<.5?SQH[Math.min(sqS().c,SQH.length-1)]:out?'เดินทางเหนื่อยไหมคะ? ให้ลูมิช่วยอะไรดี':'ยินดีต้อนรับสู่บริการลูมิค่ะ วันนี้ให้ช่วยอะไรดีคะ?')")
rep(" if(kv==='hub'){const mats=kMats(),"," if(kv==='hub'){b+=sqLumiBox();const mats=kMats(),")
rep("  if(out)b=`<div class=\"ktl\">","  if(out)b+=`<div class=\"ktl\">")
rep("  else b=`<div class=\"ktl\"><button class=\"tl t1\" data-kv=\"stor\"","  else b+=`<div class=\"ktl\"><button class=\"tl t1\" data-kv=\"stor\"")
rep("function storUI(n,msg){","let sqLN=null;function storUI(n,msg){sqLN=n;")
# clicks
rep("if(d.isort){invSort=d.isort;invUI();return}","if(d.isort){invSort=d.isort;invUI();return}if(d.sqt){sqTalk();if(sqLN&&dlgKind==='stor')storUI(sqLN);else closeDlg();return}if(d.sqnav){const q=sqS();q.nv=q.nv?0:1;save();sqUI();return}")
# menu
rep('<button data-act="star">⭐ ดาว</button>','<button data-act="star">⭐ ดาว</button><button data-act="sq">📖 ตามหาลูมินา</button>')
rep("else if(a==='star')starUI();","else if(a==='star')starUI();else if(a==='sq')sqUI();")
# save
rep("stp:me.stp|0,sta:me.sta||null,","stp:me.stp|0,sta:me.sta||null,sq:me.sq||null,")
rep("s.skh=s.skh?1:0;stSane(s);","s.skh=s.skh?1:0;stSane(s);sqSane(s);")
rep("const VER='0.9.22',NEWSD='10 ธ.ค.',NEWSN=10;","const VER='0.9.23',NEWSD='10 ธ.ค.',NEWSN=11;")
rep("CRIT ได้ถาวร สูงสุด 170 ดาว · เมนู ⭐ ดาว'];","CRIT ได้ถาวร สูงสุด 170 ดาว · เมนู ⭐ ดาว','📖 เนื้อเรื่องหลัก \"ตามหาเทพธิดาลูมินา\" เปิดบท 1–2 แล้ว: คุยกับลูมิ (คลังของ) เพื่อเริ่ม · สมุดเควสต์ในเมนู · ปุ่มนำทางลูกศรทอง · เก็บขนนกแสงให้ครบ 8 ชิ้น'];")
open(P,'w').write(s);print('ok')
