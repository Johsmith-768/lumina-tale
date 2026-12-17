P='/home/claude/work/proj/'
s=open(P+'index.html').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:90],s.count(a));s=s.replace(a,b)
mk9=open(P+'mockups/mk9.py').read()
NEW=mk9.split('NEW=r"""')[1].split('"""')[0].replace('/* Nilwan Forest monster redraw (mockup v9) */','/* Nilwan Forest monsters, redrawn v0.8.13 */')
rep("function drawMobRaw(m,t,bodyOnly,extraOnly){",NEW+"NMOB.ent=nEnt;NMOB.moth=nMoth;NMOB.bear=nBear;\nfunction drawMobRaw(m,t,bodyOnly,extraOnly){")
i=s.index("\n else if(T.d==='ent'){");j=s.index("\n else if(T.d==='scorp')",i)
old=s[i:j];assert old.count("T.d==='")==3 and "'moth'" in old and "'bear'" in old
s=s[:i]+s[j:]
rep("const VER='0.8.12',NEWSD='3 ธ.ค.',NEWSN=3;","const VER='0.8.13',NEWSD='3 ธ.ค.',NEWSN=1;")
i=s.index("NEWS=[");j=s.index("'];",i)
s=s[:j]+"','🌳 มอนป่านิลวันโฉมใหม่: ภูตต้นไม้ตาเรืองแสงมีดอกไม้บนหัว ผีเสื้อพิษปีกลายตาโปรยผงพิษ หมีป่าตัวใหญ่ขนฟู"+s[j:]
open(P+'index.html','w').write(s);print('applied')
