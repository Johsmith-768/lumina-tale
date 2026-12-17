"""v0.9.3: character-bound items can go into the shared storage, tagged with the owner character (o = frId(), on = name); only that character can take them out."""
import sys,os
D=os.path.dirname(os.path.abspath(__file__))
P=sys.argv[1] if len(sys.argv)>1 else os.path.join(D,'..','index.html')
s=open(P).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:100],s.count(a));s=s.replace(a,b)
rep("if(IT[x.id]&&IT[x.id].nt)return'ไอเทมผูกกับตัวละคร เก็บคลังร่วมไม่ได้';let q=",
    "const bo=IT[x.id]&&IT[x.id].nt?frId():'';if(IT[x.id]&&IT[x.id].nt&&!bo)return'ไอเทมผูกกับตัวละคร เก็บคลังร่วมไม่ได้';const bt=bo?{o:bo,on:clip(me.n,14)}:{};let q=")
rep("if(stackable(x.id)){const y=STOR.inv.find(v=>v.id===x.id),room=","if(stackable(x.id)){const y=STOR.inv.find(v=>v.id===x.id&&(v.o||'')===bo),room=")
rep("if(STOR.inv.length>=stMax())return'คลังเต็มแล้วค่ะ';STOR.inv.push({u:uid(),id:x.id,q,r:0,c:[]})}}",
    "if(STOR.inv.length>=stMax())return'คลังเต็มแล้วค่ะ';STOR.inv.push(Object.assign({u:uid(),id:x.id,q,r:0,c:[]},bt))}}")
rep("x.xs?{xs:1}:{},x.pf?{pf:x.pf|0}:{}))}\n delItem(x,q);storSave();","x.xs?{xs:1}:{},x.pf?{pf:x.pf|0}:{},bt))}\n delItem(x,q);storSave();")
rep("const y=STOR.inv.find(v=>v.u===u);if(!y)return'';let q=","const y=STOR.inv.find(v=>v.u===u);if(!y)return'';if(y.o&&y.o!==frId())return`${IT[y.id].n} ผูกกับตัวละคร ${y.on||'อื่น'} ถอนได้เฉพาะตัวละครนั้น`;let q=")
rep("xs:x.xs&&!stackable(x.id)?1:undefined,c:Array.isArray(x.c)","xs:x.xs&&!stackable(x.id)?1:undefined,o:typeof x.o==='string'&&x.o?x.o.slice(0,40):undefined,on:typeof x.o==='string'&&x.o&&typeof x.on==='string'?clip(x.on,14):undefined,c:Array.isArray(x.c)")
# storage sheet: say what happens with bound items, lock the button for other characters' items
rep("const info=kSide==='bag'?`ในกระเป๋า ${x.q} · ในคลัง ${STOR.inv.filter(v=>v.id===x.id).reduce((n,v)=>n+v.q,0)}`:`ในคลัง ${x.q} · ในกระเป๋า ${invCount(x.id)}`;",
    "const lk=kSide!=='bag'&&x.o&&x.o!==frId(),bn=I.nt?(kSide==='bag'?'<br>🔒 ผูกกับตัวละคร · ฝากได้ แต่ถอนได้เฉพาะตัวละครนี้':lk?`<br>🔒 ของ ${esc(x.on||'ตัวละครอื่น')} · ถอนได้เฉพาะตัวละครนั้น`:'<br>🔒 ผูกกับตัวละครนี้'):'';\n const info=(kSide==='bag'?`ในกระเป๋า ${x.q} · ในคลัง ${STOR.inv.filter(v=>v.id===x.id).reduce((n,v)=>n+v.q,0)}`:`ในคลัง ${x.q} · ในกระเป๋า ${invCount(x.id)}`)+bn;")
rep("""`<button class="kgo" data-kmove="1" id="kMove">${kSide==='bag'?`ฝาก x${kN} → คลัง`:`ถอน x${kN} → กระเป๋า`}</button>`}""",
    """(lk?`<button class="kgo" disabled>🔒 ของ ${esc(x.on||'ตัวละครอื่น')}</button>`:`<button class="kgo" data-kmove="1" id="kMove">${kSide==='bag'?`ฝาก x${kN} → คลัง`:`ถอน x${kN} → กระเป๋า`}</button>`)}""")
rep("const VER='0.9.2',NEWSD='4 ธ.ค.',NEWSN=1;","const VER='0.9.3',NEWSD='5 ธ.ค.',NEWSN=1;")
NEWS=["📦 ฝากไอเทมผูกตัวละคร (เช่นการ์ดปริซึม) เข้าคลังได้แล้ว ถอนได้เฉพาะตัวละครที่ฝาก ตัวอื่นในบัญชีเห็นแต่ถอนไม่ได้"]
i=s.index("NEWS=[");j=s.index("'];",i)
s=s[:j]+"','"+"','".join(NEWS)+s[j:]
open(P,'w').write(s);print('ok')
