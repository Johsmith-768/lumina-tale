/* ===== v0.9.30 Templar line: sw → tp เทมพลาร์ (2nd, sworn at Lumina's statue after story ch.2) → lu ผู้พิทักษ์ลูมินา (3rd) ===== */
Object.assign(CLS,{tp:{n:'เทมพลาร์',hp:1.85,sp:1.2,rng:60,d:'อัศวินแห่งลูมินา ถือโล่ ธาตุแสง ปกป้องปาร์ตี้',base:'sw'},
 lu:{n:'ผู้พิทักษ์ลูมินา',hp:2.2,sp:1.5,rng:62,d:'เสาแสงสวรรค์ กำแพงศรัทธา ปกป้องทั้งปาร์ตี้',base:'sw',prev:'tp',t3:1}});
NEXT.sw=['kn','tp'];NEXT.tp='lu';
Object.assign(PAL,{tp:{b:'#f2eee4',b2:'#8a929e',tr:'#c8343a'},lu:{b:'#f2eee4',b2:'#1e3a7a',tr:'#f0c040'}});
Object.assign(CJ,{tp:Object.assign({},CJ.kn,{b:'#9aa2ae',b2:'#4a525e',tr:'#c8343a',lg:'#5a626e',bt:'#6a5040',sl:'#9aa2ae'}),lu:Object.assign({},CJ.kn,{b:'#e8e4d8',b2:'#a89e88',tr:'#f0c040',lg:'#c8c0ac',bt:'#d8b44a',sl:'#e8e4d8'})});
DEFW.tp='sword';DEFW.lu='sword';
JB.tp='str vit dex str int vit str dex luk str vit agi'.split(' ');JB.lu='str vit dex str int vit str dex luk str vit agi int vit dex'.split(' ');
Object.assign(SKL,{
 tpm:{n:'ชำนาญโล่ศักดิ์สิทธิ์',j:'tp',max:10,pas:1,d:l=>`DEF +${2*l} · ถือโล่มีโอกาสกันการโจมตีได้ทั้งหมด ${2*l}%`},
 sms:{n:'โล่พิพากษา',j:'tp',max:10,sp:l=>10+2*l,tg:'mob',acd:600,d:l=>`กระแทกด้วยโล่ ${150+30*l}% ธาตุแสง · มอนหยุดนิ่ง (ต้องถือโล่)`},
 hcr:{n:'กากบาทศักดิ์สิทธิ์',j:'tp',max:10,sp:l=>14+2*l,tg:'mob',acd:700,d:l=>`ฟันกากบาท 2 ครั้ง ครั้งละ ${120+25*l}% ธาตุแสง · อันเดด/ปีศาจโดนแรงขึ้น 50%`},
 dvo:{n:'คำสาบานพิทักษ์',j:'tp',max:10,sp:l=>20+2*l,tg:'party',acd:1500,d:l=>`ทั้งปาร์ตี้รับดาเมจลดลง ${5+2*l}% นาน 60 วิ`},
 kbl:{n:'พรอัศวิน',j:'tp',max:10,sp:l=>14+2*l,tg:'party',acd:1200,d:l=>`ฮีลตัวเองและเพื่อนใกล้ ๆ ${3+4*l} เท่าของ (Lv+INT+VIT)/8`},
 lum:{n:'ชำนาญผู้พิทักษ์',j:'lu',max:10,pas:1,d:l=>`DEF +${3*l} · MaxHP +${2*l}% · สกิลธาตุแสงสายเทมพลาร์แรงขึ้น ${3*l}%`},
 gns:{n:'ดาบแสงสวรรค์',j:'lu',max:10,sp:l=>40+4*l,tg:'mob',rng:300,cast:500,acd:1300,d:l=>`เสาแสงตกจากฟ้าวงกว้าง ${450+70*l}% ธาตุแสง`},
 aeg:{n:'กำแพงศรัทธา',j:'lu',max:10,sp:l=>60+5*l,tg:'party',acd:1500,d:l=>`ทั้งปาร์ตี้รับดาเมจลดลง ${20+2*l}% นาน 6 วิ`}});
Object.assign(BUFN,{dvo:'คำสาบานพิทักษ์',aeg:'กำแพงศรัทธา'});
Object.assign(FXN,{sms:'โล่พิพากษา!!',hcr:'กากบาทศักดิ์สิทธิ์!!',b_dvo:'คำสาบานพิทักษ์!!',b_aeg:'กำแพงศรัทธา!!',gns:'ดาบแสงสวรรค์!!',kbl:'พรอัศวิน!!'});
Object.assign(FXA,{sms:'bash',hcr:'pierce',gns:'magnus',b_dvo:'b_kyrie',b_aeg:'b_kyrie',kbl:'heal'});
Object.assign(MFX,{
 sms(x1,y1,x2,y2,c,t){VFX('boom',x2,y2+4,0,0,460,{pal:'holy',r:52,n:16,nosmoke:1});VFX('ray',x2,y2+10,0,0,520,{pal:'holy',h:150,w:16,cross:1});VFX('flash',x2,y2,0,0,180,{rgb:'255,240,190',a:.15});VFX('crack',x2,y2+14,0,0,700,{r:42,n:6,pal:'gold'});SHK(x2,y2,4,110);return 90},
 hcr(x1,y1,x2,y2,c,t){VFX('slash',x2,y2-12,0,0,360,{r:58,w:20,a0:-2.4,a1:.9,sq:.8,pal:'holy'});VFX('slash',x2,y2-12,0,0,360,{t0:t+130,r:58,w:20,a0:-.74,a1:-4.04,sq:.8,pal:'holy'});VFX('ray',x2,y2+6,0,0,600,{t0:t+200,pal:'holy',h:120,w:12,cross:1});VFX('boom',x2,y2,0,0,420,{t0:t+230,pal:'holy',r:40,n:12,nosmoke:1});return 230},
 gns(x1,y1,x2,y2,c,t){VFX('circle',x2,y2,0,0,1300,{r:150,rgb:'255,240,190'});for(let i=0;i<8;i++)VFX('ray',x2+(R()-.5)*230,y2+(R()-.5)*90,0,0,760,{t0:t+i*80,pal:'holy',h:420,w:22,cross:i%3===0});VFX('flash',x2,y2,0,0,300,{t0:t+200,rgb:'255,245,210',a:.22});VFX('boom',x2,y2,0,0,640,{t0:t+300,pal:'holy',r:120,n:24,nosmoke:1});SHK(x2,y2,5,200);return null},
 b_dvo(x1,y1,x2,y2,c,t){VFX('dome',x1,y1,0,0,1000,{r:50,pal:'holy'});VFX('motes',x1,y1,0,0,900,{r:32,n:10,shape:'spark',rgb:'255,230,150',up:70});addFx('txt',x1,y1-86,0,0,1100,{s:'🌙',c:'#ffe08a'});return null},
 b_aeg(x1,y1,x2,y2,c,t){VFX('dome',x1,y1,0,0,1200,{r:70,pal:'holy'});VFX('circle',x1,y1,0,0,1200,{r:80,rgb:'255,225,140'});VFX('motes',x1,y1,0,0,1100,{r:44,n:16,shape:'feather',rgb:'255,250,230',up:90});return null}});
const tpHK=()=>1+L(me,'lum')*.03;
function tpExec(id,m,l,T,tx,ty){const t=now();
 if(id==='sms'){if(!me.eq.shield){toast('โล่พิพากษา ต้องถือโล่');return}const d=Math.round(pd(m,150+30*l,'h')*tpHK());pushFx('sms',me.x,me.y-28,tx,ty,d);dealt(m,d,0,2,Math.round((1+.2*l)*1000));return}
 if(id==='hcr'){const k=(T.rc==='undead'||T.rc==='demon')?1.5:1;let d=0;for(let i=0;i<2;i++)d+=pd(m,120+25*l,'h');d=Math.round(d*k*tpHK());pushFx('hcr',me.x,me.y-28,tx,ty,d,2);dealt(m,d);return}
 if(id==='dvo'){party('dvo',l,60000);return}
 if(id==='kbl'){const D=der(me),a=Math.max(10,Math.floor((me.lv+D.s.int+D.s.vit)/8)*(3+4*l));party('heal',a,0);return}
 if(id==='gns'){const k=tpHK();pushFx('gns',0,0,m.rx,m.ry,0);aoe(m.rx,m.ry,160,mm=>Math.round(pd(mm,450+70*l,'h')*k),420);return}
 if(id==='aeg'){party('aeg',l,6000);return}}
/* damage taken: shield block (tpm) + party damage cuts (dvo, aeg) */
function tpHurt(d){const tb=L(me,'tpm');if(tb&&(me.c==='tp'||me.c==='lu')&&me.eq.shield&&R()*100<tb*2)return -1;const dv=act(me,'dvo'),ae=act(me,'aeg');if(dv||ae)d=Math.max(1,Math.round(d*(1-(dv?(5+2*dv)/100:0))*(1-(ae?(20+2*ae)/100:0))));return d}
/* the sworn path: a Swordsman Job 40 who has finished story ch.2 becomes a Templar at Lumina's statue */
const tpReady=()=>me&&me.c==='sw'&&me.jlv>=40&&skDone()&&(sqS().c|0)>=3;let tpStN=0;
const TPST={n:'รูปปั้นลูมินา',k:'tpst'};
function tpStUI(){if(!me)return;const a=me.jlv>=40,b=skDone(),c=(sqS().c|0)>=3,ok=me.c==='sw'&&a&&b&&c;
 openDlg('🌙 รูปปั้นลูมินา',`<div style="text-align:center;margin:2px 0 6px"><canvas id="tpEm" width="120" height="120" style="width:60px;height:60px"></canvas></div><p>"จันทร์เสี้ยวโอบดาว… ตราของผู้ที่ยังเฝ้ารอแสงของนาง"</p><p class="note">นักดาบที่สาบานตนต่อหน้ารูปปั้นจะได้เป็น <b>เทมพลาร์</b> อัศวินผู้ถือโล่แห่งลูมินา</p><div class="req"><div><span>นักดาบ Job Level 40 ขึ้นไป</span><span class="${me.c==='sw'&&a?'ok':'no'}">${me.c!=='sw'?'เฉพาะนักดาบ':a?'ผ่าน':`ตอนนี้ ${me.jlv}`}</span></div><div><span>ใช้ Skill Point ให้หมด</span><span class="${b?'ok':'no'}">${b?'ผ่าน':`เหลือ ${me.skp}`}</span></div><div><span>จบเควสลูมินาบท 2</span><span class="${c?'ok':'no'}">${c?'ผ่าน':'ยังไม่จบ'}</span></div></div>`+
 (ok?`<div class="jobs"><button data-job="tp" style="grid-column:1/3"><b>🌙 สาบานตนเป็น ${CLS.tp.n}</b><small>${CLS.tp.d} · Job Level เริ่มใหม่ที่ 1 สกิลเดิมยังอยู่ครบ</small></button></div>`:`<p class="note">ถ้าอยากเป็นอัศวินแบบเดิม ไปหาครูฝึกอาชีพในเมืองได้เหมือนเดิม</p>`),TPST,'job');
 const cv=$('#tpEm');if(cv){const og=g;try{g=cv.getContext('2d');g.translate(60,60);lmMoon(0,0,40,'#fff4b8','#e0a830',now(),.5)}catch(e){}g=og}}
function tpStTick(){if(!MAP||MAP.id!=='field'||!me||me.c!=='sw'||me.dead){tpStN=0;return}const n=dist(me.x,me.y,SQS.x,SQS.y+18)<52;if(n&&!tpStN&&$('#dlg').hidden&&tpReady())tpStUI();tpStN=n}
