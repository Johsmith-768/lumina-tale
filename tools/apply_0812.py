import re,sys
P='/home/claude/work/proj/'
s=open(P+'index.html').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:90],s.count(a))
    s=s.replace(a,b)

# ---------- 6. Lumina Field monsters ----------
mk8=open(P+'mockups/mk8.py').read()
NEW=mk8.split('NEW=r"""')[1].split('"""')[0]
NEW=NEW.replace('/* Lumina Field monster redraw (mockup v8) */','/* Lumina Field monsters, redrawn v0.8.12 (sprite frames pass t=0 → use ph-based time, no blink) */\nlet NLIVE=1;')
NEW=NEW.replace("function nEye(x,y,rx,ry,iris,bl,t,k){if(((t+k)%4200)<130){","function nEye(x,y,rx,ry,iris,bl,t,k){if(NLIVE&&((t+k)%4200)<130){")
assert 'NLIVE&&' in NEW
rep("function drawMobRaw(m,t,bodyOnly,extraOnly){",NEW+"function drawMobRaw(m,t,bodyOnly,extraOnly){")
i=s.index(" if(T.d==='slime'){g.save();g.scale(1+s*.1,1-s*.1);")
j=s.index(" else drawMob2(T,t,ph,s);",i)
old=s[i:j]
assert "T.d==='golem'" in old and old.count("T.d==='")==5,old.count("T.d==='")
s=s[:i]+" if(NMOB[T.d]){NLIVE=t>0;NMOB[T.d](t||ph*200,ph,s);NLIVE=1}\n"+s[j:]

# ---------- 7. archer outfit ----------
mk7=open(P+'mockups/mk7.py').read()
OUT=mk7.split('OUT=r"""')[1].split('"""')[0]
MANT=mk7.split("MANT=r'''")[1].split("'''")[0] if "MANT=r'''" in mk7 else None
assert 'function leafMantle' in OUT,'mantle should be in OUT'
OUT=OUT.replace('/* archer-line outfit (mockup v7): leaf cloak + leather bracers + leaf clasp */','/* archer-line outfit v0.8.12: leaf cloak + leaf mantle/clasp + leather bracer */')
rep("function cBack(c,o,t){",OUT+"function cBack(c,o,t){if(LC[c])leafCloak(c,o,t);")
i=s.index(" if(c==='rg'){g.beginPath();g.moveTo(-9,-33);g.quadraticCurveTo(-14,-18,-12,-6);")
j=s.index("\n else if(c==='ab')",i)
s=s[:i]+"\n if(c==='ab')"+s[j+len("\n else if(c==='ab')"):]
rep("cP(-2.3,0,4.6,14,2.3);cF(J.sl||J.b,-2.3,0,2.3,14);","cP(-2.3,0,4.6,14,2.3);cF(J.sl||J.b,-2.3,0,2.3,14);if(LC[c])bracer(c);")
rep(" cTorso(c,o,t,J);\n"," cTorso(c,o,t,J);if(LC[c]){leafMantle(c,o,t);leafClasp(c,t)}\n")

# ---------- 8. crowd mode ----------
rep("let W=0,H=0,DPR=1,Z=1,GFX=2;","let W=0,H=0,DPR=1,Z=1,GFX=2,CROWD=0,NORIM=0;")
rep("function resize(){DPR=Math.min([1,1.5,2][GFX],devicePixelRatio||1);","function resize(){DPR=Math.min(GFX===2&&CROWD?1.5:[1,1.5,2][GFX],devicePixelRatio||1);")
rep("function drawChar(c,o,t){const rp=RIMON;RIMON=GFX>0?1:0;","function drawChar(c,o,t){const rp=RIMON;RIMON=GFX>0&&!NORIM?1:0;")
rep("function drawPlayer(o,x,y,t,mine){g.save();g.translate(x,y);{const hu=o.huT?t-o.huT:1e9;if(hu>=0&&hu<200&&!o.dead&&GFX>0)drawCharFlash(o,t,hu);else drawChar(o.c,o,t)}g.restore();",
    "function drawPlayer(o,x,y,t,mine){g.save();g.translate(x,y);if(o.x==null)o.x=x;const nr=NORIM;NORIM=CROWD&&!mine?1:0;try{const hu=o.huT?t-o.huT:1e9;if(hu>=0&&hu<200&&!o.dead&&GFX>0)drawCharFlash(o,t,hu);else drawChar(o.c,o,t)}finally{NORIM=nr}g.restore();")
CT="""/* crowd mode (v0.8.12): 4+ other players on screen → others drawn without rim light, GFX2 renders at 1.5x */
let crowdN=0,crowdHi=0,crowdLo=0;function crowdTick(t){if(t<crowdN)return;crowdN=t+500;let n=0;if(me&&MAP){const hw=W/Z/2+80,hh=H/Z/2+120;for(const o of others.values())if(o.p&&!o.p.dead&&Math.abs(o.rx-cam.x)<hw&&Math.abs(o.ry-cam.y)<hh)n++;n+=BOTS.length}
 if(n>=4){crowdLo=0;if(!crowdHi)crowdHi=t;if(!CROWD&&t-crowdHi>=1000){CROWD=1;resize()}}else if(n<=2){crowdHi=0;if(!crowdLo)crowdLo=t;if(CROWD&&t-crowdLo>=3000){CROWD=0;resize()}}else{crowdHi=0;crowdLo=0}}
"""
rep("let last=now(),lastRaf=0;",CT+"let last=now(),lastRaf=0;")
rep("zoneTick(t);evTick(t);","zoneTick(t);try{crowdTick(t)}catch(e){}evTick(t);")

# ---------- version + news ----------
rep("const VER='0.8.11',NEWSD='3 ธ.ค.',NEWSN=2;","const VER='0.8.12',NEWSD='3 ธ.ค.',NEWSN=3;")
NEWS=["🌿 ชุดสายธนูใหม่: ผ้าคลุมลายใบไม้ ผ้าคลุมไหล่ขอบใบไม้ ปลอกแขนหนัง · สีต่างกันตามอาชีพ",
 "มอนทุ่งลูมินาโฉมใหม่: กลูปมีต้นอ่อน เห็ดพิษเดินได้ ผึ้งยักษ์ หมาป่าเพลิงไฟลุก ราชาโกเลมคริสตัลเรืองแสง",
 "โหมดคนเยอะ: ถ้ามีผู้เล่นอื่นบนจอ 4 คนขึ้นไป เกมลดรายละเอียดของคนอื่นให้อัตโนมัติ ลื่นขึ้นเกือบ 2 เท่า"]
i=s.index("NEWS=[");j=s.index("'];",i)
s=s[:j]+"','"+"','".join(NEWS)+s[j:]
open(P+'index.html','w').write(s);print('applied')
