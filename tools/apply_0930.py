import sys
P=sys.argv[1] if len(sys.argv)>1 else 'index.html'
s=open(P).read()
def rep(a,b,n=1):
    global s;c=s.count(a);assert c==n,(a[:70],c);s=s.replace(a,b)
LOOK=open('tools/v0930_look.js').read();LOGIC=open('tools/v0930.js').read()
# class looks (drawn through the skin hook; a real skin still wins)
rep("function drawChar0(c,o,t){SKO=o;const SK=o.skn&&SKN[o.skn]||null,",LOOK+"\nfunction drawChar0(c,o,t){SKO=o;const SK=o.skn&&SKN[o.skn]||CLK[c]||null,")
rep("const sqLast=SQC.length-1;",LOGIC+"const sqLast=SQC.length-1;")
# skills
rep("  case'ib':pushFx('ib',","  case'sms':case'hcr':case'dvo':case'kbl':case'gns':case'aeg':tpExec(id,m,l,T,tx,ty);break;\n  case'ib':pushFx('ib',")
rep("function hurtMe(d,T,m,cr){const D=der(me);if(me.gm&&me.god){num(me.x,me.y-50,'0','#ffb0b0',.8);return}","function hurtMe(d,T,m,cr){const D=der(me);if(me.gm&&me.god){num(me.x,me.y-50,'0','#ffb0b0',.8);return}{const z=tpHurt(d);if(z<0){num(me.x,me.y-50,'Block','#ffe08a',.9);sfx('equip',.6);return}d=z}")
rep("L(p,'dp')+L(p,'abm')*2+","L(p,'dp')+L(p,'abm')*2+L(p,'tpm')*2+L(p,'lum')*3+")
rep("L(p,'rkm')*2+L(p,'mcm')*2)/100","L(p,'rkm')*2+L(p,'mcm')*2+L(p,'lum')*2)/100")
# shield: bigger for the knight lines, crescent kite for templars
rep("big=c==='kn'||c==='rk'?1.12:1,OL='#2a1d1a';","big=c==='kn'||c==='rk'||c==='tp'||c==='lu'?1.12:1,OL='#2a1d1a';")
rep(" shBody(ty,t);\n"," if(ty==='k'&&(c==='tp'||c==='lu'))tpShield(c,t);else shBody(ty,t);\n")
rep("c==='ac'||c==='pr'||c==='ab'?'255,230,140'","c==='ac'||c==='pr'||c==='ab'||c==='tp'||c==='lu'?'255,230,140'")
# job change: the Templar is sworn at the statue, not picked at the job master
rep("if(me.c!=='nv'){const nxs=[].concat(NEXT[me.c]),nx=nxs[0],","if(me.c!=='nv'){const nxs=[].concat(NEXT[me.c]).filter(c=>c!=='tp'),nx=nxs[0],")
rep("(ok?`<div class=\"jobs\">${nxs.map(","(me.c==='sw'?'<p class=\"note\">🌙 อีกทาง: สาบานตนเป็นเทมพลาร์ที่รูปปั้นลูมินาข้างกองไฟในทุ่ง (ต้องจบเควสลูมินาบท 2)</p>':'')+(ok?`<div class=\"jobs\">${nxs.map(")
rep("function changeJob(c){if(!CLS[c])return;","function changeJob(c){if(!CLS[c])return;if(c==='tp'&&!tpReady())return;")
rep("logAdd(`<span class=\"j\">ถอด ${esc(inm(x))} เก็บเข้ากระเป๋า (${esc(CLS[c].n)}ใช้ไม่ได้)</span>`)}}addItem('orange',10);","logAdd(`<span class=\"j\">ถอด ${esc(inm(x))} เก็บเข้ากระเป๋า (${esc(CLS[c].n)}ใช้ไม่ได้)</span>`)}}addItem('orange',10);if(c==='tp'&&IT.bshield&&!me.eq.shield){const x=addItem('bshield',1);if(x&&equip(x))logAdd('<span class=\"j\">ได้โล่อัศวินติดตัวไว้ใช้ โล่พิพากษา</span>')}")
rep("else if(d.jback){const n=dlgNpc;if(n)openNpc(n)}","else if(d.jback){const n=dlgNpc;if(n&&n.k==='tpst')tpStUI();else if(n)openNpc(n)}")
rep("if(me){sqTick();","if(me){sqTick();tpStTick();")
# Lumina's crescent-and-star on the statue pedestal; 🌙 replaces 📖 as the story icon
rep("g.fillStyle='#8f96a3';rr(-16,-14,32,14,3);g.fillStyle='#a9b0bc';rr(-18,-18,36,6,2);","g.fillStyle='#8f96a3';rr(-16,-14,32,14,3);g.fillStyle='#a9b0bc';rr(-18,-18,36,6,2);lmMoon(0,-7.2,5,'#ffe9a0','#c8962a',t,sqDone()?.5:.2);")
n0=s.count('📖')
s=s.replace('📖 วิธีเล่น','\x00HELP\x00').replace("'📖 เนื้อเรื","'\x00NEWS\x00")
s=s.replace('📖','🌙').replace('\x00HELP\x00','📖 วิธีเล่น').replace("'\x00NEWS\x00","'📖 เนื้อเรื")
print('icons',n0,'->',s.count('📖'))
rep("const VER='0.9.29',NEWSD='11 ธ.ค.',NEWSN=16;","const VER='0.9.30',NEWSD='11 ธ.ค.',NEWSN=17;")
rep("ตัวไม่เด้งตามจังหวะกระพือปีก'];","ตัวไม่เด้งตามจังหวะกระพือปีก','🌙 อาชีพใหม่ เทมพลาร์: นักดาบ Job 40 ที่จบเควสลูมินาบท 2 ไปสาบานตนที่รูปปั้นลูมินาข้างกองไฟ · อัศวินถือโล่ธาตุแสง กันดาเมจให้ปาร์ตี้ · ขั้นสาม ผู้พิทักษ์ลูมินา'];")
open(P,'w').write(s);print('ok')
