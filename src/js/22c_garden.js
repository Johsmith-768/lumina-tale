/* ===== v0.9.83: Moonlight Butterfly Garden (สวนผีเสื้อแสงจันทร์) in the middle of Nilwan Forest.
   A clearing with flowers, a pond and an old stone arch; small glowing butterflies and fireflies.
   Standing inside (3 s after the last hit taken) restores HP/SP 3x faster; monsters cannot enter. ===== */
MAPS.forest.garden={x:1200,y:1200,r:210};MAPS.forest.kwa={x:1200,y:1320};
const BFGY=.82;
const inGarden=(x,y)=>{const G=MAP&&(MAP.garden||MAP.oasis);if(!G)return false;const dx=x-G.x,dy=(y-G.y)/(G.e||BFGY);return dx*dx+dy*dy<G.r*G.r};
const BFG={cv:null,id:'',acc:0,accS:0,nt:0,inT:0,was:0,ban:0,el:null};
function bfgRand(s){return()=>(s=(s*16807)%2147483647)/2147483647}
/* pond + arch position (world) */
function bfgPts(G){return{px:G.x+G.r*.32,py:G.y-G.r*.12,ax:G.x-G.r*.3,ay:G.y-G.r*.3}}
/* ground: drawn once into a cached canvas (2x), then blitted each frame */
function bfgBake(G){const S=2,pad=24,w=Math.ceil((G.r+pad)*2),h=Math.ceil((G.r*BFGY+pad)*2),cv=document.createElement('canvas');cv.width=w*S;cv.height=h*S;const c=cv.getContext('2d');c.scale(S,S);
 const cx=w/2,cy=h/2,R=G.r,r=bfgRand(13),P=bfgPts(G),px=P.px-G.x+cx,py=P.py-G.y+cy;
 c.save();c.translate(cx,cy);c.scale(1,BFGY);const gr=c.createRadialGradient(0,0,0,0,0,R+pad);gr.addColorStop(0,'#86c870');gr.addColorStop(.74,'#6cb35e');gr.addColorStop(.86,'rgba(108,179,94,.85)');gr.addColorStop(1,'rgba(60,120,60,0)');c.fillStyle=gr;c.beginPath();c.arc(0,0,R+pad,0,7);c.fill();c.restore();
 for(let i=0;i<190;i++){const a=r()*6.28,d=Math.sqrt(r())*R*.86,x=cx+Math.cos(a)*d,y=cy+Math.sin(a)*d*BFGY;c.strokeStyle='rgba(70,140,60,.7)';c.lineWidth=1;c.beginPath();c.moveTo(x,y);c.lineTo(x-1.5,y-4);c.moveTo(x,y);c.lineTo(x+1.5,y-4);c.stroke()}
 for(let i=0;i<8;i++){const t=i/7,x=cx+Math.sin(t*2.2)*14,y=cy+R*BFGY+6-t*R*.62;c.fillStyle='#c9c3b4';c.strokeStyle='rgba(60,50,40,.35)';c.lineWidth=1;c.beginPath();c.ellipse(x,y,10-t*2.5,5.5-t*1.2,0,0,7);c.fill();c.stroke()}
 c.fillStyle='#5fb0d0';c.strokeStyle='#8fd0e8';c.lineWidth=2.5;c.beginPath();c.ellipse(px,py,R*.22,R*.13,0,0,7);c.fill();c.stroke();
 c.fillStyle='rgba(255,255,255,.55)';c.beginPath();c.ellipse(px-10,py-5,R*.07,R*.022,0,0,7);c.fill();
 for(const[dx,dy]of[[-14,5],[12,-4],[26,7]]){c.fillStyle='#3e8a4a';c.beginPath();c.arc(px+dx,py+dy,6,.3,6);c.lineTo(px+dx,py+dy);c.fill()}
 c.fillStyle='#f5b8d8';c.beginPath();c.ellipse(px+12,py-7,3.4,4.6,0,0,7);c.ellipse(px+8.5,py-6,2.8,4,-.5,0,7);c.ellipse(px+15.5,py-6,2.8,4,.5,0,7);c.fill();
 const cols=['#ff8fb8','#ffd24a','#ffffff','#b48cff','#8fd8ff','#ff7a5a'];
 for(let i=0;i<210;i++){const a=r()*6.28,d=R*(.3+r()*.6),x=cx+Math.cos(a)*d,y=cy+Math.sin(a)*d*BFGY;if(Math.hypot(x-px,(y-py)*1.6)<R*.27)continue;if(Math.abs(x-cx)<18&&y>cy+R*.12)continue;
  const col=cols[(i*7)%cols.length],s=1.7+r()*1.7;c.strokeStyle='#3a7a3a';c.lineWidth=1;c.beginPath();c.moveTo(x,y);c.lineTo(x,y-s*2.4);c.stroke();
  c.fillStyle=col;for(let k=0;k<5;k++){const b=k*1.256;c.beginPath();c.arc(x+Math.cos(b)*s*.55,y-s*2.4+Math.sin(b)*s*.55,s*.48,0,7);c.fill()}c.fillStyle='#ffe9a0';c.beginPath();c.arc(x,y-s*2.4,s*.3,0,7);c.fill()}
 BFG.ox=G.x-cx;BFG.oy=G.y-cy;BFG.w=w;BFG.h=h;return cv}
function bfgProps(t){const G=MAP.garden;if(!G)return;const vw=W/Z/2+G.r+40,vh=H/Z/2+G.r+40;if(Math.abs(cam.x-G.x)>vw||Math.abs(cam.y-G.y)>vh)return;
 if(!BFG.cv||BFG.id!==MAP.id){BFG.cv=bfgBake(G);BFG.id=MAP.id}g.drawImage(BFG.cv,BFG.ox,BFG.oy,BFG.w,BFG.h);
 // soft sun shafts
 g.save();g.globalCompositeOperation='lighter';for(let i=0;i<4;i++){const x=G.x-G.r*.55+i*G.r*.36,sw=Math.sin(t/2600+i)*.04+.1;const lg=g.createLinearGradient(x,G.y-G.r*1.4,x+30,G.y+G.r*.4);lg.addColorStop(0,`rgba(255,250,200,${sw})`);lg.addColorStop(1,'rgba(255,250,200,0)');g.fillStyle=lg;g.beginPath();g.moveTo(x,G.y-G.r*1.4);g.lineTo(x+18,G.y-G.r*1.4);g.lineTo(x+54,G.y+G.r*.4);g.lineTo(x+22,G.y+G.r*.4);g.fill()}g.restore();
 // pond shimmer
 const P=bfgPts(G);g.strokeStyle=`rgba(230,250,255,${.25+.2*Math.sin(t/500)})`;g.lineWidth=1.2;g.beginPath();g.ellipse(P.px+Math.sin(t/900)*8,P.py+4,14+Math.sin(t/400)*3,3,0,0,7);g.stroke()}
/* y-sorted props: stone arch + glass-bell flowers */
function bfgPush(Ls,t,vis){const G=MAP.garden;if(!G||!vis(G.x,G.y-G.r*.3)&&!vis(G.x,G.y+G.r*.5)&&Math.abs(cam.x-G.x)>W/Z/2+G.r)return;const P=bfgPts(G);
 Ls.push([P.ay,()=>bfgArch(P.ax,P.ay,t)]);
 for(let i=0;i<9;i++){const a=i*.7+.3,x=G.x+Math.cos(a)*G.r*.62,y=G.y+Math.sin(a)*G.r*.5;if(vis(x,y))Ls.push([y,()=>bfgBell(x,y,t,i)])}}
function bfgArch(x,y,t){g.fillStyle='rgba(0,0,0,.18)';g.beginPath();g.ellipse(x,y+2,30,6,0,0,7);g.fill();
 g.fillStyle='#a8a698';g.strokeStyle='#3a3a40';g.lineWidth=1.6;g.fillRect(x-24,y-44,10,46);g.strokeRect(x-24,y-44,10,46);g.fillRect(x+14,y-44,10,46);g.strokeRect(x+14,y-44,10,46);
 g.fillStyle='rgba(255,255,255,.18)';g.fillRect(x-24,y-44,3,46);g.fillRect(x+14,y-44,3,46);g.fillStyle='#a8a698';
 g.beginPath();g.moveTo(x-27,y-44);g.quadraticCurveTo(x,y-70,x+27,y-44);g.lineTo(x+27,y-37);g.quadraticCurveTo(x,y-60,x-27,y-37);g.closePath();g.fill();g.stroke();
 g.strokeStyle='#3e8a3e';g.lineWidth=2;g.beginPath();g.moveTo(x-21,y);g.quadraticCurveTo(x-30,y-26,x-17,y-52);g.quadraticCurveTo(x,y-64,x+17,y-50);g.stroke();
 g.fillStyle='#4f9a44';for(const[lx,ly]of[[-25,-14],[-22,-34],[-10,-58],[8,-60],[18,-50]]){g.beginPath();g.ellipse(x+lx,y+ly,3.2,1.8,.6,0,7);g.fill()}
 const j=Math.round((.6+.4*Math.sin(t/700))*12);g.save();g.translate(x,y-57);glowPic('ba'+j,-12,-15,24,30,()=>{const p=j/12;g.shadowColor='#ffe08a';g.shadowBlur=8*p;g.fillStyle=`rgba(255,226,140,${.55+.4*p})`;g.beginPath();g.moveTo(0,-6);g.quadraticCurveTo(4,0,.6,7);g.quadraticCurveTo(-4,0,0,-6);g.fill()});g.restore()}
function bfgBell(x,y,t,i){const sw=Math.sin(t/900+i)*1.5,p=.55+.45*Math.sin(t/800+i*1.7);g.strokeStyle='#2e6a3a';g.lineWidth=1.4;g.beginPath();g.moveTo(x,y);g.quadraticCurveTo(x+3,y-10,x+sw,y-19);g.stroke();
 const j=Math.round(p*12);g.save();g.translate(x+sw,y-19);glowPic('bb'+j,-14,-16,28,28,()=>{const p=j/12;g.shadowColor='#7ae0ff';g.shadowBlur=10*p;g.fillStyle=`rgba(190,240,255,${.75+.25*p})`;g.beginPath();g.moveTo(-4.5,0);g.quadraticCurveTo(0,-9,4.5,0);g.quadraticCurveTo(0,3.5,-4.5,0);g.fill()});g.restore()}
/* v0.9.9937 a small thing with a blurred glow is painted once at screen size and then only copied (a blur every frame is the dearest thing for a phone's graphics chip).
   k = name of the picture, box = where it lies around the current origin */
const GLOP=new Map();let GLOPK=0;function glowPic(k,bx,by,bw,bh,fn){const K=Math.max(1,DPR*Z);if(K!==GLOPK){GLOPK=K;GLOP.clear()}let c=GLOP.get(k);if(!c){if(GLOP.size>140)GLOP.clear();c=document.createElement('canvas');c.width=Math.ceil(bw*K);c.height=Math.ceil(bh*K);const G=g;g=c.getContext('2d');g.setTransform(K,0,0,K,-bx*K,-by*K);try{fn()}finally{g=G}GLOP.set(k,c)}g.drawImage(c,bx,by,c.width/K,c.height/K)}
/* a small round dot of one colour: a copied picture instead of a shape cut anew for each dot */
/* v0.99676 a firefly: the spot and its glow are one picture (were two each) */
const FLYC=new Map();function flyPut(x,y,k,r,R,ha){const K=k+r+R;let c=FLYC.get(K);if(!c){if(FLYC.size>60)FLYC.clear();c=document.createElement('canvas');c.width=c.height=48;const q=c.getContext('2d');q.fillStyle=k;q.globalAlpha=ha;q.beginPath();q.arc(24,24,21.6,0,7);q.fill();q.globalAlpha=1;q.beginPath();q.arc(24,24,21.6*r/R,0,7);q.fill();FLYC.set(K,c)}const s=R*1.111;g.drawImage(c,x-s,y-s,s*2,s*2)}
const DOTC=new Map();function dotPut(x,y,rx,ry){const k=g.fillStyle;if(typeof k!=='string'){el(x,y,rx,ry);return}let c=DOTC.get(k);if(!c){if(DOTC.size>60)DOTC.clear();c=document.createElement('canvas');c.width=c.height=20;const q=c.getContext('2d');q.fillStyle=k;q.beginPath();q.arc(10,10,9,0,7);q.fill();DOTC.set(k,c)}g.drawImage(c,x-rx*1.111,y-ry*1.111,rx*2.222,ry*2.222)}
/* over everything: butterflies + fireflies */
const BFC=['#8ff0ff','#ffb8f0','#fff28a','#b8a0ff','#8affc8'];
function bfgFly(x,y,s,col,rot,op,t){const j=Math.round((op-.35)/.65*8);g.save();g.translate(x,y);g.rotate(rot);g.scale(s/.8,s/.8);glowPic('bf'+col+j,-14,-13,28,26,()=>bfgFly0(.8,col,.35+j*.65/8));g.restore()}
function bfgFly0(s,col,w){g.save();g.shadowColor=col;g.shadowBlur=6;
 g.fillStyle=col;g.globalAlpha=.92;g.beginPath();g.ellipse(-5*s*w,-3*s,6*s*w,5*s,-.5,0,7);g.ellipse(5*s*w,-3*s,6*s*w,5*s,.5,0,7);g.fill();
 g.globalAlpha=.75;g.beginPath();g.ellipse(-4*s*w,4*s,4*s*w,3.5*s,.4,0,7);g.ellipse(4*s*w,4*s,4*s*w,3.5*s,-.4,0,7);g.fill();
 g.globalAlpha=1;g.fillStyle='#fffbe8';g.beginPath();g.ellipse(-5*s*w,-3*s,2*s*w,1.6*s,-.5,0,7);g.ellipse(5*s*w,-3*s,2*s*w,1.6*s,.5,0,7);g.fill();
 g.shadowBlur=0;g.fillStyle='#2a2040';g.fillRect(-.7*s,-5*s,1.4*s,10*s);g.restore()}
function bfgOver(t){const G=MAP.garden;if(!G)return;if(Math.abs(cam.x-G.x)>W/Z/2+G.r+60||Math.abs(cam.y-G.y)>H/Z/2+G.r+60)return;const P=bfgPts(G);
 for(let i=0;i<24;i++){const ph=i*2.399,sp=1/(5200+(i*373)%3000),a=t*sp*6.283+ph,rr=G.r*(.25+((i*53)%60)/100),x=G.x+Math.cos(a)*rr+Math.sin(t/1300+i)*14,y=G.y-24+Math.sin(a*1.3)*rr*.55+Math.sin(t/700+i*3)*8;
  const dx=-Math.sin(a),op=.35+.65*Math.abs(Math.sin(t/(90+(i%5)*12)+i));bfgFly(x,y,.5+((i*29)%20)/100,BFC[i%5],dx*.35,op,t)}
 {const op=.35+.65*Math.abs(Math.sin(t/140));bfgFly(P.ax+24+Math.sin(t/1600)*4,P.ay-60+Math.sin(t/900)*3,.62,'#ffd86a',.25,op,t)}
 for(let i=0;i<40;i++){const x=G.x+Math.sin(t/(2100+i*37)+i*1.7)*G.r*1.05,y=G.y-30+Math.cos(t/(2600+i*29)+i*2.3)*G.r*.75,a=.35+.5*Math.max(0,Math.sin(t/(380+i*11)+i));g.globalAlpha=a;flyPut(x,y,'#f0ffaa',1.2,3.4,.25)}g.globalAlpha=1;
 bfgHud(t)}
/* rest bonus: called from updMe after normal regen */
function bfgRegen(D,dt){if(!me||me.dead||!inGarden(me.x,me.y)){BFG.inT=0;return}const t=now();if(!BFG.inT)BFG.inT=t;if(t-(me.huT||0)<3000)return;
 const h0=me.hp,s0=me.sp;me.hp=Math.min(D.mhp,me.hp+(D.mhp*.004+D.s.vit*.05+L(me,'hpr')*.6)*2*dt);me.sp=Math.min(D.msp,me.sp+(D.msp*.006+D.s.int*.04+L(me,'spr')*.35)*2*dt);
 BFG.acc+=me.hp-h0;BFG.accS+=me.sp-s0;if(t>BFG.nt){BFG.nt=t+2000;const a=Math.round(BFG.acc),b=Math.round(BFG.accS);if(a>0)num(me.x-10,me.y-64,'+'+a,'#6dff8a',.85);if(b>0)num(me.x+16,me.y-50,'+'+b,'#7ac8ff',.8);BFG.acc=0;BFG.accS=0}}
function bfgHud(t){bfgArchBtn(t);const on=!!(me&&!me.dead&&inGarden(me.x,me.y));if(on!==!!BFG.was){BFG.was=on;if(!BFG.el){const d=document.createElement('div');d.id='bfgB';d.style.cssText='position:fixed;left:10px;top:calc(env(safe-area-inset-top,0px) + 84px);z-index:30;pointer-events:none;background:rgba(20,60,40,.85);border:1px solid #7dff9a;color:#d8ffe0;font:600 12px Mitr,sans-serif;padding:4px 9px;border-radius:10px;transition:opacity .4s;opacity:0';d.textContent='🌸 พักในสวน · ฟื้น HP/SP ×3';document.body.appendChild(d);BFG.el=d}if(on){const oa=!!(MAP&&MAP.oasis);BFG.el.textContent=oa?'💧 พักที่โอเอซิส · ฟื้น HP/SP ×3':'🌸 พักในสวน · ฟื้น HP/SP ×3';BFG.el.style.background=oa?'rgba(16,56,70,.88)':'rgba(20,60,40,.85)';BFG.el.style.borderColor=oa?'#7ae0f0':'#7dff9a';BFG.el.style.color=oa?'#d8f8ff':'#d8ffe0'}BFG.el.style.opacity=on?1:0;
  const bk='ban'+(MAP&&MAP.id);if(on&&t-(BFG[bk]||-1e9)>600000){BFG[bk]=t;bfgBanner()}}
 if(on&&me){const p=(t%1400)/1400;g.save();g.globalAlpha=.5*(1-p);g.strokeStyle='#a0ffb8';g.lineWidth=1.5;g.beginPath();g.ellipse(me.x,me.y,14+p*16,(14+p*16)*.4,0,0,7);g.stroke();g.restore();
  for(let i=0;i<4;i++){const q=((t/1200)+i/4)%1;g.fillStyle=`rgba(${i%2?'190,230,255':'200,255,212'},${(1-q)*.8})`;g.font='9px sans-serif';g.textAlign='center';g.fillText(i%2?'✦':'+',me.x-14+i*9,me.y-8-q*40)}}}
function bfgBanner(){const d=document.createElement('div');d.style.cssText='position:fixed;left:0;right:0;top:28%;text-align:center;z-index:30;pointer-events:none;color:#fff;text-shadow:0 0 10px #2a6a2a,0 1px 3px #000;transition:opacity .8s;opacity:0';
 const oa=!!(MAP&&MAP.oasis);d.innerHTML=oa?'<div style="font:800 22px Mitr,sans-serif;letter-spacing:1px">🌴 โอเอซิสสุริยา</div><div style="font:500 12px Mitr,sans-serif;opacity:.9;margin-top:2px">แหล่งน้ำสุดท้ายกลางทะเลทราย</div>':'<div style="font:800 22px Mitr,sans-serif;letter-spacing:1px">🦋 สวนผีเสื้อแสงจันทร์</div><div style="font:500 12px Mitr,sans-serif;opacity:.9;margin-top:2px">ที่ที่ป่านิลวันเงียบที่สุด</div>';document.body.appendChild(d);requestAnimationFrame(()=>{d.style.opacity=1});setTimeout(()=>{d.style.opacity=0},2600);setTimeout(()=>d.remove(),3600)}
/* host mob AI: keep monsters out of the garden */
function bfgPush2(m){const G=MAP&&(MAP.garden||MAP.oasis);if(!G)return;const E=G.e||BFGY;let dx=m.x-G.x,dy=(m.y-G.y)/E,d=Math.hypot(dx,dy);const R=G.r+24;if(d<R){if(d<1){dx=0;dy=1;d=1}const k=R/d;m.x=G.x+dx*k;m.y=G.y+dy*k*E}}

/* ===== v0.9.85: the garden is where Lumina knelt in mural 4 ===== */
Object.assign(IT,ITJ.garden||{});
function bfgSeen4(){if(!me||!me.sq)return false;if(sqDone())return true;let ci=-1,si=-1;for(let c=1;c<SQC.length;c++){const S=SQC[c]&&SQC[c].steps;if(!S)continue;const j=S.findIndex(s=>s.pics&&s.pics.length===4);if(j>=0){ci=c;si=j;break}}if(ci<0)return false;const q=me.sq;return q.c>ci||(q.c===ci&&q.s>si)}
const BFGL=['ที่นี่… เป็นที่แรกที่ดอกไม้บานค่ะ','ผีเสื้อพวกนี้ไม่เคยจากสวนนี้ไปไหนเลย…','ภาพที่ 4 ในวิหาร… เธอดูออกไหมคะว่าวาดจากที่ไหน'];
function bfgArchBtn(t){const G=MAP&&MAP.garden;let near=false;if(G&&me&&!me.dead){const P=bfgPts(G);near=Math.hypot(me.x-P.ax,me.y-P.ay)<80}
 if(near===!!BFG.an)return;BFG.an=near;if(!BFG.ab){const b=document.createElement('button');b.id='bfgA';b.style.cssText='position:fixed;left:50%;bottom:calc(env(safe-area-inset-bottom,0px) + 132px);transform:translateX(-50%);z-index:30;background:rgba(40,36,24,.9);border:1px solid #e8c860;color:#fff3c8;font:600 14px Mitr,sans-serif;padding:9px 16px;border-radius:14px;box-shadow:0 0 14px rgba(255,216,106,.45);display:none';b.textContent='🔍 สังเกตซุ้มหิน';b.onclick=e=>{e.stopPropagation();bfgArchUI()};document.body.appendChild(b);BFG.ab=b}BFG.ab.style.display=near?'block':'none'}
function bfgArchUI(){const seen=bfgSeen4(),got=!!(me.cn&&me.cn.fpetal);
 if(!seen){openDlg('🪨 ซุ้มหินเก่า',`<p style="line-height:1.7">ซุ้มหินเก่าแก่ มีเถาวัลย์พันรอบ บนยอดสลักรูปขนนกที่ยังเรืองแสงจาง ๆ</p><p class="note">…เหมือนเคยเห็นภาพแบบนี้ที่ไหนสักแห่ง</p>`,null,'bfga');return}
 const cv=k=>`<canvas data-mur="${k}" style="display:block;width:100%;border-radius:6px;margin:0 0 6px;opacity:0;transition:opacity .9s;box-shadow:0 2px 6px rgba(60,30,10,.35)"></canvas>`,box=(h,i)=>`<div style="background:rgba(255,248,225,.75);border-radius:9px;padding:8px 10px;margin:5px 0;color:#4a3410;font-size:14px;line-height:1.5">${h}</div>`;
 openDlg('🪨 ซุ้มหินเก่า',`<div style="background:linear-gradient(#e8d6a8,#cdb27a);border-radius:12px;padding:10px;border:2px solid #9a7a3a">${box(cv('m4')+'ภาพที่ 4 · นางยืนอยู่ที่สุดขอบฟ้า มือแตะพื้น ดอกไม้ผุดขึ้นรอบตัว')}${box('ขนนกที่สลักบนซุ้มหิน… เหมือนพระอาทิตย์ในภาพ ดอกไม้รอบตัวก็ชนิดเดียวกัน<br><b>ที่นี่คือที่ที่นางแตะพื้นเป็นครั้งแรก</b>')}${got?box(cv('m6')+'ภาพที่ 6 · ดอกแรก'):''}</div>${got?'<p class="note" style="margin-top:6px">ผีเสื้อทองยังเกาะอยู่บนรอยสลักขนนก</p>':'<button id="bfgP" class="btn" style="width:100%;margin-top:8px;padding:11px">🦋 ยื่นมือให้ผีเสื้อทอง</button>'}`,null,'bfga');
 requestAnimationFrame(()=>{murPaint($('#dB'));const b=$('#bfgP');if(b)b.onclick=e=>{e.stopPropagation();bfgPetal()}})}
function bfgPetal(){if(!me||(me.cn&&me.cn.fpetal)||!bfgSeen4())return;me.cn=me.cn||{};me.cn.fpetal=1;addItem('fpetal',1);try{save(true)}catch(e){}try{sfx('equip',.7)}catch(e){}
 openDlg('🦋 ผีเสื้อทอง',`<div style="background:linear-gradient(#e8d6a8,#cdb27a);border-radius:12px;padding:10px;border:2px solid #9a7a3a"><div style="background:rgba(255,248,225,.75);border-radius:9px;padding:8px 10px;color:#4a3410;font-size:14px;line-height:1.5"><canvas data-mur="m6" style="display:block;width:100%;border-radius:6px;margin:0 0 6px;opacity:0;transition:opacity .9s"></canvas>ภาพที่ 6 · ดอกแรก</div></div><p style="line-height:1.7;margin-top:8px">ผีเสื้อทองเกาะบนปลายนิ้ว แล้วทิ้ง <b>กลีบดอกแรก</b> ไว้ในมือ ก่อนบินกลับไปเกาะรอยสลักขนนกตามเดิม</p>`,null,'bfga');requestAnimationFrame(()=>murPaint($('#dB')))}
