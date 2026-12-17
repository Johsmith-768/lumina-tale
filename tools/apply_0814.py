P='/home/claude/work/proj/'
s=open(P+'index.html').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:90],s.count(a));s=s.replace(a,b)
mk=open(P+'mockups/mk10.py').read()
NEW=mk.split('NEW=r"""')[1].split('"""')[0].replace('/* Sunscorch Desert monster redraw (mockup v10) */','/* Sunscorch Desert monsters, redrawn v0.8.14 (desert wind spirit draws via dv:"swisp"; candle ghost keeps the old wisp) */')
rep("function drawMobRaw(m,t,bodyOnly,extraOnly){",NEW+"NMOB.scorp=nScorp;NMOB.worm=nWorm;NMOB.swisp=nSwisp;\nfunction drawMobRaw(m,t,bodyOnly,extraOnly){")
rep(" if(NMOB[T.d]){NLIVE=t>0;NMOB[T.d](t||ph*200,ph,s);NLIVE=1}"," if(NMOB[T.dv||T.d]){NLIVE=t>0;NMOB[T.dv||T.d](t||ph*200,ph,s);NLIVE=1}")
rep("ag:1,d:'wisp',r:18,h:50,el:'a',sz:'m',dr:[['wcry'","ag:1,d:'wisp',dv:'swisp',r:18,h:50,el:'a',sz:'m',dr:[['wcry'")
# remove old scorp/worm branches (wisp stays for the candle ghost)
i=s.index("\n else if(T.d==='scorp'){");j=s.index("\n else if(T.d==='wisp')",i)
old=s[i:j];assert old.count("T.d==='")==2 and "'worm'" in old,old.count("T.d==='")
s=s[:i]+s[j:]
rep("const VER='0.8.13',NEWSD='3 ธ.ค.',NEWSN=1;","const VER='0.8.14',NEWSD='3 ธ.ค.',NEWSN=1;")
i=s.index("NEWS=[");j=s.index("'];",i)
s=s[:j]+"','🏜️ มอนทะเลทรายสุริยาโฉมใหม่: แมงป่องเพลิงหางไฟ หนอนทรายยักษ์โผล่จากเนินทราย ภูตลมทะเลทรายตัวเป็นพายุหมุน"+s[j:]
open(P+'index.html','w').write(s);print('applied')
