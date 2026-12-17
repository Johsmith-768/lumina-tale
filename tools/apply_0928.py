import sys,re
P=sys.argv[1] if len(sys.argv)>1 else 'index.html'
s=open(P).read()
def rep(a,b,n=1):
    global s;c=s.count(a);assert c==n,(a[:70],c);s=s.replace(a,b)
# --- GM: skin buttons list every skin automatically + event items + story jump + New Year preview
rep("${['sk_sol','sk_dragon','sk_seraph'].map(id=>","${Object.keys(IT).filter(id=>IT[id].sl==='skin').map(id=>")
rep("else if(/^sk_/.test(a)&&IT[a]&&IT[a].sl==='skin'){","else if(/^gmi_/.test(a)){const id=a.slice(4),n=id==='nyfw'?20:id==='nyexp'?3:1;if(IT[id]){addItem(id,n);renderBar();msg=`เสก ${IT[id].n} x${n} แล้ว`}}else if(/^sqj_/.test(a)){const c=cl(+a.slice(4)|0,1,SQN+1);me.sq={c,s:0,n:0,g:0,nv:1};renderBar();save();msg=c>SQN?'ตั้งเป็นจบเนื้อเรื่องแล้ว (ได้พรลูมินา)':`ข้ามไปเริ่มบท ${c} แล้ว · คุยกับลูมิเพื่อเริ่ม`}else if(a==='nyprev'){const on=!nyOn();window.__nyForce=on?1:0;try{localStorage.setItem('lumina-nyprev',on?'1':'0')}catch(e){}renderBar();msg=on?'เปิดอีเวนต์ปีใหม่ (เฉพาะเครื่องนี้) แล้ว':'ปิดตัวอย่างอีเวนต์ปีใหม่แล้ว'}else if(/^sk_/.test(a)&&IT[a]&&IT[a].sl==='skin'){")
a="<button data-gma=\"${id}\" style=\"flex:1;min-width:0\">${ico({id,q:1,u:''},'sm')} ${esc(IT[id].n.replace('สกิน',''))}</button>`).join('')}</div>"
assert s.count(a)==1
s=s.replace(a,a+"`+H('ทดสอบอีเวนต์ / เนื้อเรื่อง')+`<div class=\"ia\" style=\"gap:6px;flex-wrap:wrap\"><button data-gma=\"nyprev\" class=\"${nyOn()?'sel':''}\">🎆 ปีใหม่: ${nyOn()?'เปิด':'ปิด'}</button>${['nyfw','nyexp','wfw'].map(id=>`<button data-gma=\"gmi_${id}\" style=\"flex:1;min-width:0\">${ico({id,q:1,u:''},'sm')} ${esc(IT[id].n)}</button>`).join('')}</div><div class=\"ia\" style=\"gap:4px;flex-wrap:wrap\">${Array.from({length:SQN+1},(_,i)=>`<button data-gma=\"sqj_${i+1}\" class=\"${sqS().c===i+1?'sel':''}\" style=\"min-width:38px;flex:1\">${i<SQN?'บท '+(i+1):'จบ'}</button>`).join('')}</div><p class=\"note\" style=\"margin:4px 0 0\">ปีใหม่แบบตัวอย่างเปิดแค่เครื่องนี้ ไม่กระทบผู้เล่นอื่น · ปุ่มบทใช้ข้ามเนื้อเรื่องเพื่อทดสอบ</p>",1)
# New Year preview remembered on this device (GM)
rep("function nyOn(){if(window.__nyForce!=null)return!!window.__nyForce;","function nyOn(){if(window.__nyForce==null){try{if(localStorage.getItem('lumina-nyprev')==='1'&&me&&me.gm)window.__nyForce=1}catch(e){}}if(window.__nyForce!=null)return!!window.__nyForce;")

# --- story EXP ≈ 1.5 levels at each chapter's typical level
for a,b in [(2500,600),(30000,4500),(60000,8000),(150000,20000),(400000,70000),(1200000,600000),(2000000,1250000),(5000000,7000000)]:
    rep("rw:{exp:%d,"%a,"rw:{exp:%d,"%b)
rep("const VER='0.9.27',NEWSD='11 ธ.ค.',NEWSN=15;","const VER='0.9.28',NEWSD='11 ธ.ค.',NEWSN=15;")
open(P,'w').write(s);print('ok')
