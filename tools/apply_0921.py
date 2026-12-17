import sys
P=sys.argv[1] if len(sys.argv)>1 else 'index.html'
s=open(P).read()
def rep(a,b,n=1):
    global s;c=s.count(a);assert c==n,(a[:70],c);s=s.replace(a,b)
rep("""<button data-gma="it">เสก</button></div>`+""","""<button data-gma="it">เสก</button></div><div class="ia" style="gap:6px;flex-wrap:wrap">${['sk_sol','sk_dragon','sk_seraph'].map(id=>`<button data-gma="${id}" style="flex:1;min-width:0">${ico({id,q:1,u:''},'sm')} ${esc(IT[id].n.replace('สกิน',''))}</button>`).join('')}</div>`+""")
rep("else if(a==='it'){","else if(/^sk_/.test(a)&&IT[a]&&IT[a].sl==='skin'){addItem(a,1);renderBar();msg=`เสก ${IT[a].n} แล้ว · ใส่ได้ที่ช่องสกินใต้ตัวละครในหน้าไอเทม`}else if(a==='it'){")
rep("const VER='0.9.20',NEWSD='10 ธ.ค.',NEWSN=9;","const VER='0.9.21',NEWSD='10 ธ.ค.',NEWSN=9;")
open(P,'w').write(s);print('ok')
