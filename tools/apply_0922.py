import sys
P=sys.argv[1] if len(sys.argv)>1 else 'index.html'
s=open(P).read()
def rep(a,b,n=1):
    global s;c=s.count(a);assert c==n,(a[:70],c);s=s.replace(a,b)
rep("function gainExp(v,jv){",open('tools/v0922.js').read()+"function gainExp(v,jv){")
# convert extra EXP at the cap
a="pushFx('lvl',me.x,me.y,0,0,me.lv);toast(`Base Level Up! Lv ${me.lv} — ได้แต้มสเตตัส`);logAdd(`<span class=\"l\">Base Level ${me.lv}!</span>`)}"
rep(a,a+"starTick();")
rep("for(const[kk,v]of Object.entries(o))b[kk]=(b[kk]||0)+v}return b}","for(const[kk,v]of Object.entries(o))b[kk]=(b[kk]||0)+v}starBon(p,b);return b}")
# HUD bar
rep("ex=me.lv>=maxLv(me)?100:me.exp/need(me.lv)*100,","stb=stOn(me)&&(me.stp|0)<SPMAX,ex=stb?Math.min(100,me.exp/SPN*100):me.lv>=maxLv(me)?100:me.exp/need(me.lv)*100,")
rep("$('#pEx').textContent=me.lv>=maxLv(me)?'MAX':Math.floor(ex)+'%';","$('#pEx').textContent=stb?'⭐'+Math.floor(ex)+'%':me.lv>=maxLv(me)?'MAX':Math.floor(ex)+'%';")
rep("$('#tEx').textContent=`Base EXP ${ex.toFixed(1)}%`;","$('#tEx').textContent=stb?`⭐ ดาวถัดไป ${ex.toFixed(1)}%`:`Base EXP ${ex.toFixed(1)}%`;$('#bEx').classList.toggle('star',!!stb);")
rep("txUpd(me.lv>=maxLv(me)?100:ex,","txUpd(stb?ex:me.lv>=maxLv(me)?100:ex,")
rep(".bar.ex i{background:linear-gradient(#ffe892,#e09e14)}",".bar.ex i{background:linear-gradient(#ffe892,#e09e14)}#bEx.star{background:linear-gradient(90deg,#b98aff,#ffd86a,#fff3b0)!important;box-shadow:0 0 6px rgba(255,216,106,.8)}")
# save/load
rep("skh:me.skh?1:0,","skh:me.skh?1:0,stp:me.stp|0,sta:me.sta||null,")
rep("s.skh=s.skh?1:0;","s.skh=s.skh?1:0;stSane(s);")
# menu + dialogs
rep('<button data-act="ny">🎆 ปฏิทินปีใหม่</button>','<button data-act="ny">🎆 ปฏิทินปีใหม่</button><button data-act="star">⭐ ดาว</button>')
rep("else if(a==='ny')nyUI();","else if(a==='ny')nyUI();else if(a==='star')starUI();")
rep("if(d.isort){invSort=d.isort;invUI();return}","if(d.isort){invSort=d.isort;invUI();return}if(d.stu){starAct(d.stu);return}")
# GM
rep('data-gma="z">เงิน +1,000,000','data-gma="star">⭐ ดาว +10</button><button data-gma="z">เงิน +1,000,000')
rep(" else if(a==='z'){me.z+=1e6;msg='ได้เงิน 1,000,000 z'}"," else if(a==='star'){if(!me.sta)stSane(me);me.stp=Math.min(SPMAX,(me.stp|0)+10);msg=`ดาว +10 (รวม ${me.stp})`}\n else if(a==='z'){me.z+=1e6;msg='ได้เงิน 1,000,000 z'}")
rep("const VER='0.9.21',NEWSD='10 ธ.ค.',NEWSN=9;","const VER='0.9.22',NEWSD='10 ธ.ค.',NEWSN=10;")
rep("แถบเลือดบอสไม่ทับหน้าต่างแล้ว'];","แถบเลือดบอสไม่ทับหน้าต่างแล้ว','⭐ ระบบดาว: อาชีพขั้น 3 ที่ Lv 120 แล้ว EXP ที่ได้กลายเป็นดาว (4M EXP = 1 ดาว) เอาไปเพิ่ม ATK · MATK · HP · DEF · HIT/FLEE · CRIT ได้ถาวร สูงสุด 170 ดาว · เมนู ⭐ ดาว'];")
open(P,'w').write(s);print('ok')
