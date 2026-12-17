import re,json
P='/home/claude/work/proj/';A=P+'mockups/art/'
s=open(P+'index.html').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:90],s.count(a));s=s.replace(a,b)
def fn_span(name):
    i=s.index('function '+name+'(');k=s.index('{',i);d=0;q=None;j=k
    while True:
        c=s[j]
        if q:
            if c=='\\':j+=2;continue
            if c==q:q=None
        else:
            if s.startswith('/*',j):j=s.index('*/',j)+2;continue
            if s.startswith('//',j) and s[j-1] not in ':\\':j=s.index('\n',j);continue
            if c in "'\"`":q=c
            elif c=='{':d+=1
            elif c=='}':
                d-=1
                if d==0:return i,j+1
        j+=1
js='';reg={}
for b in 'ABCD':
    t=open(A+b+'.js').read();js+=t;reg.update(json.loads(re.search(r'/\*REG(\{.*?\})\*/',t).group(1)))
js=js.replace("function nMerman(t,ph,s){const l=Math.sin(ph*1.4)*3,SC='#2f9a8a',SD='#1f6a64',BL='#bff0dc';","function nMerman(t,ph,s,T){const l=Math.sin(ph*1.4)*3,AL=T&&T.alt,SC=AL?'#3a6aa8':'#2f9a8a',SD=AL?'#244a80':'#1f6a64',BL=AL?'#bfe0ff':'#bff0dc';")
assert 'AL=T&&T.alt' in js
js=js.replace("gr.addColorStop(.6,'#dde6ff');gr.addColorStop(1,'rgba(170,190,255,.25)')","gr.addColorStop(.6,'#cdd8ff');gr.addColorStop(1,'rgba(150,175,255,.35)')")
regjs=''.join(f"NMOB.{k}={v};" for k,v in reg.items())
rep("function drawMobRaw(m,t,bodyOnly,extraOnly){","/* ===== v0.8.15: all remaining monsters redrawn (crypt, cathedral, ice castle, volcano, starfall, abyss) ===== */"+js+"\n"+regjs+"\nfunction drawMobRaw(m,t,bodyOnly,extraOnly){")
rep(" if(NMOB[T.dv||T.d]){NLIVE=t>0;NMOB[T.dv||T.d](t||ph*200,ph,s);NLIVE=1}"," if(NMOB[T.dv||T.d]){NLIVE=t>0;NMOB[T.dv||T.d](t||ph*200,ph,s,T);NLIVE=1}")
# old drawings: drawMob2 -> empty, drop drawMob3/drawSea/dragon
before=len(s)
i,j=fn_span('drawMob2');s=s[:i]+"function drawMob2(T,t,ph,s){}"+s[j:]
for f in ['drawMob3','drawSea','dragon']:
    i,j=fn_span(f);s=s[:i]+s[j:]
for f in ['drawMob3(','drawSea(','dragon(']:
    assert f not in s.replace('function ','') or f=='dragon(' and not re.search(r'[^\w.]dragon\(',s),(f)
print('removed bytes',before-len(s))
rep("const VER='0.8.14',NEWSD='3 ธ.ค.',NEWSN=1;","const VER='0.8.15',NEWSD='3 ธ.ค.',NEWSN=4;")
NEWS=["💀 มอนโฉมใหม่ครบทุกแผนที่! สุสานใต้ทราย: ทหารโครงกระดูกถือโล่ ค้างคาว วิญญาณ และราชาโครงกระดูกสวมผ้าคลุม · มหาวิหาร: ผีดวงเทียน",
 "❄️ ปราสาทน้ำแข็ง: หมาป่าน้ำแข็งแผงคริสตัล โกเลมน้ำแข็ง ภูตหิมะผูกผ้าพันคอ อัศวินน้ำแข็ง และราชินีหิมะชุดราตรีถือคทา",
 "🌋 ภูเขาไฟ: ซาลาแมนเดอร์หลังไฟ อิมพ์ถือลูกไฟ โกเลมลาวาแกนเรืองแสง มังกรไฟปีกใหญ่ · วิหารดาราร้างได้แบบใหม่ด้วย",
 "🌊 ซากเมืองใต้สมุทร: ทหารเงือกถือตรีศูล ปูปะการัง แมงกะพรุนวิญญาณ ไซเรนดีดพิณ และเลวีอาธานตัวยาวโผล่จากน้ำ"]
i=s.index("NEWS=[");j=s.index("'];",i)
s=s[:j]+"','"+"','".join(NEWS)+s[j:]
open(P+'index.html','w').write(s);print('applied',sorted(reg))
