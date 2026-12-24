# builds src/js/38zg_statue.js from mockups/statue3.js (design 3b), split in: still part below the water (1), water (2), still part above it (4), flames (8)
m=open('mockups/statue3.js').read()
def cut(a,b,s=m):
    i=s.index(a);return s[i:s.index(b,i)]
def R(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:60]);return s.replace(a,b)
head=cut("const {P:sP","/* feathered wing")
mid=cut("const sPetals=","/* 1. ")
f=cut("function stFount(t,done,hiB){","/* 3b.")
rip=cut("for(let i=0;i<3;i++){const u=(t/2600","\n",f);f=R(f,rip,"")
tw=cut("for(const[a,r]of[[3.6,2.6]","}",f);tw=f[f.index(tw):f.index("'#fffbe2')}",f.index(tw))+len("'#fffbe2')}")];f=R(f,tw,"")
f=R(f,"function stFount(t,done,hiB){","function stFount(t,done,P){const cy=-88,Ro=73,Ri=60,lady=f=>sAt(0,-24,0,.92,.92,()=>{g.translate(0,24);f()});if(P&1){")
f=R(f,"const cy=-88,Ro=73,Ri=60;g.save()","g.save()")
f=R(f,"if(hiB)for(const k of[-1,1])","for(const k of[-1,1])")
f=R(f,"sAt(0,-24,0,.92,.92,()=>{g.translate(0,24);\n /* hair","lady(()=>{\n /* hair")
f=R(f," /* water of light */"," sGlow(35,-48,24,'150,230,255',.5)})}\n if(P&2){"+tw.replace('cy+','-88+')+"\n g.save();g.beginPath();g.rect(26,-30,64,50);g.clip();"+rip+"g.restore();\n /* water of light */lady(()=>{")
f=R(f,"sGlow(35,-48,24,'150,230,255',.5);const wv","const wv")
f=R(f," /* jar */"," })}\n if(P&4){lady(()=>{/* jar */")
f=R(f,"if(!hiB)sPetals(26,78,.24,12)}","}}")
b=cut("function stFountB(t,done){const U=33;","const STN=")
b=R(b,"function stFountB(t,done){const U=33;","function stAll(t,done,P){const U=33;if(P&1){")
b=R(b," g.save();g.translate(0,-U);\n"," }\n g.save();g.translate(0,-U);")
b=R(b,"/* heavy blocks under the feet of the gate, behind the pool */stFount(t,done,1);\n g.restore();","stFount(t,done,P);g.restore();")
b=R(b,"for(const k of[-1,1]){const x=k*70,y=6;mb(","if(P&12)for(const k of[-1,1]){const x=k*70,y=6;if(P&4){mb(")
b=R(b,"sGlow(x,y-16,15,'255,180,80',.45);const q","sGlow(x,y-16,15,'255,180,80',.45)}if(P&8){const q")
b=R(b,"sf('#fffbe0')}\n sPetals(26,92,.25,14)}","sf('#fffbe0')}}\n if(P&4)sPetals(26,92,.25,14)}")
out="""/* ===== v0.9.985 the statue of Lumina in the middle of the town: a moon fountain on a tall base. Made by tools/mk_statue.py from the owner's picked design (3, tall base).
   Still parts are baked (tsBake) in two layers with the water between them; only water, stars and candle flames are drawn live. The face stays blank until the story is over. ===== */
const LSTAT=(()=>{
"""+head+mid+f+b+"""
/* thin dark line only around the outside: silhouette copies behind the picture */
const rim=(t,done)=>{const m=g.getTransform(),G0=g,W0=g.canvas.width,H0=g.canvas.height,mk=()=>{const c=document.createElement('canvas');c.width=W0;c.height=H0;return c},c=mk(),gf=GFX;g=c.getContext('2d');g.setTransform(m);GFX=0;try{stAll(t,done,15)}finally{GFX=gf;g=G0}
 const s=mk(),y=s.getContext('2d');y.drawImage(c,0,0);y.globalCompositeOperation='source-in';y.fillStyle='#2b2a4a';y.fillRect(0,0,W0,H0);const R=.8*Math.hypot(m.a,m.b);g.save();g.setTransform(1,0,0,1,0,0);for(let k=0;k<16;k++)g.drawImage(s,Math.cos(k*.3927)*R,Math.sin(k*.3927)*R);g.restore()};
return{all:stAll,rim}})();
const LSK=1.02;
function drawStatue(t){const done=!!sqDone(),k=(done?1:0)+''+(GFX>0?1:0),bk=(n,P,r)=>tsBake('lst'+n+k,-108,-220,216,262,()=>{g.scale(LSK,LSK);if(r)LSTAT.rim(700,done);LSTAT.all(700,done,P)}),a=bk('a',1,1),b=bk('b',4,0),{x,y}=SQS;
 g.fillStyle='rgba(60,36,30,.24)';el(x+3,y+12,92,25);
 if(a)tsImg(a,x,y);const live=P=>{g.save();g.translate(x,y);g.scale(LSK,LSK);LSTAT.all(t,done,P);g.restore()};
 if(a&&b){live(2);tsImg(b,x,y);live(8)}
 const S=sqSt();if(S&&S.k==='spot'&&S.map==='field'&&sqCh()===SQC[1])cGlow(x,y-120,70+8*Math.sin(t/250),'255,236,160',.45);
 if(tpReady())emote('!',x+34,y-196,1)}
/* he stands on the base like on a wall: an oval, and walking on slides around it */
const STBX=96,STBY=36;
const stIn=(x,y)=>Math.hypot((x-SQS.x)/STBX,(y-SQS.y-2)/STBY);
function stBlock(dt){if(!MAP||MAP.id!=='field'||stIn(me.x,me.y)>=1)return;const X=SQS.x,Y=SQS.y+2;let a=Math.atan2((me.y-Y)/STBY,(me.x-X)/STBX);if(me.x===X&&me.y===Y)a=Math.PI/2;
 const px=stBlock.x,py=stBlock.y,inn=stIn(me.tx,me.ty)<1;
 if(me.mv&&!inn){let q=Math.atan2((me.ty-Y)/STBY,(me.tx-X)/STBX)-a;q=Math.atan2(Math.sin(q),Math.cos(q));const s=165*dt/Math.max(20,Math.hypot(STBX*Math.sin(a),STBY*Math.cos(a)));a+=Math.sign(q)*Math.min(Math.abs(q),s)}
 me.x=X+Math.cos(a)*STBX*1.001;me.y=Y+Math.sin(a)*STBY*1.001;
 /* a target inside the base: stop once there is nothing left to slide */if(inn&&!me.npc&&!me.at&&Math.hypot(me.x-px,me.y-py)<.35){me.tx=me.x;me.ty=me.y}stBlock.x=me.x;stBlock.y=me.y}
/* tap the statue = walk up and open its window */
const stHit=p=>MAP&&MAP.id==='field'&&Math.abs(p.x-SQS.x)<(p.y>SQS.y-60?86:66)&&p.y<SQS.y+30&&p.y>SQS.y-196?TPST:null;
const stNear=()=>stIn(me.x,me.y)<1.25;
function stUI(){if(!me)return;if(me.c==='sw'){tpStUI();return}if(isTpl()){msUI();return}const d=sqDone(),q=sqS(),c=Math.min(SQN,Math.max(0,(q.c|0)-1));
 openDlg('🌙 รูปปั้นลูมินา',`<div style="text-align:center;margin:2px 0 6px"><canvas id="tpEm" width="120" height="120" style="width:60px;height:60px"></canvas></div><p>${d?'"เธอตามหาฉันจนเจอ… ขอบคุณที่จำฉันได้"':'"จันทร์เสี้ยวโอบดาว… ตราของผู้ที่ยังเฝ้ารอแสงของนาง"'}</p><p class="note">${d?'เทพธิดาลูมินา ผู้สร้างดินแดนนี้ ใบหน้าบนหินกลับมาแล้ว':'เทพธิดาลูมินา ผู้สร้างดินแดนนี้ ใบหน้าบนหินยังว่างเปล่า เพราะไม่มีใครจำนางได้'}</p><div class="req"><div><span>เนื้อเรื่องตามหาเทพธิดาลูมินา</span><span class="${d?'ok':'no'}">${d?'จบแล้ว':`${c}/${SQN} บท`}</span></div></div><p class="note">⚔️ นักดาบสาบานตนเป็นเทมพลาร์ได้ที่นี่<br>🛡️ เทมพลาร์และผู้พิทักษ์ลูมินาคราฟต์เซ็ตจันทราศักดิ์สิทธิ์ได้ที่นี่</p>`,TPST,'lstat');tpEmDraw()}
function tpEmDraw(){const cv=$('#tpEm');if(cv){const og=g;try{g=cv.getContext('2d');g.translate(60,60);lmMoon(0,0,40,'#fff4b8','#e0a830',now(),.5)}catch(e){}g=og}}
"""
open('src/js/38zg_statue.js','w').write(out)
