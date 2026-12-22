/* ===== v0.9.932 อสนีกาฬ (storm hunter) + ผู้พิทักษ์ทองคำ (golden guardians) — owner "ทำเลย, ทำสัตว์สายฟ้าพร้อมเลย".
   Hunter (wishlist #2): Lv50+, outside safe places; every 10 min while (300 own kills in 1 h OR any equipped item +9) a 1-in-8 roll → 10 s warning (blue edge, ⚡ over head)
   → 3:00 hunt. Local-only mob id AHID (-777, m.ah): skipped by host AI / net sync / adopt; hits route to ahHit; follows across maps (respawns 3 s after warp).
   Pounce: 0.5 s wind-up (red telegraph) → 0.3 s leap → 22% max HP (non-lethal). Bitten at ≤25% HP = caught: buffs cleared, SP 0, shock −20% move 5 min. 2 h cooldown.
   Escape: town zone / tower / arena / peak, or survive 3:00. Kill: เขี้ยวอสนี + ACH ผู้ปราบพายุ. me.ah {cd,gd,k,e,c}.
   Guardian: when a bite leaves HP <20%, 30% chance, once per day: one of 3 golden guardians (A ป้อมสุริยัน / B อัศวินปีกทอง / C ผู้พิทักษ์ดาวรุ่ง, spear + shield
   "สามแสงในวงพิทักษ์") stands between: hunter frozen 6 s, player immune 6 s (hurtMe wrapper) + run +40% 8 s. Never attacks. Vanishes after 6 s or when you run >520 px;
   leaves scorch + ขนนกทอง (walk over to take). Journal lines ⚡/🛡️. Art: mockups/thunder_hunter_v2_draft.js, gold_armor_v2, shield_emblem_v1. ===== */
const ahBeastDraw=(c,X,Y,sc,seed,opt)=>{opt=opt||{};let S=seed||7;const R=()=>(S=(S*16807)%2147483647)/2147483647;
function bolt(k,x1,y1,x2,y2,d,w,col){if(d<=0||Math.hypot(x2-x1,y2-y1)<5){k.strokeStyle=col;k.lineWidth=w;k.beginPath();k.moveTo(x1,y1);k.lineTo(x2,y2);k.stroke();return}const L=Math.hypot(x2-x1,y2-y1),mx=(x1+x2)/2+(R()-.5)*L*.38,my=(y1+y2)/2+(R()-.5)*L*.38;bolt(k,x1,y1,mx,my,d-1,w,col);bolt(k,mx,my,x2,y2,d-1,w,col);if(R()<.2&&d>2)bolt(k,mx,my,mx+(R()-.5)*40,my+(R()-.5)*40,d-2,w*.6,col)}
function gb(k,x1,y1,x2,y2,d,s){s=s||1;k.save();k.shadowColor='#6fd0ff';k.shadowBlur=14*s;const q=S;bolt(k,x1,y1,x2,y2,d,3.4*s,'rgba(80,170,255,.5)');S=q;bolt(k,x1,y1,x2,y2,d,1.3*s,'#f4fcff');k.restore()}
const W=560,H=320,ox=280,oy=290; // local canvas: ground at oy, centre ox
const sil=document.createElement('canvas');sil.width=W;sil.height=H;const k=sil.getContext('2d');k.translate(ox,oy);k.fillStyle='#000';
const P=(pts)=>{k.beginPath();k.moveTo(pts[0],pts[1]);for(let i=2;i<pts.length;i+=6)k.bezierCurveTo(pts[i],pts[i+1],pts[i+2],pts[i+3],pts[i+4],pts[i+5]);k.closePath();k.fill()};
const limb=(pts,ws)=>{const L=[],Rr=[];for(let i=0;i<pts.length;i++){const p=pts[i],q=pts[Math.min(i+1,pts.length-1)],o=pts[Math.max(i-1,0)];let dx=q[0]-o[0],dy=q[1]-o[1];const l=Math.hypot(dx,dy)||1;dx/=l;dy/=l;L.push([p[0]-dy*ws[i],p[1]+dx*ws[i]]);Rr.push([p[0]+dy*ws[i],p[1]-dx*ws[i]])}
 k.beginPath();k.moveTo(L[0][0],L[0][1]);for(let i=1;i<L.length;i++){const m=[(L[i-1][0]+L[i][0])/2,(L[i-1][1]+L[i][1])/2];k.quadraticCurveTo(L[i-1][0],L[i-1][1],m[0],m[1])}k.lineTo(L[L.length-1][0],L[L.length-1][1]);for(let i=Rr.length-1;i>=0;i--)k.lineTo(Rr[i][0],Rr[i][1]);k.closePath();k.fill();pts.forEach((p,i)=>{k.beginPath();k.arc(p[0],p[1],ws[i],0,7);k.fill()})};
// tail: thick, whipping up, spiked
limb([[110,-112],[140,-120],[165,-140],[180,-165],[186,-188],[182,-205]],[16,13,10,8,6,4]);
// far legs
limb([[-60,-92],[-64,-56],[-72,-26],[-76,-6]],[17,12,8,8]);
limb([[78,-104],[96,-74],[86,-40],[104,-10],[100,-4]],[22,15,9,7,7]);
// torso: deep chest, tight waist, heavy haunch
k.beginPath();k.moveTo(-128,-118);k.bezierCurveTo(-112,-150,-74,-162,-44,-146);k.bezierCurveTo(-14,-132,22,-126,52,-134);k.bezierCurveTo(86,-144,124,-136,130,-108);k.bezierCurveTo(134,-84,116,-66,92,-66);k.bezierCurveTo(66,-66,42,-82,18,-82);k.bezierCurveTo(-16,-80,-52,-50,-86,-44);k.bezierCurveTo(-112,-40,-134,-70,-136,-92);k.closePath();k.fill();
// neck + head (raised, snarling)
k.beginPath();k.moveTo(-118,-140);k.bezierCurveTo(-140,-152,-168,-146,-186,-132);k.bezierCurveTo(-200,-124,-214,-120,-226,-112);k.lineTo(-230,-104);k.bezierCurveTo(-218,-102,-204,-100,-190,-102);k.bezierCurveTo(-176,-102,-166,-100,-160,-96);k.bezierCurveTo(-166,-90,-180,-86,-198,-80);k.lineTo(-214,-74);k.lineTo(-206,-68);k.bezierCurveTo(-186,-68,-160,-70,-140,-74);k.bezierCurveTo(-120,-78,-108,-96,-104,-112);k.closePath();k.fill();
// near front leg: reaching forward, big paw
limb([[-92,-104],[-112,-70],[-134,-42],[-152,-18],[-168,-4],[-182,-2]],[26,19,13,10,9,7]);
// near hind leg: huge thigh, sharp hock
limb([[70,-108],[92,-82],[104,-56],[84,-32],[94,-10],[86,-2],[72,-2]],[34,26,15,10,8,7,6]);
// horns: long, curved back
k.lineCap='round';limb([[-168,-140],[-160,-160],[-140,-176],[-110,-184],[-84,-182]],[8,7,5,3.5,1.5]);limb([[-150,-138],[-136,-152],[-114,-160],[-92,-160]],[7,6,4,1.5]);
// spine blades (bigger at shoulder)
for(let i=0;i<12;i++){const t=i/11,bx=-110+i*21,by=-150+Math.sin(t*Math.PI)*6+(t>.5?(t-.5)*30:0),hh=(46-t*28)*(i%2?0.75:1);k.beginPath();k.moveTo(bx-10,by+10);k.quadraticCurveTo(bx-2,by-hh*.5,bx+9,by-hh);k.quadraticCurveTo(bx+5,by-hh*.4,bx+12,by+10);k.fill()}
// tail spikes
for(let i=0;i<5;i++){const p=[[140,-120],[160,-136],[174,-156],[182,-176],[184,-196]][i];k.beginPath();k.moveTo(p[0]-6,p[1]+4);k.lineTo(p[0]+14,p[1]-6);k.lineTo(p[0]+4,p[1]+6);k.fill()}
// --- compose onto target ---
const tint=(col)=>{const o=document.createElement('canvas');o.width=W;o.height=H;const q=o.getContext('2d');q.drawImage(sil,0,0);q.globalCompositeOperation='source-in';q.fillStyle=col;q.fillRect(0,0,W,H);return o};
c.save();c.translate(X,Y);c.scale(sc,sc);c.translate(-ox,-oy);
// ground shadow + scorch
c.fillStyle='rgba(0,0,0,.6)';c.beginPath();c.ellipse(ox-20,oy+2,170,16,0,0,7);c.fill();
const au=c.createRadialGradient(ox-30,oy-90,20,ox-30,oy-90,230);au.addColorStop(0,'rgba(70,160,255,.42)');au.addColorStop(.6,'rgba(70,160,255,.12)');au.addColorStop(1,'rgba(70,160,255,0)');c.fillStyle=au;c.beginPath();c.arc(ox-30,oy-90,230,0,7);c.fill();
// outer glow
c.save();c.shadowColor='rgba(90,190,255,.9)';c.shadowBlur=22;c.drawImage(tint('#06070c'),0,0);c.restore();
// rim light top-left
c.drawImage(tint('#9ad8ff'),-2.2,-2.6);
// body
const body=tint('#07080d');c.drawImage(body,0,0);
// subtle form shading: muscle highlights
c.save();c.globalCompositeOperation='source-atop';c.translate(ox,oy);
const hl=(x,y,rx,ry,a)=>{const g=c.createRadialGradient(x-rx*.3,y-ry*.4,1,x,y,Math.max(rx,ry));g.addColorStop(0,'rgba(60,80,120,.55)');g.addColorStop(1,'rgba(60,80,120,0)');c.fillStyle=g;c.beginPath();c.ellipse(x,y,rx,ry,a,0,7);c.fill()};
hl(-84,-128,44,26,-.3);hl(86,-110,36,32,.2);hl(-170,-120,26,12,-.2);hl(-120,-70,18,26,.6);hl(96,-50,10,22,0);hl(-30,-110,40,16,0)
c.strokeStyle='rgba(70,95,140,.55)';c.lineWidth=1.4;[[-110,-136,-84,-110,-100,-82],[52,-124,84,-96,70,-74],[-64,-140,-44,-118,-56,-90],[100,-62,104,-44,90,-26],[-140,-56,-156,-34,-162,-18]].forEach(([a,b,cx,cy,d,e])=>{c.beginPath();c.moveTo(a,b);c.quadraticCurveTo(cx,cy,d,e);c.stroke()});
// far limbs darker
c.restore();
c.restore();
// details in local coords
c.save();c.translate(X,Y);c.scale(sc,sc);
// glowing fissures across body
c.save();c.shadowColor='#6fd0ff';c.shadowBlur=10;c.strokeStyle='rgba(170,230,255,.9)';c.lineWidth=1.3;
[[-76,-148,8],[-36,-136,7],[6,-126,6],[50,-130,7],[90,-136,6],[-110,-92,6],[86,-90,5],[-150,-40,4]].forEach(([x,y,n])=>{c.beginPath();c.moveTo(x,y);let px=x,py=y;for(let i=0;i<Math.min(n,4);i++){px+=(R()-.2)*8;py+=2+R()*4;c.lineTo(px,py)}c.stroke()});c.restore();
// mouth glow + fangs
c.save();const mg=c.createRadialGradient(-196,-92,1,-196,-92,26);mg.addColorStop(0,'rgba(220,245,255,.95)');mg.addColorStop(.4,'rgba(110,200,255,.6)');mg.addColorStop(1,'rgba(110,200,255,0)');c.fillStyle=mg;c.beginPath();c.ellipse(-196,-92,26,11,-.15,0,7);c.fill();
c.fillStyle='#eefaff';c.shadowColor='#bfe8ff';c.shadowBlur=6;for(let i=0;i<6;i++){const x=-224+i*10,yu=-103+i*.6,yl=-80+i*-1.4;c.beginPath();c.moveTo(x,yu);c.lineTo(x+3.5,yu+8+(i<2?4:0));c.lineTo(x+7,yu);c.fill();c.beginPath();c.moveTo(x+2,yl);c.lineTo(x+5.5,yl-8-(i<2?4:0));c.lineTo(x+9,yl);c.fill()}
// big fangs
c.restore();
// breath arcs
if(opt.breath!==false){gb(c,-224,-94,-270,-104,4,.9);gb(c,-222,-90,-264,-76,3,.7)}
// eyes: three slit eyes
c.save();c.shadowColor='#bff0ff';c.shadowBlur=14;c.fillStyle='#f2fdff';[[-196,-122,9],[-180,-128,7],[-166,-132,5]].forEach(([x,y,l])=>{c.beginPath();c.moveTo(x-l,y+1);c.quadraticCurveTo(x,y-3,x+l,y-1);c.quadraticCurveTo(x,y+2.5,x-l,y+1);c.fill()});c.restore();
// claws
c.save();c.shadowColor='#9ee4ff';c.shadowBlur=8;c.fillStyle='#d8f4ff';[[-188,2],[-180,3],[-172,3],[78,2],[70,2],[62,2]].forEach(([x,y])=>{c.beginPath();c.moveTo(x,y-4);c.quadraticCurveTo(x-9,y-2,x-11,y+5);c.quadraticCurveTo(x-6,y+1,x+2,y);c.fill()});c.restore();
// horn arcs + spine lightning
gb(c,-84,-182,-92,-160,3,.8);gb(c,-110,-184,-70,-200,3,.7);for(let i=0;i<8;i++){const bx=-104+i*24;gb(c,bx,-180-(i%2)*8,bx+(R()-.5)*26,-214-R()*26,3,.8)}
// tail blade
c.save();c.translate(182,-206);c.rotate(-1.4);c.fillStyle='#e8f8ff';c.shadowColor='#6fd0ff';c.shadowBlur=18;c.beginPath();c.moveTo(0,0);c.lineTo(34,-8);c.lineTo(12,6);c.lineTo(40,14);c.lineTo(4,10);c.closePath();c.fill();c.restore();
gb(c,160,-140,196,-176,4,.9);
// ground: sparks + cracks under paws
c.strokeStyle='rgba(150,220,255,.55)';c.lineWidth=1.2;[[-180,4],[80,4]].forEach(([x,y])=>{for(let i=0;i<4;i++){c.beginPath();c.moveTo(x,y);c.lineTo(x+(R()-.5)*50,y+R()*10);c.stroke()}});
for(let i=0;i<6;i++){const gx=-200+R()*320;gb(c,gx,0,gx+(R()-.5)*30,-16-R()*18,2,.7)}
c.restore();};
function ahGuardBake(k,S){const cv=document.createElement('canvas');cv.width=Math.ceil(150*S);cv.height=Math.ceil(270*S);const g=cv.getContext('2d');

const OL='#2a1c0c';
function rr(x,y,w,h,r){g.beginPath();g.moveTo(x+r,y);g.arcTo(x+w,y,x+w,y+h,r);g.arcTo(x+w,y+h,x,y+h,r);g.arcTo(x,y+h,x,y,r);g.arcTo(x,y,x+w,y,r);g.closePath()}
function sh(f,s,w){g.fillStyle=f;g.fill();g.strokeStyle=s||OL;g.lineWidth=w||2.2;g.stroke()}
function gold(x0,y0,x1,y1){const q=g.createLinearGradient(x0,y0,x1,y1);q.addColorStop(0,'#fffbe0');q.addColorStop(.22,'#ffe066');q.addColorStop(.55,'#e9a91d');q.addColorStop(.8,'#b87410');q.addColorStop(1,'#6e4206');return q}
function gold2(cx,cy,r){const q=g.createRadialGradient(cx-r*.35,cy-r*.4,r*.05,cx,cy,r);q.addColorStop(0,'#fffde8');q.addColorStop(.3,'#ffd84a');q.addColorStop(.75,'#d48f12');q.addColorStop(1,'#7a4a08');return q}
function blk(x0,y0,x1,y1){const q=g.createLinearGradient(x0,y0,x1,y1);q.addColorStop(0,'#4a4656');q.addColorStop(.5,'#22202a');q.addColorStop(1,'#0e0d12');return q}
function wht(x0,y0,x1,y1){const q=g.createLinearGradient(x0,y0,x1,y1);q.addColorStop(0,'#ffffff');q.addColorStop(.6,'#ece6da');q.addColorStop(1,'#b9b0a0');return q}
function hl(pts,a){g.strokeStyle='rgba(255,255,240,'+(a||.85)+')';g.lineWidth=1.6;g.beginPath();g.moveTo(pts[0],pts[1]);for(let i=2;i<pts.length;i+=2)g.lineTo(pts[i],pts[i+1]);g.stroke()}
function star(x,y,r,col){g.save();g.translate(x,y);g.beginPath();for(let i=0;i<8;i++){const a=i*Math.PI/4,R=i%2?r*.28:r;g.lineTo(Math.cos(a)*R,Math.sin(a)*R)}g.closePath();g.fillStyle=col||'#fff';g.shadowColor='#ffe680';g.shadowBlur=10;g.fill();g.restore()}
function face(){g.beginPath();g.ellipse(0,-98,22,19,0,0,7);sh('#ffe3cf','#6b4a3a');
 g.fillStyle='#2b2230';g.beginPath();g.ellipse(-8,-96,3.6,5,0,0,7);g.fill();g.beginPath();g.ellipse(8,-96,3.6,5,0,0,7);g.fill();
 g.fillStyle='#fff';g.beginPath();g.arc(-7,-98,1.3,0,7);g.fill();g.beginPath();g.arc(9,-98,1.3,0,7);g.fill();
 g.fillStyle='rgba(255,140,140,.45)';g.beginPath();g.ellipse(-14,-89,4,2.4,0,0,7);g.fill();g.beginPath();g.ellipse(14,-89,4,2.4,0,0,7);g.fill();
 g.strokeStyle='#8a5040';g.lineWidth=1.6;g.beginPath();g.arc(0,-88,3,.3,2.8);g.stroke()}
// ---------- shared body ----------
function legs(){for(const s of[-1,1]){g.save();g.scale(s,1);
  g.beginPath();rr(4,-36,15,22,5);sh(blk(4,-36,19,-14));                                    // thigh black
  g.beginPath();g.moveTo(3,-26);g.lineTo(21,-26);g.lineTo(22,-6);g.lineTo(2,-6);g.closePath();sh(gold(3,-26,22,-6)); // greave
  g.beginPath();g.ellipse(12,-26,9,6,0,0,7);sh(wht(4,-32,20,-20));                            // white knee
  g.beginPath();g.ellipse(12,-26,4.5,3,0,0,7);sh(gold2(12,-26,5));
  g.beginPath();g.moveTo(0,-7);g.lineTo(24,-7);g.quadraticCurveTo(30,-3,27,2);g.lineTo(-1,2);g.closePath();sh(blk(0,-7,24,2)); // sabaton
  g.beginPath();g.moveTo(2,-7);g.lineTo(22,-7);g.lineTo(20,-2);g.lineTo(4,-2);g.closePath();sh(gold(2,-7,22,-2),OL,1.6);
  hl([6,-22,7,-9]);g.restore()}}
function torso(em){g.beginPath();rr(-24,-74,48,42,10);sh(blk(-24,-74,24,-32));
 g.beginPath();g.moveTo(-26,-72);g.quadraticCurveTo(0,-80,26,-72);g.lineTo(23,-46);g.quadraticCurveTo(0,-36,-23,-46);g.closePath();sh(gold(-26,-80,26,-40),OL,2.6); // breastplate
 g.strokeStyle='rgba(110,66,6,.8)';g.lineWidth=1.6;g.beginPath();g.moveTo(0,-77);g.lineTo(0,-41);g.stroke();            // ridge
 hl([-20,-70,-8,-73]);hl([-21,-66,-19,-50],.6);
 g.beginPath();rr(-25,-44,50,9,3);sh(blk(0,-44,0,-35));                                                                   // belt
 g.beginPath();rr(-7,-45,14,11,3);sh(gold(-7,-45,7,-34));
 em&&em()}
function faulds(n){for(let i=0;i<n;i++){const x=-25+i*50/n;g.beginPath();g.moveTo(x,-36);g.lineTo(x+50/n,-36);g.lineTo(x+50/n-2,-22);g.quadraticCurveTo(x+25/n,-18,x+2,-22);g.closePath();sh(gold(x,-36,x+50/n,-20));
  g.strokeStyle='#f6f1e6';g.lineWidth=2;g.beginPath();g.moveTo(x+3,-23);g.quadraticCurveTo(x+25/n,-19.5,x+50/n-3,-23);g.stroke()}}
function arms(){for(const s of[-1,1]){g.save();g.scale(s,1);
  g.beginPath();rr(24,-66,13,24,5);sh(blk(24,-66,37,-42));
  g.beginPath();g.moveTo(22,-50);g.lineTo(40,-50);g.lineTo(42,-34);g.lineTo(22,-34);g.closePath();sh(gold(22,-50,42,-34)); // vambrace
  g.beginPath();rr(22,-36,20,5,2);sh(wht(22,-36,42,-31),OL,1.5);
  g.beginPath();g.ellipse(32,-26,9,8,0,0,7);sh(gold2(32,-27,9));                                                              // fist
  hl([26,-47,27,-38]);g.restore()}}

function plate(){g.beginPath();g.moveTo(-23,-112);g.quadraticCurveTo(0,-120,23,-112);g.lineTo(23,-90);g.quadraticCurveTo(20,-74,0,-70);g.quadraticCurveTo(-20,-74,-23,-90);g.closePath();sh(gold(-23,-120,23,-70),OL,2.4);g.strokeStyle='rgba(110,66,6,.8)';g.lineWidth=1.5;g.beginPath();g.moveTo(0,-118);g.lineTo(0,-71);g.stroke()}
function eyes(y,w,col){g.save();g.shadowColor=col;g.shadowBlur=12;g.fillStyle=col;for(const s of[-1,1]){g.beginPath();g.ellipse(s*9,y,w,2,0,0,7);g.fill()}g.restore()}
function visA(){plate();g.beginPath();rr(-20,-104,40,9,4);sh(blk(0,-104,0,-95),'#000');eyes(-99.5,5,'#fff3b0');
 for(let i=-2;i<=2;i++){g.beginPath();rr(i*6-1.5,-90,3,11,1.5);sh(blk(0,-90,0,-79),'#000',1)}
 g.strokeStyle='#f6f1e6';g.lineWidth=2.2;g.beginPath();g.moveTo(-21,-92);g.quadraticCurveTo(0,-96,21,-92);g.stroke();hl([-18,-110,-8,-113])}
function visB(){plate();g.beginPath();g.moveTo(-20,-104);g.lineTo(20,-104);g.lineTo(20,-97);g.lineTo(4,-97);g.lineTo(4,-78);g.lineTo(-4,-78);g.lineTo(-4,-97);g.lineTo(-20,-97);g.closePath();sh(blk(0,-104,0,-78),'#000');eyes(-100.5,6,'#ffffff');
 g.beginPath();g.moveTo(-23,-112);g.quadraticCurveTo(0,-120,23,-112);g.lineTo(22,-107);g.quadraticCurveTo(0,-114,-22,-107);g.closePath();sh(wht(0,-120,0,-107),OL,1.4);hl([-18,-94,-10,-80],.6)}
function visC(){g.beginPath();g.moveTo(-23,-114);g.lineTo(23,-114);g.lineTo(23,-92);g.lineTo(10,-74);g.lineTo(-10,-74);g.lineTo(-23,-92);g.closePath();sh(gold(-23,-114,23,-74),OL,2.4);
 g.beginPath();g.moveTo(-20,-106);g.lineTo(0,-96);g.lineTo(20,-106);g.lineTo(20,-100);g.lineTo(0,-89);g.lineTo(-20,-100);g.closePath();sh(blk(0,-106,0,-89),'#000');
 g.save();g.shadowColor='#9fe8ff';g.shadowBlur=14;star(-10,-99,4.5,'#e8fbff');star(10,-99,4.5,'#e8fbff');g.restore();
 g.strokeStyle='#f6f1e6';g.lineWidth=2.2;g.beginPath();g.moveTo(-18,-90);g.lineTo(-9,-77);g.lineTo(9,-77);g.lineTo(18,-90);g.stroke();hl([-20,-112,-6,-112])}
// ---------- A: ป้อมสุริยัน ----------
function A(){
 // white cape
 g.beginPath();g.moveTo(-26,-72);g.quadraticCurveTo(-46,-30,-40,4);g.lineTo(40,4);g.quadraticCurveTo(46,-30,26,-72);g.closePath();sh(wht(-40,-70,40,4),'#5a5040');
 g.beginPath();g.moveTo(-38,-4);g.lineTo(38,-4);g.lineTo(40,4);g.lineTo(-40,4);g.closePath();sh(gold(0,-4,0,4),OL,1.4);
 legs();faulds(4);arms();
 torso(()=>{ // sun disc
  g.beginPath();g.arc(0,-60,9,0,7);sh(blk(0,-69,0,-51));for(let i=0;i<12;i++){const a=i*Math.PI/6;g.beginPath();g.moveTo(Math.cos(a)*5,-60+Math.sin(a)*5);g.lineTo(Math.cos(a)*9.5,-60+Math.sin(a)*9.5);g.strokeStyle='#ffd84a';g.lineWidth=2;g.stroke()}
  g.beginPath();g.arc(0,-60,4,0,7);sh(gold2(0,-60,5),OL,1.2)});
 // huge round pauldrons, 3 layers
 for(const s of[-1,1]){g.save();g.scale(s,1);
  for(let k=2;k>=0;k--){g.beginPath();g.ellipse(32-k*2,-66+k*7,22-k*3,14-k*2,-.25,Math.PI*.95,Math.PI*2.1);g.closePath();sh(k===1?wht(20,-60,50,-50):gold(16,-80,52,-52))}
  g.beginPath();g.ellipse(34,-70,6,4,-.25,0,7);sh(blk(30,-74,40,-66));g.beginPath();g.arc(34,-70,2.2,0,7);g.fillStyle='#ffe066';g.fill();
  hl([20,-76,36,-80]);g.restore()}
 // helmet
 face();
 g.beginPath();g.moveTo(-30,-92);g.quadraticCurveTo(-34,-134,0,-138);g.quadraticCurveTo(34,-134,30,-92);g.lineTo(22,-90);g.quadraticCurveTo(22,-114,0,-116);g.quadraticCurveTo(-22,-114,-22,-90);g.closePath();sh(gold(-30,-138,30,-90),OL,2.6);
 g.beginPath();g.moveTo(-30,-92);g.lineTo(-22,-90);g.lineTo(-22,-76);g.lineTo(-32,-80);g.closePath();sh(gold(-32,-92,-22,-76));
 g.beginPath();g.moveTo(30,-92);g.lineTo(22,-90);g.lineTo(22,-76);g.lineTo(32,-80);g.closePath();sh(gold(22,-92,32,-76));
 g.beginPath();g.moveTo(-23,-112);g.quadraticCurveTo(0,-122,23,-112);g.lineTo(22,-106);g.quadraticCurveTo(0,-115,-22,-106);g.closePath();sh(blk(0,-122,0,-106));
 // sun crest
 for(let i=-3;i<=3;i++){const a=-Math.PI/2+i*.28;g.beginPath();g.moveTo(Math.cos(a-.08)*30,-128+Math.sin(a-.08)*14);g.lineTo(Math.cos(a)*(i%2?44:54),-128+Math.sin(a)*(i%2?30:40));g.lineTo(Math.cos(a+.08)*30,-128+Math.sin(a+.08)*14);g.closePath();sh(i%2?wht(0,-170,0,-130):gold(0,-175,0,-130),OL,1.8)}
 g.beginPath();g.arc(0,-134,7,0,7);sh(gold2(0,-135,7));
 hl([-22,-128,-8,-135]);visA()}
// ---------- B: อัศวินปีกทอง ----------
function B(){
 // black split cape
 for(const s of[-1,1]){g.save();g.scale(s,1);g.beginPath();g.moveTo(4,-72);g.quadraticCurveTo(38,-40,36,6);g.lineTo(6,0);g.closePath();sh(blk(4,-72,36,6),'#000');g.strokeStyle='#ffd84a';g.lineWidth=2;g.beginPath();g.moveTo(36,6);g.lineTo(6,0);g.stroke();g.restore()}
 legs();
 // long white tabard
 g.beginPath();g.moveTo(-12,-36);g.lineTo(12,-36);g.lineTo(10,-10);g.lineTo(0,-4);g.lineTo(-10,-10);g.closePath();sh(wht(-12,-36,12,-4));g.strokeStyle='#e0a21c';g.lineWidth=2;g.beginPath();g.moveTo(-9,-12);g.lineTo(0,-6);g.lineTo(9,-12);g.stroke();
 faulds(2);arms();
 torso(()=>{ // feather emblem
  g.beginPath();g.moveTo(0,-70);g.quadraticCurveTo(9,-60,0,-48);g.quadraticCurveTo(-9,-60,0,-70);sh(wht(0,-70,0,-48),OL,1.6);g.strokeStyle='#c98a12';g.lineWidth=1.2;g.beginPath();g.moveTo(0,-68);g.lineTo(0,-50);g.stroke()});
 // feather-layer pauldrons
 for(const s of[-1,1]){g.save();g.scale(s,1);
  for(let k=0;k<4;k++){g.beginPath();g.moveTo(18,-74+k*2);g.quadraticCurveTo(40+k*3,-84+k*9,50+k*2,-60+k*8);g.quadraticCurveTo(36,-60+k*6,20,-60+k*4);g.closePath();sh(k===3?wht(20,-60,50,-40):gold(18,-84,50,-50),OL,1.8)}
  hl([22,-74,40,-80]);g.restore()}
 face();
 // helmet with side wings
 for(const s of[-1,1]){g.save();g.scale(s,1);for(let k=0;k<3;k++){g.beginPath();g.moveTo(26,-112+k*6);g.quadraticCurveTo(52+k*4,-140+k*10,58-k*4,-150+k*16);g.quadraticCurveTo(44,-124+k*8,26,-100+k*5);g.closePath();sh(k===1?wht(30,-150,50,-110):gold(26,-150,58,-100),OL,1.8)}g.restore()}
 g.beginPath();g.moveTo(-28,-90);g.quadraticCurveTo(-30,-132,0,-136);g.quadraticCurveTo(30,-132,28,-90);g.lineTo(21,-90);g.quadraticCurveTo(21,-112,0,-114);g.quadraticCurveTo(-21,-112,-21,-90);g.closePath();sh(gold(-28,-136,28,-90),OL,2.6);
 g.beginPath();g.moveTo(-4,-136);g.lineTo(4,-136);g.lineTo(3,-112);g.lineTo(-3,-112);g.closePath();sh(blk(0,-136,0,-112));
 g.beginPath();g.moveTo(-22,-104);g.lineTo(22,-104);g.lineTo(20,-100);g.lineTo(-20,-100);g.closePath();sh('#f6f1e6',OL,1.2);
 hl([-20,-126,-6,-132]);visB()}
// ---------- C: ผู้พิทักษ์ดาวรุ่ง (faceted) ----------
function C(){
 g.beginPath();g.moveTo(-24,-72);g.lineTo(-44,0);g.lineTo(0,-8);g.lineTo(44,0);g.lineTo(24,-72);g.closePath();sh(blk(-40,-70,40,0),'#000');
 g.fillStyle='rgba(255,255,255,.8)';for(const[x,y]of[[-30,-30],[-20,-14],[28,-24],[16,-46],[-10,-20]])star(x,y,2.6);
 legs();faulds(5);arms();
 torso(()=>{ // star gem
  g.beginPath();g.moveTo(0,-72);g.lineTo(8,-60);g.lineTo(0,-48);g.lineTo(-8,-60);g.closePath();sh(wht(-8,-72,8,-48));g.beginPath();g.moveTo(0,-67);g.lineTo(4,-60);g.lineTo(0,-53);g.lineTo(-4,-60);g.closePath();sh(blk(0,-67,0,-53),OL,1.2)});
 // angular pauldrons
 for(const s of[-1,1]){g.save();g.scale(s,1);
  g.beginPath();g.moveTo(16,-76);g.lineTo(46,-84);g.lineTo(54,-62);g.lineTo(38,-50);g.lineTo(18,-56);g.closePath();sh(gold(16,-84,54,-50),OL,2.4);
  g.beginPath();g.moveTo(24,-72);g.lineTo(44,-78);g.lineTo(48,-64);g.lineTo(28,-62);g.closePath();sh(blk(24,-78,48,-62),OL,1.4);
  g.beginPath();g.moveTo(38,-50);g.lineTo(54,-62);g.lineTo(56,-54);g.lineTo(40,-44);g.closePath();sh(wht(38,-62,56,-44),OL,1.4);
  g.beginPath();g.moveTo(46,-84);g.lineTo(52,-96);g.lineTo(54,-82);g.closePath();sh(gold(46,-96,54,-82),OL,1.4);
  hl([20,-74,44,-82]);g.restore()}
 face();
 // angular helm + horn-like star points
 g.beginPath();g.moveTo(-30,-90);g.lineTo(-30,-120);g.lineTo(-14,-138);g.lineTo(14,-138);g.lineTo(30,-120);g.lineTo(30,-90);g.lineTo(22,-90);g.lineTo(22,-112);g.lineTo(0,-118);g.lineTo(-22,-112);g.lineTo(-22,-90);g.closePath();sh(gold(-30,-138,30,-90),OL,2.6);
 g.beginPath();g.moveTo(-14,-138);g.lineTo(0,-130);g.lineTo(14,-138);g.lineTo(0,-120);g.closePath();sh(blk(0,-138,0,-120),OL,1.4);
 for(const s of[-1,1]){g.save();g.scale(s,1);g.beginPath();g.moveTo(28,-122);g.lineTo(52,-118);g.lineTo(30,-110);g.closePath();sh(gold(28,-124,52,-110));g.beginPath();g.moveTo(29,-110);g.lineTo(46,-104);g.lineTo(30,-100);g.closePath();sh(wht(29,-110,46,-100),OL,1.6);g.restore()}
 star(0,-150,10,'#fff6c0');
 hl([-26,-118,-14,-134]);visC()}


function shieldBase(){g.beginPath();g.moveTo(-30,-46);g.quadraticCurveTo(0,-56,30,-46);g.lineTo(30,6);g.quadraticCurveTo(26,36,0,52);g.quadraticCurveTo(-26,36,-30,6);g.closePath();sh(gold(-30,-56,30,52),OL,1.4);
 g.beginPath();g.moveTo(-23,-38);g.quadraticCurveTo(0,-46,23,-38);g.lineTo(23,4);g.quadraticCurveTo(20,28,0,42);g.quadraticCurveTo(-20,28,-23,4);g.closePath();sh(wht(-23,-46,23,42),OL,.8);hl([-24,-41,-6,-47],.9)}
function glowAt(x,y,r,c){const q=g.createRadialGradient(x,y,0,x,y,r);q.addColorStop(0,c);q.addColorStop(1,'rgba(255,230,140,0)');g.fillStyle=q;g.beginPath();g.arc(x,y,r,0,7);g.fill()}
// 3 three lights (the gods) inside a guarding ring, two spears crossed below
function em3(){for(const s of[-1,1]){g.save();g.translate(0,-8);g.rotate(s*.62);g.beginPath();rr(-1.2,-34,2.4,64,1);sh(blk(0,0,0,30),'#000',.4);g.beginPath();g.moveTo(0,-43);g.quadraticCurveTo(3.5,-38,2.5,-33);g.lineTo(-2.5,-33);g.quadraticCurveTo(-3.5,-38,0,-43);g.closePath();sh(gold(0,-43,0,-33),OL,.5);g.beginPath();rr(-3,26,6,4,1.5);sh(gold(0,26,0,30),OL,.4);g.restore()}
 g.beginPath();g.arc(0,-8,15,0,7);sh(blk(0,-23,0,7),OL,.8);g.beginPath();g.arc(0,-8,12.5,0,7);g.strokeStyle='#ffd84a';g.lineWidth=1.6;g.stroke();
 for(const[x,y,r]of[[0,-14,4],[-5.5,-4,3.2],[5.5,-4,3.2]]){g.save();g.shadowColor='#fff2a0';g.shadowBlur=8;g.beginPath();g.arc(x,y,r,0,7);g.fillStyle='#fffbe0';g.fill();g.restore()}
 g.beginPath();g.moveTo(-17,-8);g.lineTo(-22,-8);g.moveTo(17,-8);g.lineTo(22,-8);g.strokeStyle='#e0a21c';g.lineWidth=2;g.stroke()}

function spear(){g.save();g.translate(40,0);g.rotate(.08);
 g.beginPath();rr(-3,-176,6,184,3);sh(blk(-3,0,3,0),'#000',1.6);
 for(const y of[-150,-60,0]){g.beginPath();rr(-4.5,y-5,9,10,3);sh(gold(-4,y-5,4,y+5),OL,1.4)}
 g.beginPath();g.moveTo(-14,-176);g.quadraticCurveTo(0,-184,14,-176);g.lineTo(8,-170);g.lineTo(-8,-170);g.closePath();sh(gold(-14,-184,14,-170));
 g.save();g.shadowColor='#fff2a0';g.shadowBlur=14;g.beginPath();g.moveTo(0,-232);g.quadraticCurveTo(11,-206,8,-180);g.lineTo(-8,-180);g.quadraticCurveTo(-11,-206,0,-232);sh(wht(-8,-232,8,-180),OL,2);g.restore();
 g.strokeStyle='#e0a21c';g.lineWidth=1.6;g.beginPath();g.moveTo(0,-226);g.lineTo(0,-182);g.stroke();
 g.strokeStyle='#f6f1e6';g.lineWidth=3;g.beginPath();g.moveTo(0,-168);g.quadraticCurveTo(-14,-150,-10,-128);g.stroke();
 g.restore();g.beginPath();g.ellipse(36,-26,9,8,0,0,7);sh(gold2(36,-27,9))}

g.translate(75*S,255*S);g.scale(S,S);[A,B,C][k]();spear();g.save();g.translate(-2,-46);shieldBase();em3();g.restore();return cv}

/* ---------- state ---------- */
Object.assign(IT,ITJ.asani);JIC.ah='⚡';JIC.gd='🛡️';
const AHT=MT.length;MT.push({n:'อสนีกาฬ',lv:60,hp:100000,atk:0,exp:0,jx:0,sp:150,ag:0,d:'ahunt',r:42,h:110,el:'a',sz:'l',rc:'brute',dr:[],minion:1,ahu:1});
const AHID=-777,AHDUR=180000,AHCD=7200000,AHSAY=['ไป!','ยังไม่ถึงเวลาของเจ้า','ข้าจะรับไว้เอง','วิ่ง! อย่าหันกลับมา'];
const AH={s:0,t:0,end:0,m:null,mapId:'',lost:0,hp:0,mhp:0,kt:[],chk:0,g:null,fe:null,gf:0,ef:0,fr:[],gc:[null,null,null]};
ACH.push(['asani','ผู้ปราบพายุ','ล้มอสนีกาฬได้สำเร็จ',p=>[Math.min((p.ah&&p.ah.k)|0,1),1]]);
const ahMe=()=>{if(!me.ah||typeof me.ah!=='object')me.ah={};return me.ah};
const ahSafe=()=>!MAP||MAP.tower||MAP.arena||MAP.peak||MAP.endless||inTown(me.x,me.y);
function ahKill(T){if(!T||T.boss||T.wb||T.ahu)return;const t=now();AH.kt.push(t);while(AH.kt.length&&AH.kt[0]<t-3600000)AH.kt.shift();if(AH.kt.length>400)AH.kt.splice(0,AH.kt.length-400)}
function ahElig(){if(!me||me.dead||me.lv<50||me.gi||ahSafe())return false;if(Date.now()<(ahMe().cd||0))return false;
 const kills=AH.kt.filter(x=>x>now()-3600000).length>=300,ref=eqItems(me).some(x=>(x.r|0)>=9);return kills||ref}
function ahHP(){const L=me.lv,a=MT.filter(T=>T&&!T.boss&&!T.mini&&!T.minion&&!T.wb&&!T.un&&!T.xm&&T.d!=='pvp'&&T.hp>0&&Math.abs(T.lv-L)<=8).map(T=>T.hp).sort((x,y)=>x-y);
 const med=a.length?a[a.length>>1]:Math.max(2000,L*120);return Math.max(60000,Math.round(med*30))}

/* ---------- flow ---------- */
function ahWarn(){if(AH.s)return;AH.s=1;AH.t=now()+10000;sfx('zap');bBanner('⚡ มีบางอย่างจ้องมองคุณอยู่…','ฟ้าคำราม · อีก 10 วินาที','#9fd8ff');ahEdge(1);sys('⚡ ฟ้าคำรามอยู่ไกลๆ… มีบางอย่างกำลังตามกลิ่นคุณ')}
function ahStart(){AH.s=2;AH.end=now()+AHDUR;const lv=Math.min(160,me.lv+5);AH.mhp=AH.hp=ahHP();AH.hl=new Map();Object.assign(MT[AHT],{lv,hp:AH.mhp});ahMe().cd=Date.now()+AHCD;ahSpawn();
 bBanner('⚡ อสนีกาฬ ออกล่า!','หนีเข้าเมือง · รอดให้ครบ 3 นาที · หรือล้มมัน','#9fd8ff');sfx('mvp');shake=Math.max(shake,8);ahEdge(2)}
function ahSpawn(){const a=R()*6.283;let x=cl(me.x+Math.cos(a)*620,80,WS-80),y=cl(me.y+Math.sin(a)*620,80,WS-80);
 const m={id:AHID,t:AHT,b:-2,x,y,rx:x,ry:y,hp:AH.hp,sx:x,sy:y,dx:x,dy:y,wt:0,tg:'',f:x<me.x?1:-1,ph:0,fl:0,cd:0,atkA:0,ah:1,pz:0,cd2:now()+2500,fz:0};
 mobs.set(AHID,m);AH.m=m;AH.mapId=MAP.id;AH.lost=0;for(let i=0;i<4;i++)ahBolt(x+(R()-.5)*80,y,0)}
function ahEnd(why){const m=AH.m;if(mobs.get(AHID))mobs.delete(AHID);if(me&&me.at===AHID)me.at=0;AH.m=null;AH.s=0;AH.lost=0;ahEdge(0);ahHudSet(null);AH.chk=now()+600000;const A=ahMe();
 if(why==='safe'){A.e=(A.e|0)+1;bBanner('หนีพ้นแล้ว','อสนีกาฬคำรามแล้วหายไปในพายุ','#cfe8ff');jrAdd('ah','หนีพ้นอสนีกาฬ','มันหยุดตามที่ขอบเขตปลอดภัย… แต่ยังได้ยินเสียงฟ้าร้อง')}
 else if(why==='time'){A.e=(A.e|0)+1;bBanner('รอดแล้ว!','อสนีกาฬเลิกล่า แล้วหายไปกับสายฟ้า','#cfe8ff');jrAdd('ah','รอดจากอสนีกาฬครบ 3 นาที','มันจ้องอยู่ครู่หนึ่ง ก่อนจะหายไปกับสายฟ้า',1);if(m)for(let i=0;i<3;i++)ahBolt(m.x+(R()-.5)*60,m.y,0)}
 else if(why==='caught'){A.c=(A.c|0)+1;bBanner('ถูกจับได้…','บัฟหายหมด · SP เหลือ 0 · ช็อกไฟฟ้า 5 นาที','#ff9a9a');jrAdd('ah','ถูกอสนีกาฬจับได้','ตัวยังชาอยู่เลย… ครั้งหน้าต้องหนีให้พ้น')}
 save()}
function ahWin(m){const A=ahMe();AH.w=[(AH.w?AH.w[0]:Date.now()%1e9)+1,...[...(AH.hl||[])].filter(e=>e[1]>=AH.mhp*.02).map(e=>e[0]).slice(0,12)];AH.wT=now();try{gsPush('asani')}catch(e){}A.k=(A.k|0)+1;mobs.delete(AHID);if(me.at===AHID)me.at=0;AH.m=null;AH.s=0;ahEdge(0);ahHudSet(null);AH.chk=now()+600000;
 addItem('ah_fang');setTimeout(()=>{try{jyAsani()}catch(e){}},2600);for(let i=0;i<6;i++)ahBolt(m.x+(R()-.5)*120,m.y+(R()-.5)*40,i*80);for(let i=0;i<30;i++)addFx('pt',m.x,m.y-60,(R()-.5)*300,-R()*260,900+R()*400,{c:['#ffffff','#9fd8ff','#cfe8ff'][i%3]});
 bBanner('⚡ ล้มอสนีกาฬได้!','ได้รับ เขี้ยวอสนี · ฉายา ผู้ปราบพายุ','#ffe066');sfx('mvp');shake=Math.max(shake,10);sys(`⚡ ${me.n} ล้มอสนีกาฬได้!`);
 jrAdd('ah','ล้มอสนีกาฬได้!',AH.w.length>1?'ล้มมันได้ เพราะมีคนยืนอยู่ข้างๆ':'นักล่าแห่งพายุล้มลงต่อหน้าฉัน… มือยังสั่นอยู่เลย',1);netTick(true);try{achCheck()}catch(e){}save()}
function ahCaught(){me.buffs={};me.sp=0;me.ahShk=now()+300000;me.hp=Math.max(1,me.hp);ahEnd('caught')}

/* ---------- party help (v0.9.937) ----------
   The hunted player owns the hunter. Presence: ah [x,y,hp,mhp,facing,pz,frozen,tx,ty,lv] while it hunts, ahw [seq,…6-char ids] for 8 s after a win.
   Others in the same map get a copy (m.ah=2, m.own=peer, own negative id); their hits go out as aq [seq, owner6, dmg] and the owner applies them (same damage check as normal hits).
   Lobby presence ah:1 tells party members in other maps. Helpers who did ≥2% of its HP get 5,000 z, a fang (50%) and me.ah.h+1. */
let ahq=[],ahs=0,AHN=0;const ahrOut=()=>AH.s===2&&AH.m&&AH.mapId===(MAP&&MAP.id)?(m=>[m.x|0,m.y|0,Math.max(0,Math.ceil(m.hp)),AH.mhp|0,m.pz?(m.tx2<m.x?-1:1):(me.x>m.x?1:-1),m.pz|0,m.fz>now()?1:0,m.tx2|0,m.ty2|0,MT[AHT].lv|0])(AH.m):0;
const ahwOut=()=>AH.w&&now()-AH.wT<8000?AH.w:0;
function ahRemote(peer,o,pr){const e=pr.ah,ok=Array.isArray(e)&&+e[3]>0&&!pr.dead&&!(MAP&&MAP.arena)&&!susOf(o);let m=o.ahId?mobs.get(o.ahId):null;
 if(!ok){if(o.ahId){mobs.delete(o.ahId);if(me&&me.at===o.ahId)me.at=0;o.ahId=0}return}
 const x=cl(+e[0]||0,0,WS),y=cl(+e[1]||0,0,WS);if(!m){o.ahId=-(1000+(++AHN));m={id:o.ahId,t:AHT,b:-2,x,y,rx:x,ry:y,sx:x,sy:y,dx:x,dy:y,wt:0,tg:'',f:1,ph:0,fl:0,cd:0,atkA:0,ah:2,own:peer,pt:0,seen:now()};mobs.set(o.ahId,m);if(me&&!me.dead){toast(`⚡ อสนีกาฬกำลังล่า ${clip(pr.n,14)} · ช่วยกันตีมัน!`);sfx('zap')}}
 const hp=cl(+e[2]||0,1,1e9);if(m.hp!=null&&hp<m.hp-1)m.fl=now();m.hp=hp;m.mhp=cl(+e[3]||1,1,1e9);m.x=x;m.y=y;m.rf=e[4]<0?-1:1;const z=cl(e[5]|0,0,2);if(z===1&&m.pz!==1)m.pt=now()+500;m.pz=z;m.fz=e[6]?now()+400:0;m.tx2=+e[7]||x;m.ty2=+e[8]||y;m.lv=cl(e[9]|0,1,200);if(AH.s!==2)MT[AHT].lv=m.lv}
function ahRemTick(dt){for(const m of mobs.values())if(m.ah===2){const o=others.get(m.own);if(!o||o.ahId!==m.id||now()-(o.lu||0)>5000){if(o)o.ahId=0;mobs.delete(m.id);if(me.at===m.id)me.at=0;continue}const k=1-Math.exp(-dt*11);m.sn=null;m.rx+=(m.x-m.rx)*k;m.ry+=(m.y-m.ry)*k}}
function ahIngest(peer,o,pr){const p6=peer.slice(0,6),s=o.s;ahRemote(peer,o,pr);
 if(Array.isArray(pr.aq)){const l=s.aq||0;if(AH.s===2&&AH.m&&!susOf(o)){const hc=hitCap(pr);for(const h of pr.aq)if(Array.isArray(h)&&h[0]>l&&h[1]===my6()&&AH.m)ahHit(AH.m,dmgChk(o,h[2],hc),p6)}s.aq=Math.max(l,mx(pr.aq))}
 if(Array.isArray(pr.ahw)&&+pr.ahw[0]>(s.ahw||0)){s.ahw=+pr.ahw[0];if(pr.ahw.slice(1,20).includes(my6()))ahHelped(pr)}}
function ahHelped(pr){if(!me)return;const A=ahMe();A.h=(A.h|0)+1;me.z+=5000;const f=R()<.5;if(f)addItem('ah_fang');renderBar();bBanner('⚡ ช่วยล้มอสนีกาฬได้!',`+5,000 z${f?' · เขี้ยวอสนี':''} · ${clip(pr.n,14)} รอดเพราะคุณ`,'#ffe066');sfx('mvp');jrAdd('ah',`ช่วย ${clip(pr.n,14)} ล้มอสนีกาฬ`,'ไม่มีใครต้องหนีพายุคนเดียว',1);save()}
/* ---------- hits ---------- */
function ahHit(m,dmg,by){if(m.ah===2){dmg=cl(+dmg|0,0,99999);const w=others.get(m.own);if(!(dmg>0)||!w)return;Q(ahq,[++ahs,String(m.own).slice(0,6),dmg],30);m.fl=now();m.hp=Math.max(1,m.hp-dmg);return}
 if(by&&AH.hl&&AH.s===2)AH.hl.set(by,(AH.hl.get(by)||0)+Math.min(m.hp,cl(+dmg|0,0,99999)));
dmg=cl(+dmg|0,0,99999);if(!(dmg>0)||AH.s!==2)return;m.hp-=dmg;m.fl=now();AH.hp=m.hp;if(m.hp<=0)ahWin(m)}
function ahBite(m){if(!me||me.dead)return;if(me.ahInv>now()){num(me.x,me.y-50,'🛡','#ffe08a',.9);return}if(me.gm&&me.god){num(me.x,me.y-50,'0','#ffb0b0',.8);return}
 const D=der(me);if(me.hp<=D.mhp*.25){ahCaught();return}
 const d=Math.round(D.mhp*.22);me.hp=Math.max(1,me.hp-d);me.sit=false;num(me.x,me.y-58,'⚡ '+d,'#9fd8ff',1.3);sfx('hurt');shake=Math.max(shake,9);ahBolt(me.x,me.y,0);
 if(me.hp<D.mhp*.2)ahGuardTry(m)}
function ahGuardTry(m){const A=ahMe(),dk=new Date().toDateString();if(A.gd===dk&&!AH.gf)return;if(!(AH.gf||R()<.3))return;A.gd=dk;AH.gf=0;
 const t=now(),dx=m.x-me.x,dy=m.y-me.y,d=Math.hypot(dx,dy)||1,gx=me.x+dx/d*Math.min(d*.6,90),gy=me.y+dy/d*Math.min(d*.6,90)+8;
 AH.g={x:gx,y:gy,t0:t,until:t+6000,k:(R()*3)|0,say:AHSAY[(R()*AHSAY.length)|0],out:0};
 m.fz=t+6000;m.pz=0;m.x=gx+dx/d*130;m.y=gy+dy/d*60;m.cd2=t+7500;
 me.ahInv=t+6000;me.ahSpd=t+8000;AH.fe={x:gx,y:gy+4,map:MAP.id,until:t+180000};
 ahBolt(gx,gy,0);sfx('zap');sfx('buff');shake=Math.max(shake,7);toast('🛡 ใครบางคนรับสายฟ้าแทนคุณ… หนีไป!');
 jrAdd('gd','มีใครบางคนยืนรับสายฟ้าแทนฉัน','พอหันกลับไปก็ไม่เห็นแล้ว… เหลือแค่ขนนกสีทอง',1);save()}

/* ---------- tick ---------- */
function ahTick(dt){if(!me||!MAP)return;const t=now();ahRemTick(dt);
 if(AH.fe&&t>AH.fe.until)AH.fe=null;
 if(AH.fe&&AH.fe.map===MAP.id&&!me.dead&&dist(me.x,me.y,AH.fe.x,AH.fe.y)<46&&!(AH.g&&!AH.g.out)){addItem('ah_feather');toast('✨ ได้รับ ขนนกทอง');sfx('pick');AH.fe=null;save()}
 if(AH.g){const G=AH.g;if(!G.out&&(t>G.until||dist(me.x,me.y,G.x,G.y)>520)){G.out=t;for(let i=0;i<16;i++)addFx('pt',G.x,G.y-50,(R()-.5)*160,-R()*200,700+R()*300,{c:['#fff6c0','#ffd84a','#ffffff'][i%3]})}if(G.out&&t>G.out+600)AH.g=null}
 if(AH.s===0){if(t>AH.chk){AH.chk=t+600000;if(ahElig()&&R()<1/8)ahWarn()}return}
 if(me.dead){ahEnd('dead');return}
 if(AH.s===1){if(t>=AH.t){if(ahSafe()){AH.s=0;ahEdge(0);AH.chk=t+600000;return}ahStart()}return}
 if(ahSafe()){ahEnd('safe');return}
 if(t>=AH.end){ahEnd('time');return}
 const m=mobs.get(AHID);if(!m||AH.mapId!==MAP.id){if(m)mobs.delete(AHID);AH.m=null;if(!AH.lost)AH.lost=t+3000;else if(t>=AH.lost){ahSpawn();toast('⚡ อสนีกาฬตามมาแล้ว!');sfx('zap')}ahHudSet(t);return}
 AH.m=m;ahAI(m,dt,t);ahHudSet(t)}
function ahAI(m,dt,t){AH.hp=m.hp;m.sn=null;if(m.fz>t)return;const dx=me.x-m.x,dy=me.y-m.y,d=Math.hypot(dx,dy)||1;
 if(m.pz===1){if(t>=m.pt){m.pz=2;m.pt=t+300;m.px0=m.x;m.py0=m.y;sfx('swing')}return}
 if(m.pz===2){const k=Math.min(1,1-(m.pt-t)/300);m.x=m.px0+(m.tx2-m.px0)*k;m.y=m.py0+(m.ty2-m.py0)*k;if(k>=1){m.pz=0;m.cd2=t+3200;addFx('pt',m.x,m.y,0,0,1,{c:'#fff'});for(let i=0;i<10;i++)addFx('pt',m.x,m.y-10,(R()-.5)*260,-R()*120,500+R()*200,{c:i%2?'#9fd8ff':'#ffffff'});shake=Math.max(shake,5);if(dist(me.x,me.y,m.x,m.y)<72)ahBite(m)}return}
 if(me.dead)return;
 if(d<270&&t>m.cd2){m.pz=1;m.pt=t+500;m.tx2=cl(me.x+dx/d*55,40,WS-40);m.ty2=cl(me.y+dy/d*55,40,WS-40);m.f=dx<0?-1:1;return}
 const sp=(d>900?280:152)*dt,mv=Math.min(sp,Math.max(0,d-46));m.x=cl(m.x+dx/d*mv,40,WS-40);m.y=cl(m.y+dy/d*mv,40,WS-40)}

/* ---------- hud ---------- */
let ahEdgeEl=null,ahHudEl=null;
function ahEdge(k){if(!ahEdgeEl){ahEdgeEl=document.createElement('div');ahEdgeEl.id='ahEdge';ahEdgeEl.style.cssText='position:fixed;inset:0;pointer-events:none;z-index:40;transition:opacity .6s;opacity:0;box-shadow:inset 0 0 70px 18px rgba(80,170,255,.75);animation:ahPulse 1.2s ease-in-out infinite';document.body.appendChild(ahEdgeEl);const st=document.createElement('style');st.textContent='@keyframes ahPulse{0%,100%{filter:brightness(1)}50%{filter:brightness(1.6)}}';document.head.appendChild(st)}ahEdgeEl.style.opacity=k===1?'1':k===2?'.45':'0'}
function ahHudSet(t){if(!ahHudEl){ahHudEl=document.createElement('div');ahHudEl.id='ahHud';ahHudEl.style.cssText='position:fixed;left:50%;bottom:calc(env(safe-area-inset-bottom,0px) + 132px);transform:translateX(-50%);z-index:41;pointer-events:none;background:rgba(10,16,36,.78);border:1.5px solid #6fb8ff;border-radius:12px;padding:5px 12px 7px;color:#e8f6ff;font:700 13px sans-serif;text-align:center;min-width:170px;box-shadow:0 0 14px rgba(80,170,255,.5)';document.body.appendChild(ahHudEl)}
 if(t==null||AH.s!==2){ahHudEl.hidden=true;return}ahHudEl.hidden=false;const left=Math.max(0,AH.end-t)/1000|0,m=AH.m,d=m?dist(me.x,me.y,m.x,m.y):900,k=cl(1-d/900,0,1),col=k>.7?'#ff6a6a':k>.4?'#ffd84a':'#7fd0ff';
 const h=`⚡ อสนีกาฬ ${(left/60)|0}:${String(left%60).padStart(2,'0')}${me.ahInv>t?' · 🛡':''}<div style="height:6px;border-radius:4px;background:#22304a;margin-top:4px;overflow:hidden"><div style="height:100%;width:${(k*100)|0}%;background:${col}"></div></div>`;if(ahHudEl._h!==h){ahHudEl._h=h;ahHudEl.innerHTML=h}}

/* ---------- art ---------- */
function ahBolt(x,y,delay){AH.fr.push({x,y,t0:now()+(delay||0),s:(R()*1e6)|0})}
function ahJag(c,x0,y0,x1,y1,s,w){let S=s||1;const r=()=>(S=(S*16807)%2147483647)/2147483647;c.save();c.lineJoin='round';c.shadowColor='#8fd0ff';c.shadowBlur=16;c.strokeStyle='rgba(120,200,255,.55)';c.lineWidth=w*2.6;const P=[[x0,y0]];for(let i=1;i<8;i++){const k=i/8;P.push([x0+(x1-x0)*k+(r()-.5)*36,y0+(y1-y0)*k+(r()-.5)*10])}P.push([x1,y1]);c.beginPath();P.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));c.stroke();c.strokeStyle='#fff';c.lineWidth=w;c.stroke();c.restore()}
function ahFrame(i,t){let f=AH.gc[3+i];if(f)return f;if(AH.bk===t)return null;AH.bk=t;const K=1,cv=document.createElement('canvas');cv.width=620*K;cv.height=380*K;const c=cv.getContext('2d');ahBeastDraw(c,330*K,350*K,K,7+i*131,{breath:i%2===0});AH.gc[3+i]=cv;return cv}
function ahDraw(m,t){const fi=((t/110)|0)%4,cv=ahFrame(fi,t)||AH.gc.slice(3).find(Boolean);const fz=m.fz>t,W=0.5;
 if(m.pz===1){const k=1-(m.pt-t)/500;g.save();g.globalAlpha=.35+.4*k;g.strokeStyle='#ff7070';g.lineWidth=3;g.setLineDash([8,6]);g.beginPath();g.moveTo(m.rx,m.ry);g.lineTo(m.tx2,m.ty2);g.stroke();g.setLineDash([]);g.fillStyle='rgba(255,90,90,.25)';g.beginPath();g.ellipse(m.tx2,m.ty2,72*k,30*k,0,0,7);g.fill();g.restore()}
 g.save();g.translate(m.rx,m.ry);const f=m.ah===2?m.rf||1:m.pz?(m.tx2<m.rx?-1:1):(me&&me.x>m.rx?1:-1);
 g.fillStyle='rgba(0,0,0,.35)';g.beginPath();g.ellipse(0,4,100,13,0,0,7);g.fill();
 if(m.pz===1){g.scale(1.04,.9)}else if(m.pz===2){g.translate(0,-26);g.rotate(f>0?.12:-.12)}
 if(fz){g.globalAlpha=.75}
 if(f>0)g.scale(-1,1);if(t-m.fl<120)g.translate((R()-.5)*5,0);
 if(cv)g.drawImage(cv,-330*W-(-20*W),-350*W,620*W,380*W);else{g.fillStyle='#0a0c14';g.beginPath();g.ellipse(0,-50,90,40,0,0,7);g.fill()}
 g.restore();
 const bw=110,hp=cl(m.hp/((m.ah===2?m.mhp:AH.mhp)||1),0,1);g.fillStyle='rgba(10,14,30,.8)';g.fillRect(m.rx-bw/2,m.ry-142,bw,8);g.fillStyle='#7fd0ff';g.fillRect(m.rx-bw/2+1,m.ry-141,(bw-2)*hp,6);
 g.font='bold 13px sans-serif';g.textAlign='center';g.fillStyle='#cfe8ff';g.strokeStyle='rgba(0,0,0,.7)';g.lineWidth=3;const nm=`⚡ อสนีกาฬ Lv${m.ah===2?m.lv:MT[AHT].lv}`;g.strokeText(nm,m.rx,m.ry-148);g.fillText(nm,m.rx,m.ry-148);
 if(fz){g.save();g.globalAlpha=.5+.3*Math.sin(t/90);g.fillStyle='#cfe8ff';g.font='bold 22px sans-serif';g.fillText('⚡',m.rx+(R()-.5)*30,m.ry-90);g.restore()}}
function ahGuardImg(k){let c=AH.gc[k];if(!c){c=AH.gc[k]=ahGuardBake(k,1.2)}return c}
function ahOver(t){
 if(AH.fe&&AH.fe.map===MAP.id){const F=AH.fe;g.save();const sc=g.createRadialGradient(F.x,F.y,2,F.x,F.y,52);sc.addColorStop(0,'rgba(30,20,10,.5)');sc.addColorStop(1,'rgba(30,20,10,0)');g.fillStyle=sc;g.beginPath();g.ellipse(F.x,F.y,60,20,0,0,7);g.fill();
  if(!(AH.g&&!AH.g.out)){g.translate(F.x+6,F.y-6+Math.sin(t/400)*2);g.rotate(-.5);g.shadowColor='#ffe066';g.shadowBlur=14+6*Math.sin(t/250);g.beginPath();g.moveTo(0,-13);g.quadraticCurveTo(6,-3,0,12);g.quadraticCurveTo(-6,-3,0,-13);const q=g.createLinearGradient(0,-13,0,12);q.addColorStop(0,'#fffbe0');q.addColorStop(.5,'#ffd84a');q.addColorStop(1,'#b87410');g.fillStyle=q;g.fill();g.strokeStyle='#6e4206';g.lineWidth=1;g.stroke()}g.restore()}
 if(AH.g){const G=AH.g,img=ahGuardImg(G.k),a=G.out?Math.max(0,1-(t-G.out)/600):Math.min(1,(t-G.t0)/250),S=0.74/1.2;
  g.save();g.globalAlpha=a;const gl=g.createRadialGradient(G.x,G.y-60,6,G.x,G.y-60,120);gl.addColorStop(0,'rgba(255,220,120,.45)');gl.addColorStop(1,'rgba(255,220,120,0)');g.fillStyle=gl;g.beginPath();g.arc(G.x,G.y-60,120,0,7);g.fill();
  g.fillStyle='rgba(0,0,0,.3)';g.beginPath();g.ellipse(G.x,G.y+3,30,7,0,0,7);g.fill();
  g.drawImage(img,G.x-75*1.2*S,G.y-255*1.2*S,img.width*S,img.height*S);
  if(t-G.t0<2600&&!G.out){g.font='bold 15px sans-serif';const w=g.measureText(G.say).width+20,bx=G.x,by=G.y-150;g.fillStyle='rgba(255,252,236,.96)';g.strokeStyle='#c9952a';g.lineWidth=1.5;g.beginPath();g.roundRect?g.roundRect(bx-w/2,by-24,w,28,10):g.rect(bx-w/2,by-24,w,28);g.fill();g.stroke();g.fillStyle='#3a2a10';g.textAlign='center';g.fillText(G.say,bx,by-5)}
  if(!G.out&&(t/180|0)%3===0)for(let i=0;i<2;i++){const sx=G.x+(R()-.5)*70,sy=G.y-30-R()*90;g.fillStyle='#fff6c0';g.fillRect(sx,sy,2,2)}
  g.restore()}
 for(let i=AH.fr.length-1;i>=0;i--){const B=AH.fr[i],k=(t-B.t0)/420;if(k<0)continue;if(k>1){AH.fr.splice(i,1);continue}g.save();g.globalAlpha=1-k;ahJag(g,B.x+(B.s%40-20),B.y-420,B.x,B.y-6,B.s,3);g.fillStyle='rgba(220,240,255,.6)';g.beginPath();g.ellipse(B.x,B.y,40*(1-k*.5),12,0,0,7);g.fill();g.restore()}
 if(AH.s===1&&me&&!me.dead&&(t/250|0)%2===0){g.save();g.font='bold 26px sans-serif';g.textAlign='center';g.shadowColor='#8fd0ff';g.shadowBlur=12;g.fillStyle='#e8f8ff';g.fillText('⚡',me.x,me.y-104);g.restore()}}

/* ---------- hooks ---------- */
{const _h=hurtMe;hurtMe=function(d,T,m,cr){if(me&&me.ahInv>now()){num(me.x,me.y-50,'🛡','#ffe08a',.9);return}return _h(d,T,m,cr)}}
{const _d=drawMob;drawMob=function(m,t,b){if(m&&m.ah){try{ahDraw(m,t)}catch(e){}return}return _d(m,t,b)}}
window.__ahGo=()=>{if(me){AH.chk=0;ahWarn()}};
