import sys
P=sys.argv[1] if len(sys.argv)>1 else 'index.html'
s=open(P).read()
def rep(a,b,n=1):
    global s;c=s.count(a);assert c==n,(a[:70],c);s=s.replace(a,b)
LOOK=open('tools/v0931_look.js').read();LOGIC=open('tools/v0931.js').read()
rep("\nfunction drawChar0(c,o,t){SKO=o;","\n"+LOOK+"function drawChar0(c,o,t){SKO=o;")
rep("I=x&&IT[x.id];return I&&I.skn&&SKN[I.skn]?I.skn:''}","I=x&&IT[x.id];return I&&I.skn&&SKN[I.skn]?I.skn:(msFull(p)?'lset':'')}")
rep("const sqLast=SQC.length-1;",LOGIC+"const sqLast=SQC.length-1;")
# damage taken: moonlight invulnerability, set boosts the party damage cuts, last-stand trigger
rep("{const z=tpHurt(d);if(z<0){num(me.x,me.y-50,'Block','#ffe08a',.9);sfx('equip',.6);return}d=z}","{const z=tpHurt(d);if(z<0){num(me.x,me.y-50,z===-2?'อมตะ':'Block',z===-2?'#cfe0ff':'#ffe08a',.9);sfx('equip',.6);return}d=z}")
rep("function tpHurt(d){const tb=L(me,'tpm');","function tpHurt(d){if(me.msbI>now())return -2;const tb=L(me,'tpm');")
rep("const dv=act(me,'dvo'),ae=act(me,'aeg');if(dv||ae)d=Math.max(1,Math.round(d*(1-(dv?(5+2*dv)/100:0))*(1-(ae?(20+2*ae)/100:0))));","const dv=act(me,'dvo'),ae=act(me,'aeg'),mb=der(me).eb.msb?10:0;if(dv||ae)d=Math.max(1,Math.round(d*(1-(dv?(5+2*dv+mb)/100:0))*(1-(ae?(20+2*ae+mb)/100:0))));")
rep("me.hp-=d;me.sit=false;","me.hp-=d;me.sit=false;msGuard(D);")
rep("ac('acM','fball','f','Meteor')}","ac('acM','fball','f','Meteor')||msProc(m,e)}")
rep("const k=elemK(el||D.el,T.el)*","const k=elemK(el||D.el,T.el)*(1+((el||D.el)==='h'?(D.eb.hlP||0):0)/100)*")
rep("provK(m)*elemK(el||'n',T.el)*","provK(m)*elemK(el||'n',T.el)*(1+(el==='h'?(D.eb.hlP||0):0)/100)*")
rep("if(kind==='heal'){me.hp=Math.min(der(me).mhp,me.hp+cl(+v||0,0,9999))}","if(kind==='heal'){const D=der(me);me.hp=Math.min(D.mhp,me.hp+Math.round(cl(+v||0,0,9999)*(1+(D.eb.hrcv||0)/100)))}")
rep("questKill(t);sqKill(T);","questKill(t);sqKill(T);msDrop(T,mvp===my6());")
rep("SDRE=/^[wkdA-JKS]\\d{1,2}$/","SDRE=/^[wkdA-JKMS]\\d{1,2}$/")
# the statue: Swordsman oath / Templar moon altar
rep("function tpStTick(){if(!MAP||MAP.id!=='field'||!me||me.c!=='sw'||me.dead){tpStN=0;return}const n=dist(me.x,me.y,SQS.x,SQS.y+18)<52;if(n&&!tpStN&&$('#dlg').hidden&&tpReady())tpStUI();tpStN=n}",
    "function tpStTick(){if(!MAP||MAP.id!=='field'||!me||(me.c!=='sw'&&!isTpl())||me.dead){tpStN=0;return}const n=dist(me.x,me.y,SQS.x,SQS.y+18)<52;if(n&&!tpStN&&$('#dlg').hidden){if(me.c==='sw'&&tpReady())tpStUI();else if(isTpl()&&sqDone())msUI()}tpStN=n}")
rep('<button data-gma="z">เงิน +1,000,000</button></div>','<button data-gma="z">เงิน +1,000,000</button><button data-msg="sh">🌙 เศษจันทรา +200</button><button data-msg="ui">🌙 แท่นจันทรา</button></div>')
rep("const VER='0.9.30',NEWSD='11 ธ.ค.',NEWSN=17;","const VER='0.9.31',NEWSD='11 ธ.ค.',NEWSN=18;")
rep("· ขั้นสาม ผู้พิทักษ์ลูมินา'];","· ขั้นสาม ผู้พิทักษ์ลูมินา','🌙 เซ็ตจันทราศักดิ์สิทธิ์ (เทมพลาร์/ผู้พิทักษ์ลูมินา Lv120): 6 ชิ้น คราฟต์ที่รูปปั้นลูมินาหลังจบเนื้อเรื่อง ใช้เศษจันทราจากบอสโลกและบอส Lv100+ · ครบเซ็ต HP ต่ำกว่า 30% อมตะ 3 วิ + ฮีลทั้งปาร์ตี้ และชุดเปลี่ยนเป็นจันทราศักดิ์สิทธิ์'];")
open(P,'w').write(s);print('ok')
