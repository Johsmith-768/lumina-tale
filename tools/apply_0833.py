P='/home/claude/work/proj/'
s=open(P+'index.html').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:100],s.count(a));s=s.replace(a,b)
rep("function wingPlayer(",open(P+'tools/v0833.js').read()+"\nfunction wingPlayer(")
rep("function drawWings(k,o,t,hi){const W=WNG[k];if(!W)return;","function drawWings(k,o,t,hi){const W=WNG[k];if(!W)return;emiPush({k:'wing',w:k,o:{mv:o.mv,f:o.f}});")
rep("function groundAura(l,t){if(!(l>=7))return;","function groundAura(l,t){if(!(l>=7))return;emiPush({k:'aura',l});")
rep("function hatHalo(l,t){if(!(l>=10)||GFX<1)return;","function hatHalo(l,t){if(!(l>=10)||GFX<1)return;emiPush({k:'halo',l});")
rep("function glowOn(l,t,bl){","function glowOn(l,t,bl){if(l>=7)emiPush({k:'rf',l,x:0,y:-8});")
rep("function drawChar(c,o,t){","function drawChar(c,o,t){emiPush({k:'body',c,o});")
rep(" Ls.sort((a,b)=>(a[0]||0)-(b[0]||0));"," LK=lightK();EMQ.length=0;EMH=0;Ls.sort((a,b)=>(a[0]||0)-(b[0]||0));")
rep("darkness();lowHp(t);","darkness();try{emiPass(t)}catch(err){EMQ.length=0;drawErr(err,'emi')}lowHp(t);")
rep("const VER='0.8.32',NEWSD='4 ธ.ค.',NEWSN=2;","const VER='0.8.33',NEWSD='4 ธ.ค.',NEWSN=1;")
NEWS=["✨ ตอนค่ำและในแมพมืด ตัวละครที่ใส่ของตีบวก +7 ขึ้นไปจะสว่างเรืองแสง มีออร่า ปีก แสงอาวุธ และประกายระยิบรอบตัว (+10 เป็นสีรุ้ง)"]
i=s.index("NEWS=[");j=s.index("'];",i)
s=s[:j]+"','"+"','".join(NEWS)+s[j:]
rep("Ls.push([o.ry,()=>{const hd=!!p.hid;if(hd){g.save();g.globalAlpha=.16}drawPlayer(","Ls.push([o.ry,()=>{const hd=!!p.hid;if(hd){g.save();g.globalAlpha=.16}EMH=hd;drawPlayer(")
rep("o.huT,dtT:o.dtT,chT:o.chT,x:o.rx},o.rx,o.ry,t,false);if(hd)g.restore()}])}","o.huT,dtT:o.dtT,chT:o.chT,x:o.rx},o.rx,o.ry,t,false);EMH=0;if(hd)g.restore()}])}")
rep("Ls.push([me.y,()=>{const hd=me.hid>t||!!(me.gi&&cloud.gm);if(hd){g.save();g.globalAlpha=.4}","Ls.push([me.y,()=>{const hd=me.hid>t||!!(me.gi&&cloud.gm);if(hd){g.save();g.globalAlpha=.4}EMH=hd;")
rep("x:me.x},me.x,me.y,t,true);if(hd)g.restore()}])}","x:me.x},me.x,me.y,t,true);EMH=0;if(hd)g.restore()}])}")
rep("if(hu>=0&&hu<200&&!o.dead&&GFX>0)drawCharFlash(o,t,hu);else drawChar(o.c,o,t)","if(hu>=0&&hu<200&&!o.dead&&GFX>0){emiPush({k:'body',c:o.c,o});drawCharFlash(o,t,hu)}else drawChar(o.c,o,t)")
open(P+'index.html','w').write(s);print('ok')
