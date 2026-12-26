import sys
sys.path.insert(0,'tools')
from srcpatch import rep,done
# 1. glowing small things: painted once with their glow, then only copied
rep("/* over everything: butterflies + fireflies */","""/* v0.9.9937 a small thing with a blurred glow is painted once at screen size and then only copied (a blur every frame is the dearest thing for a phone's graphics chip).
   k = name of the picture, box = where it lies around the current origin */
const GLOP=new Map();let GLOPK=0;function glowPic(k,bx,by,bw,bh,fn){const K=Math.max(1,DPR*Z);if(K!==GLOPK){GLOPK=K;GLOP.clear()}let c=GLOP.get(k);if(!c){if(GLOP.size>140)GLOP.clear();c=document.createElement('canvas');c.width=Math.ceil(bw*K);c.height=Math.ceil(bh*K);const G=g;g=c.getContext('2d');g.setTransform(K,0,0,K,-bx*K,-by*K);try{fn()}finally{g=G}GLOP.set(k,c)}g.drawImage(c,bx,by,c.width/K,c.height/K)}
/* a small round dot of one colour: a copied picture instead of a shape cut anew for each dot */
const DOTC=new Map();function dotPut(x,y,rx,ry){const k=g.fillStyle;if(typeof k!=='string'){el(x,y,rx,ry);return}let c=DOTC.get(k);if(!c){if(DOTC.size>60)DOTC.clear();c=document.createElement('canvas');c.width=c.height=20;const q=c.getContext('2d');q.fillStyle=k;q.beginPath();q.arc(10,10,9,0,7);q.fill();DOTC.set(k,c)}g.drawImage(c,x-rx*1.111,y-ry*1.111,rx*2.222,ry*2.222)}
/* over everything: butterflies + fireflies */""")
rep("function bfgFly(x,y,s,col,rot,op,t){g.save();g.translate(x,y);g.rotate(rot);g.shadowColor=col;g.shadowBlur=6;const w=op;","""function bfgFly(x,y,s,col,rot,op,t){const j=Math.round((op-.35)/.65*8);g.save();g.translate(x,y);g.rotate(rot);g.scale(s/.8,s/.8);glowPic('bf'+col+j,-14,-13,28,26,()=>bfgFly0(.8,col,.35+j*.65/8));g.restore()}
function bfgFly0(s,col,w){g.save();g.shadowColor=col;g.shadowBlur=6;""")
rep(" const p=.6+.4*Math.sin(t/700);g.save();g.shadowColor='#ffe08a';g.shadowBlur=8*p;g.fillStyle=`rgba(255,226,140,${.55+.4*p})`;g.beginPath();g.moveTo(x,y-63);g.quadraticCurveTo(x+4,y-57,x+.6,y-50);g.quadraticCurveTo(x-4,y-57,x,y-63);g.fill();g.restore()}",
" const j=Math.round((.6+.4*Math.sin(t/700))*12);g.save();g.translate(x,y-57);glowPic('ba'+j,-12,-15,24,30,()=>{const p=j/12;g.shadowColor='#ffe08a';g.shadowBlur=8*p;g.fillStyle=`rgba(255,226,140,${.55+.4*p})`;g.beginPath();g.moveTo(0,-6);g.quadraticCurveTo(4,0,.6,7);g.quadraticCurveTo(-4,0,0,-6);g.fill()});g.restore()}")
rep(" g.save();g.shadowColor='#7ae0ff';g.shadowBlur=10*p;g.fillStyle=`rgba(190,240,255,${.75+.25*p})`;g.beginPath();g.moveTo(x+sw-4.5,y-19);g.quadraticCurveTo(x+sw,y-28,x+sw+4.5,y-19);g.quadraticCurveTo(x+sw,y-15.5,x+sw-4.5,y-19);g.fill();g.restore()}",
" const j=Math.round(p*12);g.save();g.translate(x+sw,y-19);glowPic('bb'+j,-14,-16,28,28,()=>{const p=j/12;g.shadowColor='#7ae0ff';g.shadowBlur=10*p;g.fillStyle=`rgba(190,240,255,${.75+.25*p})`;g.beginPath();g.moveTo(-4.5,0);g.quadraticCurveTo(0,-9,4.5,0);g.quadraticCurveTo(0,3.5,-4.5,0);g.fill()});g.restore()}")
rep("g.fillStyle=`rgba(240,255,170,${a})`;g.beginPath();g.arc(x,y,1.2,0,7);g.fill();g.fillStyle=`rgba(240,255,170,${a*.25})`;g.beginPath();g.arc(x,y,3.4,0,7);g.fill()}","g.fillStyle='#f0ffaa';g.globalAlpha=a;dotPut(x,y,1.2,1.2);g.globalAlpha=a*.25;dotPut(x,y,3.4,3.4)}g.globalAlpha=1;")
# oasis
rep("g.save();g.shadowColor='#ffd24a';g.shadowBlur=8*p;g.strokeStyle=`rgba(255,210,74,${.6+.4*p})`;g.lineWidth=1.3;g.beginPath();g.arc(B.x,B.y+6,3,0,7);g.stroke();for(let i=0;i<8;i++){const a=i*.785;g.beginPath();g.moveTo(B.x+Math.cos(a)*4.5,B.y+6+Math.sin(a)*4.5);g.lineTo(B.x+Math.cos(a)*6.5,B.y+6+Math.sin(a)*6.5);g.stroke()}g.restore()}",
"g.save();g.translate(B.x,B.y+6);oasSun('ob',p,8,3,4.5,6.5,1.3);g.restore()}\nfunction oasSun(k,p,bl,r,r1,r2,lw){const j=Math.round(p*12);glowPic(k+j,-19,-19,38,38,()=>{const p=j/12;g.shadowColor='#ffd24a';g.shadowBlur=bl*p;g.strokeStyle=`rgba(255,210,74,${.6+.4*p})`;g.lineWidth=lw;g.beginPath();g.arc(0,0,r,0,7);g.stroke();for(let i=0;i<8;i++){const a=i*.785;g.beginPath();g.moveTo(Math.cos(a)*r1,Math.sin(a)*r1);g.lineTo(Math.cos(a)*r2,Math.sin(a)*r2);g.stroke()}})}")
rep("g.save();g.shadowColor='#ffd24a';g.shadowBlur=10*q;g.strokeStyle=`rgba(255,210,74,${.6+.4*q})`;g.lineWidth=1.5;g.beginPath();g.arc(sx,sy,5,0,7);g.stroke();for(let i=0;i<8;i++){const a=i*.785;g.beginPath();g.moveTo(sx+Math.cos(a)*7,sy+Math.sin(a)*7);g.lineTo(sx+Math.cos(a)*10,sy+Math.sin(a)*10);g.stroke()}g.restore()}",
"g.save();g.translate(sx,sy);oasSun('ow',q,10,5,7,10,1.5);g.restore()}")
rep("const col=OADC[i%4];g.shadowColor=col;g.shadowBlur=5;g.fillStyle=col;g.fillRect(-.8,-6,1.6,12);g.globalAlpha=.55+.3*hv;g.fillStyle='#e8f8ff';for(const s of[-1,1]){g.beginPath();g.ellipse(s*5,-3,5,1.6+hv*.4,s*.2,0,7);g.ellipse(s*4.5,0,4.5,1.4,-s*.2,0,7);g.fill()}g.restore()}}",
"const col=OADC[i%4],j=Math.round(hv*4);glowPic('od'+i%4+j,-16,-13,32,26,()=>{const hv=j/4;g.shadowColor=col;g.shadowBlur=5;g.fillStyle=col;g.fillRect(-.8,-6,1.6,12);g.globalAlpha=.55+.3*hv;g.fillStyle='#e8f8ff';for(const s of[-1,1]){g.beginPath();g.ellipse(s*5,-3,5,1.6+hv*.4,s*.2,0,7);g.ellipse(s*4.5,0,4.5,1.4,-s*.2,0,7);g.fill()}});g.restore()}}")
# 2. particles of every map
rep("g.rotate(a.ph);el(0,0,3,1.8);","g.rotate(a.ph);dotPut(0,0,3,1.8);")
rep("g.rotate(a.ph*.8);el(0,0,4,2);","g.rotate(a.ph*.8);dotPut(0,0,4,2);")
rep("el(a.x-2,a.y,2.5,3*f+.5);el(a.x+2,a.y,2.5,3*f+.5)}","dotPut(a.x-2,a.y,2.5,3*f+.5);dotPut(a.x+2,a.y,2.5,3*f+.5)}")
rep("g.fillStyle=a.c;el(a.x,a.y,2,2);g.globalAlpha*=.35;el(a.x,a.y,6,6)}","g.fillStyle=a.c;dotPut(a.x,a.y,2,2);g.globalAlpha*=.35;dotPut(a.x,a.y,6,6)}")
rep("el(a.x+Math.sin(a.ph)*6,a.y,2,2)}else if","dotPut(a.x+Math.sin(a.ph)*6,a.y,2,2)}else if")
rep("else el(a.x,a.y,1.6,1.6)}\n g.globalAlpha=1}","else dotPut(a.x,a.y,1.6,1.6)}\n g.globalAlpha=1}")
rep("g.fillStyle='rgba(160,255,220,.5)';for(let k=0;k<4;k++){g.beginPath();g.arc(x-20+k*13,y+((k*7)%9)-4,1.4,0,7);g.fill()}}","g.fillStyle='rgba(160,255,220,.5)';for(let k=0;k<4;k++)dotPut(x-20+k*13,y+((k*7)%9)-4,1.4,1.4)}")
rep("g.fillStyle=['#bff6ff','#e6c8ff','#fff3a8'][i%3];g.beginPath();g.arc(x,y,1.5+(i%3)*.6,0,7);g.fill()}","g.fillStyle=['#bff6ff','#e6c8ff','#fff3a8'][i%3];dotPut(x,y,1.5+(i%3)*.6,1.5+(i%3)*.6)}")
rep("function hStore(c,o,t,S,atk,busy,wq,mine,id){","function hStore(c,o,t,S,atk,busy,wq,mine,id){if(HMB&&mine&&!HWM&&t!==HMB){const d=t-HMB;HMB=0;if(d>0&&d<1500)HMC=HMC*.5+Math.min(400,d)*.5}")
# 3. my own pictures: the time between two new ones follows what one costs on this phone (standing and walking only; blows are never held back)
rep("let HTN=0,HWM=0,HMF=null,HMK='',HMT=0;","let HMC=0,HMB=0;/* how long the frame with a new picture of me took on this phone, ms (its drawing included); HMB = when that picture was made */\nlet HTN=0,HWM=0,HMF=null,HMK='',HMT=0;")
rep("d<(atk||hh?42:o.mv?70:130))","d<(atk||hh?42:o.mv?Math.max(70,Math.min(160,HMC*2)):Math.max(130,Math.min(700,HMC*5))))")
rep("try{F.em=hRend(F.cv,S,o,()=>drawChar0(c,o,tb),F.B)}finally{HTL=h0;","if(mine)HMB=t;try{F.em=hRend(F.cv,S,o,()=>drawChar0(c,o,tb),F.B)}finally{HTL=h0;")
rep("if(HTN||t-HWT<110&&t>=HWT||","if(HTN||t-HWT<Math.max(110,Math.min(900,HMC*5))&&t>=HWT||")
rep("VER='0.9.9936',NEWSD='26 ธ.ค.',NEWSN=204;","VER='0.9.9937',NEWSD='26 ธ.ค.',NEWSN=205;")
rep("'✨ หน้าแรกและหน้าเลือกตัวละครลื่นขึ้นมาก'];","'✨ หน้าแรกและหน้าเลือกตัวละครลื่นขึ้นมาก','✨ ปรับความลื่นทุกแมพ โดยเฉพาะสวนดอกไม้ในป่าและโอเอซิสกลางทะเลทราย'];")
done()
