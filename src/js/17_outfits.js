/* ===== v0.9.30 Templar line: class looks (sw → tp เทมพลาร์ → lu ผู้พิทักษ์ลูมินา) · Lumina crescent-and-star emblem ===== */
function lmMoon(x,y,r,c1,c2,t,gl){const k=r/10;g.save();g.translate(x,y);g.scale(k,k);if(gl&&GFX>0)cGlow(0,0,18,'255,220,120',gl*(.6+.4*Math.sin(t/260)));
 const cx=3.6,cy=-3.2,ri=8.2,d=Math.hypot(cx,cy),A=(100-ri*ri+d*d)/(2*d),h=Math.sqrt(100-A*A),ux=cx/d,uy=cy/d,px=A*ux,py=A*uy,I1=[px-h*uy,py+h*ux],I2=[px+h*uy,py-h*ux],a1=Math.atan2(I1[1],I1[0]),a2=Math.atan2(I2[1],I2[0]);
 g.beginPath();g.arc(0,0,10,a1,a2+(a2<a1?Math.PI*2:0));g.arc(cx,cy,ri,Math.atan2(I2[1]-cy,I2[0]-cx),Math.atan2(I1[1]-cy,I1[0]-cx),true);g.closePath();
 const gr=g.createLinearGradient(-10,-10,10,10);gr.addColorStop(0,c1);gr.addColorStop(1,c2);g.fillStyle=gr;g.fill();g.lineWidth=1.4;g.strokeStyle='#2a1d1a';g.stroke();
 g.beginPath();for(let i=0;i<8;i++){const a=i*Math.PI/4-Math.PI/2,L=i%2?1.7:5.8;g.lineTo(3.2+Math.cos(a)*L,-2.6+Math.sin(a)*L)}g.closePath();g.fillStyle='#fff8d8';g.fill();g.lineWidth=1;g.stroke();g.restore()}
const JIR={wz:'#7a6af0',wl:'#a06aff',ht:'#2aa08a',rg:'#e0a020',pr:'#c0709a',ab:'#ffb03a',as:'#a04ae0',gx:'#c04aff',ro:'#c0306a',sc:'#e0407a',bs:'#d0702a',mt:'#ff8a2a',nv:'#4a7ab0',sw:'#3a78d8',mg:'#8a5ae0',ar:'#3a9a5a',ac:'#d8902a',th:'#c04a7a',mc:'#a8682a'};const CLK={};const skOf=(o,c)=>o.skn&&SKN[o.skn]||(o.skn==='job0'?null:CLK[c])||null;
function clkHat(t){const o=SKO;hatGlowOn(o.hrf|0,t);drawHead(o.hv,t);glowOff();hatSparks(o.hrf|0,t)}
CLK.tp={get full(){return !(SKO&&SKO.hv)},n:'เทมพลาร์',p:{b:'#8a929e',b2:'#4a525e',tr:'#c8343a',lg:'#5a626e',bt:'#6a5040',sl:'#8a929e',robe:0},
 back(t){const w=Math.sin(t/450)*1.4;g.beginPath();g.moveTo(-7,-33);g.quadraticCurveTo(-17+w,-16,-19+w,0);g.lineTo(-4,-3);g.closePath();cF('#f2eee4',-19,-33,-4,0);g.strokeStyle='#b8ae98';g.lineWidth=1;g.stroke()},
 torso(t){/* mail + white tabard with red cross */g.beginPath();g.moveTo(-8.5,-33);g.quadraticCurveTo(0,-35,8.5,-33);g.lineTo(9,-12);g.lineTo(-9,-12);g.closePath();cF('#9aa2ae',-9,-35,9,-12);
  g.fillStyle='rgba(40,46,56,.35)';for(let y=-31;y<-13;y+=2.4)for(let x=-7;x<8;x+=2.4)el(x+(y%4.8?1.2:0),y,.7,.5);
  g.beginPath();g.moveTo(-6.5,-33);g.lineTo(6.5,-33);g.lineTo(7.5,-3);g.lineTo(3,-1);g.lineTo(0,-3);g.lineTo(-3,-1);g.lineTo(-7.5,-3);g.closePath();cF('#f6f2e8',-7,-33,7,-1);
  lmMoon(-2,-23.5,5.2,'#ffe48a','#c8962a',t,.25);g.strokeStyle='rgba(120,100,70,.35)';g.lineWidth=.6;g.beginPath();g.moveTo(-3,-12);g.lineTo(-3.4,-3);g.moveTo(3,-12);g.lineTo(3.4,-3);g.stroke();
  cP(-9,-14.5,18,2.8,1);cF('#5a3a24',-9,-15,9,-11.5);gold(-1.4,-15,2.8,3,.6);cPauld(-8,-30.5,6,4.4,'#b0b8c4');cPauld(8,-30.5,6,4.4,'#b0b8c4')},
 head(t){if(SKO&&SKO.hv){clkHat(t);return}/* flat-top great helm, cross slit */g.beginPath();g.moveTo(-11.5,-54);g.lineTo(11.5,-55);g.quadraticCurveTo(13.5,-46,12.5,-33);g.quadraticCurveTo(0,-30,-12,-33);g.quadraticCurveTo(-13,-45,-11.5,-54);g.closePath();
  const hg=g.createLinearGradient(-12,0,13,0);hg.addColorStop(0,'#6e7682');hg.addColorStop(.6,'#c8d0da');hg.addColorStop(1,'#8e96a2');g.fillStyle=hg;g.fill();g.strokeStyle=OL;g.lineWidth=1.3;g.stroke();
  g.fillStyle='#d8b44a';g.fillRect(-11.5,-55.4,23.2,2);g.fillRect(6.2,-53.5,2,20);
  g.fillStyle='#14161c';cP(1.5,-46.2,11.2,2.4,1);g.fill();g.fillRect(9.5,-43.8,1.6,6.5);g.fillStyle='rgba(20,22,28,.85)';for(let y=-40;y<-34;y+=2.2){el(3.5,y,.6,.6);el(12,y,.6,.6)}
  g.fillStyle='rgba(255,255,255,.45)';g.fillRect(-6,-52,2,16)}};
CLK.lu={get full(){return !(SKO&&SKO.hv)},n:'ผู้พิทักษ์ลูมินา',p:{b:'#e8e4d8',b2:'#a89e88',tr:'#f0c040',lg:'#c8c0ac',bt:'#d8b44a',sl:'#e8e4d8',robe:0},
 under(t){const q=.5+.5*Math.sin(t/400);g.save();g.globalAlpha=.35+.2*q;g.strokeStyle='#ffe08a';g.lineWidth=1.2;g.beginPath();g.ellipse(0,0,19,6,0,0,7);g.stroke();g.globalAlpha=.25;g.beginPath();g.ellipse(0,0,25,8,0,0,7);g.stroke();g.restore();cGlow(0,-30,30,'255,230,150',.22+.1*q)},
 back(t){const w=Math.sin(t/420)*1.8;g.beginPath();g.moveTo(-7,-34);g.quadraticCurveTo(-21+w,-17,-24+w,1);g.lineTo(-3,-4);g.closePath();cF('#1e3a7a',-24,-34,-3,1);g.strokeStyle='#e8c050';g.lineWidth=1.6;g.stroke();
  for(const s of[0,1]){g.save();g.translate(-4,-30);g.rotate(-.5-s*.35+Math.sin(t/500)*.06);g.globalAlpha=.55-s*.15;g.beginPath();g.moveTo(0,0);g.quadraticCurveTo(-10,-12,-22,-14);g.quadraticCurveTo(-14,-6,-18,0);g.quadraticCurveTo(-9,-1,0,2);g.closePath();g.fillStyle='#fff4c8';g.fill();g.restore()}g.globalAlpha=1},
 torso(t){g.beginPath();g.moveTo(-9,-34);g.quadraticCurveTo(0,-36.5,9,-34);g.lineTo(9.4,-13);g.lineTo(-9.4,-13);g.closePath();cF('#f2eee4',-9,-36,9,-13);
  g.strokeStyle='#c8a040';g.lineWidth=.8;g.beginPath();g.moveTo(-8,-22);g.quadraticCurveTo(0,-19,8,-22);g.stroke();
  lmMoon(-2,-25,5.4,'#fff4b8','#e0a830',t,.6);
  g.beginPath();g.moveTo(-6.5,-13);g.lineTo(6.5,-13);g.lineTo(7.5,-3);g.lineTo(0,-1);g.lineTo(-7.5,-3);g.closePath();cF('#1e3a7a',-7,-13,7,-1);g.strokeStyle='#e8c050';g.lineWidth=1;g.stroke();
  cP(-10,-15.6,20,3.2,1);cF('#c8a040',-10,-16,10,-12);cPauld(-9,-31.5,7,5,'#f6f2e8',1);cPauld(8,-31,8,6,'#f6f2e8',1);g.fillStyle='#e8c050';g.beginPath();g.arc(8,-32.4,1.3,0,7);g.fill()},
 head(t){if(SKO&&SKO.hv){clkHat(t);return}const q=.6+.4*Math.sin(t/300);g.save();g.globalAlpha=.75+.25*q;g.strokeStyle='#ffe08a';g.lineWidth=1.8;g.beginPath();g.ellipse(-1,-62,10,3,-.08,0,7);g.stroke();g.restore();if(GFX>0)cGlow(-1,-62,12,'255,230,140',.45*q);
  for(const[k,a]of[[1,.9],[0,.55]]){g.save();g.translate(-9,-47);g.rotate(-.35-k*.25);g.globalAlpha=a;g.beginPath();g.moveTo(0,0);g.quadraticCurveTo(-6,-9,-13,-12);g.quadraticCurveTo(-8,-6,-11,-3);g.quadraticCurveTo(-5,-3,0,3);g.closePath();cF('#f6f2e4',-13,-12,0,3);g.restore()}g.globalAlpha=1;
  g.beginPath();g.moveTo(-11.5,-53);g.quadraticCurveTo(0,-59,11.5,-54);g.quadraticCurveTo(13.5,-46,12.5,-33);g.quadraticCurveTo(0,-30,-12,-33);g.quadraticCurveTo(-13,-45,-11.5,-53);g.closePath();
  const hg=g.createLinearGradient(-12,0,13,0);hg.addColorStop(0,'#b8ae98');hg.addColorStop(.6,'#ffffff');hg.addColorStop(1,'#d8d0bc');g.fillStyle=hg;g.fill();g.strokeStyle=OL;g.lineWidth=1.3;g.stroke();
  g.strokeStyle='#e8c050';g.lineWidth=1.4;g.beginPath();g.moveTo(-10,-54);g.quadraticCurveTo(0,-58.5,11,-53.5);g.stroke();g.fillStyle='#e8c050';g.fillRect(6.2,-55.5,2,22);
  g.fillStyle='#14161c';cP(1.5,-46.2,11.2,2.6,1);g.fill();g.fillRect(9.5,-43.8,1.6,6.5);g.save();g.globalAlpha=.8+.2*q;g.fillStyle='#fff0a0';cP(4,-45.6,8,1.3,.6);g.fill();g.restore();if(GFX>0)cGlow(9,-45,7,'255,220,120',.7*q)},
 fx(t){for(let i=0;i<6;i++){const p=(t/1600+i/6)%1;g.globalAlpha=(1-p)*.85;g.fillStyle=i%2?'#fff4c8':'#ffd86a';g.beginPath();g.arc(Math.sin(i*2.3+t/800)*14,-6-p*54,1+(1-p),0,7);g.fill()}g.globalAlpha=1}};
function tpShield(c,t){if(c==='lu'){(t=>{const p=()=>{g.beginPath();g.moveTo(-8,-11);g.quadraticCurveTo(0,-13.5,8,-11);g.lineTo(8,0);g.quadraticCurveTo(7,8,0,13);g.quadraticCurveTo(-7,8,-8,0);g.closePath()};
 const gr=g.createLinearGradient(-8,-12,8,12);gr.addColorStop(0,'#ffffff');gr.addColorStop(.5,'#e8e4d8');gr.addColorStop(1,'#b8ae98');p();g.fillStyle=gr;g.fill();g.lineWidth=1.3;g.strokeStyle=OL;g.stroke();
 g.strokeStyle='#e8c050';g.lineWidth=1.4;p();g.stroke();const q=.6+.4*Math.sin(t/260);if(GFX>0)cGlow(0,-1,11,'255,220,120',.5*q);
 lmMoon(-.5,0,6.4,'#fff4b8','#e0a830',t,0)})(t);return}(t=>{const p=()=>{g.beginPath();g.moveTo(-7,-9);g.quadraticCurveTo(0,-11,7,-9);g.lineTo(7,-1);g.quadraticCurveTo(6,6,0,11);g.quadraticCurveTo(-6,6,-7,-1);g.closePath()};
 p();g.fillStyle='#f4f0e6';g.fill();g.lineWidth=1.3;g.strokeStyle=OL;g.stroke();g.save();p();g.clip();g.strokeStyle='#c8343a';g.lineWidth=3;p();g.stroke();g.restore();lmMoon(-.4,0,5,'#ffe48a','#c8962a',t,0);g.fillStyle='rgba(255,255,255,.55)';g.beginPath();g.ellipse(-3.8,-5,1,2.6,-.3,0,7);g.fill()})(t)}

/* ===== v0.9.31 Holy Moonlight set (Templar line): full-set look ===== */
SKN.lset={full:1,n:'จันทราศักดิ์สิทธิ์',p:{b:'#e8ecf4',b2:'#1a2a5a',tr:'#d8e4ff',lg:'#c8d0e0',bt:'#9aa8c8',sl:'#e8ecf4',robe:0},
 under(t){const q=.5+.5*Math.sin(t/500);g.save();g.scale(1,.34);g.rotate(t/3000);g.globalAlpha=.45+.2*q;g.strokeStyle='#bcd4ff';g.lineWidth=2;g.beginPath();g.arc(0,0,30,0,7);g.stroke();g.globalAlpha=.3;g.beginPath();g.arc(0,0,38,0,7);g.stroke();for(let i=0;i<8;i++){const a=i*Math.PI/4;g.save();g.rotate(a);g.fillStyle='#e8f0ff';g.globalAlpha=.6;g.beginPath();g.moveTo(34,0);g.lineTo(36,-2);g.lineTo(38,0);g.lineTo(36,2);g.fill();g.restore()}g.restore();g.save();g.scale(1,.34);lmMoon(0,0,13,'#e8f0ff','#8aa8e8',t,.0);g.restore();cGlow(0,-32,34,'170,200,255',.18+.08*q)},
 back(t){const w=Math.sin(t/420)*2;g.beginPath();g.moveTo(-8,-35);g.quadraticCurveTo(-24+w,-16,-27+w,3);g.lineTo(-14+w*.5,0);g.lineTo(-3,-3);g.closePath();const gr=g.createLinearGradient(0,-35,0,3);gr.addColorStop(0,'#1a2a5a');gr.addColorStop(1,'#0e1636');g.fillStyle=gr;g.fill();g.strokeStyle='#d8e4ff';g.lineWidth=1.5;g.stroke();
  for(let i=0;i<6;i++){const p=.5+.5*Math.sin(t/300+i*1.7);g.fillStyle=`rgba(230,240,255,${.4+.5*p})`;const x=-10-i*2.6+Math.sin(i*3)*3+w*.4,y=-28+i*5;g.beginPath();g.arc(x,y,.7+p*.5,0,7);g.fill()}
  for(const s of[0,1]){g.save();g.translate(-4,-31);g.rotate(-.55-s*.4+Math.sin(t/520)*.07);g.globalAlpha=.5-s*.15;g.beginPath();g.moveTo(0,0);g.quadraticCurveTo(-11,-13,-25,-15);g.quadraticCurveTo(-16,-7,-20,0);g.quadraticCurveTo(-10,-1,0,2);g.closePath();g.fillStyle='#dce8ff';g.fill();g.restore()}g.globalAlpha=1},
 torso(t){g.beginPath();g.moveTo(-9.5,-34.5);g.quadraticCurveTo(0,-37,9.5,-34.5);g.lineTo(9.8,-13);g.lineTo(-9.8,-13);g.closePath();cF('#f2f5fa',-9,-37,9,-13);
  g.beginPath();g.moveTo(-5.5,-33);g.lineTo(5.5,-33);g.lineTo(6.5,-13);g.lineTo(-6.5,-13);g.closePath();cF('#1a2a5a',-6,-33,6,-13);g.strokeStyle='#d8b44a';g.lineWidth=.9;g.stroke();
  lmMoon(-1.5,-24,5.4,'#ffffff','#a8c0f0',t,.7);
  g.beginPath();g.moveTo(-7,-13);g.lineTo(7,-13);g.lineTo(8,-1);g.lineTo(0,1);g.lineTo(-8,-1);g.closePath();cF('#1a2a5a',-8,-13,8,1);g.strokeStyle='#d8e4ff';g.lineWidth=1;g.stroke();g.fillStyle='#d8e4ff';g.beginPath();g.arc(0,-6,1.2,0,7);g.fill();
  cP(-10.5,-15.8,21,3.2,1);cF('#d8b44a',-10,-16,10,-12);g.fillStyle='#8ab0ff';g.beginPath();g.arc(-1.5,-14.2,1.6,0,7);g.fill();
  cPauld(-9,-32,8,6,'#f6f8fc',1);cPauld(-9,-28.4,6.6,4.2,'#c8d4ec');g.fillStyle='#d8b44a';g.beginPath();g.arc(-9,-33.5,1.2,0,7);g.fill();cPauld(8.5,-32,8,6,'#f6f8fc',1);g.fillStyle='#8ab0ff';g.beginPath();g.arc(8.5,-33.4,1.3,0,7);g.fill()},
 head(t){const q=.6+.4*Math.sin(t/300);
  g.beginPath();g.moveTo(-11.5,-53);g.quadraticCurveTo(0,-59,11.5,-54);g.quadraticCurveTo(13.5,-46,12.5,-33);g.quadraticCurveTo(0,-30,-12,-33);g.quadraticCurveTo(-13,-45,-11.5,-53);g.closePath();
  const hg=g.createLinearGradient(-12,0,13,0);hg.addColorStop(0,'#aab4c8');hg.addColorStop(.6,'#ffffff');hg.addColorStop(1,'#cdd6e6');g.fillStyle=hg;g.fill();g.strokeStyle=OL;g.lineWidth=1.3;g.stroke();
  /* crescent crest rising from the crown */
  g.save();g.translate(-1,-65);g.rotate(Math.PI-.08);g.beginPath();g.arc(0,0,9,.15*Math.PI,.85*Math.PI,true);g.arc(0,3.2,7.2,.9*Math.PI,.1*Math.PI,false);g.closePath();const cg=g.createLinearGradient(-9,-9,9,4);cg.addColorStop(0,'#ffffff');cg.addColorStop(.5,'#e8d080');cg.addColorStop(1,'#b8902a');g.fillStyle=cg;g.fill();g.strokeStyle=OL;g.lineWidth=1.1;g.stroke();g.restore();if(GFX>0)cGlow(-1,-63,12,'200,220,255',.35*q);
  g.save();g.translate(-1,-53.5);g.fillStyle='#8ab0ff';g.beginPath();for(let i=0;i<8;i++){const a=i*Math.PI/4-Math.PI/2,L=i%2?1:3;g.lineTo(Math.cos(a)*L,Math.sin(a)*L)}g.closePath();g.fill();g.strokeStyle=OL;g.lineWidth=.6;g.stroke();g.restore();
  g.strokeStyle='#d8b44a';g.lineWidth=1.3;g.beginPath();g.moveTo(-10,-52);g.quadraticCurveTo(0,-57,11,-52.5);g.stroke();g.fillStyle='#d8b44a';g.fillRect(6.2,-54,2,21);
  g.fillStyle='#10162a';cP(1.5,-46.2,11.2,2.6,1);g.fill();g.fillRect(9.5,-43.8,1.6,6.5);g.save();g.globalAlpha=.85+.15*q;g.fillStyle='#bfe0ff';cP(3.8,-45.6,8.4,1.3,.6);g.fill();g.restore();if(GFX>0)cGlow(9,-45,8,'150,200,255',.8*q);
  for(const[k,a]of[[1,.9],[0,.6]]){g.save();g.translate(-10,-46);g.rotate(-.3-k*.25);g.globalAlpha=a;g.beginPath();g.moveTo(0,0);g.quadraticCurveTo(-6,-9,-12,-11);g.quadraticCurveTo(-7,-5,-10,-2);g.quadraticCurveTo(-5,-2,0,3);g.closePath();cF('#f2f6ff',-12,-11,0,3);g.restore()}g.globalAlpha=1},
 fx(t){for(let i=0;i<8;i++){const p=(t/1800+i/8)%1;g.globalAlpha=(1-p)*.85;g.fillStyle=i%2?'#e8f0ff':'#9ac0ff';const x=Math.sin(i*2.3+t/900)*16,y=-6-p*60;g.beginPath();g.moveTo(x,y-2);g.lineTo(x+.6,y-.6);g.lineTo(x+2,y);g.lineTo(x+.6,y+.6);g.lineTo(x,y+2);g.lineTo(x-.6,y+.6);g.lineTo(x-2,y);g.lineTo(x-.6,y-.6);g.fill()}g.globalAlpha=1}};
function msFull(p){const S=typeof SETOF!=='undefined'&&SETOF.ms_sword;return !!S&&setCnt(p,S)>=6}
globalThis.MSL={shield:t=>{const p=()=>{g.beginPath();g.moveTo(-8.5,-12);g.quadraticCurveTo(0,-15,8.5,-12);g.lineTo(8.5,0);g.quadraticCurveTo(7.5,9,0,14);g.quadraticCurveTo(-7.5,9,-8.5,0);g.closePath()};
 const gr=g.createLinearGradient(-8,-12,8,12);gr.addColorStop(0,'#2a3e7a');gr.addColorStop(1,'#0e1636');p();g.fillStyle=gr;g.fill();g.lineWidth=1.4;g.strokeStyle=OL;g.stroke();g.strokeStyle='#e8eef8';g.lineWidth=1.8;p();g.stroke();g.strokeStyle='#d8b44a';g.lineWidth=.7;g.save();g.scale(.84,.84);p();g.stroke();g.restore();
 const q=.6+.4*Math.sin(t/260);if(GFX>0)cGlow(0,0,13,'170,200,255',.45*q);lmMoon(-.6,.5,7,'#ffffff','#a8c0f0',t,0);for(const[x,y]of[[-5,-8],[5.5,7],[6,-6]]){g.fillStyle='#e8f0ff';g.beginPath();g.arc(x,y,.6,0,7);g.fill()}},
 sword:(t)=>{/* standalone icon: crescent-guard holy sword */g.save();const q=.6+.4*Math.sin(t/260);if(GFX>0)cGlow(0,-20,20,'170,200,255',.35*q);
 g.beginPath();g.moveTo(-2.6,-4);g.lineTo(-2.2,-40);g.lineTo(0,-46);g.lineTo(2.2,-40);g.lineTo(2.6,-4);g.closePath();const bg=g.createLinearGradient(-3,0,3,0);bg.addColorStop(0,'#c8d4ec');bg.addColorStop(.5,'#ffffff');bg.addColorStop(1,'#9aa8c8');g.fillStyle=bg;g.fill();g.strokeStyle=OL;g.lineWidth=1;g.stroke();g.strokeStyle='#8ab0ff';g.lineWidth=.8;g.beginPath();g.moveTo(0,-6);g.lineTo(0,-40);g.stroke();
 g.save();g.translate(0,-2);g.rotate(Math.PI);g.beginPath();g.arc(0,0,9,.12*Math.PI,.88*Math.PI,true);g.arc(0,3.4,7,.92*Math.PI,.08*Math.PI,false);g.closePath();const cg=g.createLinearGradient(-9,-9,9,4);cg.addColorStop(0,'#fff');cg.addColorStop(.5,'#e8d080');cg.addColorStop(1,'#b8902a');g.fillStyle=cg;g.fill();g.strokeStyle=OL;g.lineWidth=1;g.stroke();g.restore();
 cP(-1.5,-1,3,9,1);cF('#1a2a5a',-1.5,-1,1.5,8);g.beginPath();g.arc(0,9.5,2,0,7);cF('#d8b44a',-2,7.5,2,11.5);g.fillStyle='#8ab0ff';g.beginPath();g.arc(0,-2.5,1.6,0,7);g.fill();g.restore()},
 head:t=>SKN.lset.head(t)};
/* ===== v0.9.35 walk cycle with knees + polished outfits for Swordsman, Mage, Archer, Acolyte ===== */
function sh2(path,dark,lite){g.save();path();g.clip();const gr=g.createLinearGradient(-12,0,12,0);gr.addColorStop(0,dark||'rgba(20,14,30,.28)');gr.addColorStop(.45,'rgba(0,0,0,0)');gr.addColorStop(.8,lite||'rgba(255,255,255,.14)');gr.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=gr;g.fillRect(-14,-40,28,40);g.restore()}
function legs2(J,o){const mv=o.mv,ph=+o.wk||0;for(const i of[0,1]){const p=ph+(i?Math.PI:0),s=mv?Math.sin(p):0,c=mv?Math.cos(p):0,a1=s*.55,a2=mv?Math.max(0,-c)*1.05+.08:0,hx=i?2.6:-3.4,hy=-12*Math.cos(.55*Math.abs(mv?Math.sin(ph):0));
  g.save();g.translate(hx,hy);g.rotate(-a1);const dk=i?0:1;cP(-2.6,-1,5.2,7.4,2.2);cF(J.lg,-2.6,-1,2.6,6.4);if(dk){g.fillStyle='rgba(0,0,0,.12)';g.fill()}
  g.translate(0,5.8);g.rotate(a2);cP(-2.4,0,4.8,5.4,2);cF(J.lg,-2.4,0,2.4,5.4);if(mv){g.translate(0,3.8);g.rotate((a1-a2)*.62);g.translate(0,-3.8)}g.beginPath();g.moveTo(-2.8,2.4);g.lineTo(2.6,2.4);g.quadraticCurveTo(5.6,3,5.6,5.6);g.lineTo(5.6,6.4);g.lineTo(-2.8,6.4);g.closePath();g.fillStyle=OL;g.save();g.lineWidth=2.2;g.strokeStyle=OL;g.stroke();g.restore();cF(J.bt,-2.8,2.4,5.6,6.4);g.fillStyle='rgba(255,255,255,.22)';g.fillRect(-2,3,3,.8);if(dk){g.fillStyle='rgba(0,0,0,.14)';g.fill()}g.restore()}}
const T2={
 sw(t,J,o){const sw=o.mv?Math.sin(+o.wk||0)*1.3:Math.sin(t/700)*.25;
  for(const s of[-1,1]){g.beginPath();g.moveTo(s*1,-14);g.lineTo(s*8.4,-14);g.lineTo(s*8.6+sw*.6,-6);g.quadraticCurveTo(s*5+sw*.8,-5,s*1.5+sw*.5,-6.5);g.closePath();cF(s<0?'#6a4428':'#7a5030',-9,-14,9,-5)}
  const P=()=>{g.beginPath();g.moveTo(-8,-32.5);g.quadraticCurveTo(0,-34,8,-32.5);g.lineTo(8.6,-12);g.lineTo(-8.6,-12);g.closePath()};P();cF(J.b,-8,-34,8,-12);
  g.beginPath();g.moveTo(-6.5,-31);g.lineTo(6.5,-31);g.lineTo(7.2,-14);g.lineTo(-7.2,-14);g.closePath();cF('#8a5a34',-7,-31,7,-14);g.strokeStyle='rgba(60,34,16,.7)';g.lineWidth=.6;g.beginPath();g.moveTo(-2,-30);g.lineTo(-2.4,-15);g.moveTo(2.6,-30);g.lineTo(3,-15);g.stroke();
  g.fillStyle='#d8c8a8';g.beginPath();g.moveTo(-4,-32.6);g.lineTo(4,-32.6);g.lineTo(0,-27.5);g.closePath();g.fill();
  sh2(P);g.strokeStyle=OL;g.lineWidth=3.2;g.beginPath();g.moveTo(-7,-32);g.lineTo(7,-14);g.stroke();g.strokeStyle='#5a3418';g.lineWidth=2;g.stroke();g.fillStyle='#c8b070';g.fillRect(-1.2,-24.6,2.4,2.4);
  cP(-8.8,-15.4,17.6,3.2,1);cF('#4a2c14',-8.8,-15.4,8.8,-12.2);g.beginPath();cP(-1.8,-15.8,3.6,4,.8);cF('#e0c060',-1.8,-15.8,1.8,-11.8);g.fillStyle='#4a2c14';g.fillRect(-.7,-14.6,1.4,1.6);cP(-7.8,-13.4,4,3.6,1);cF('#6a4428',-7.8,-13.4,-3.8,-9.8);
  cPauld(7,-30,5.6,4.4,'#c9d1dd');g.fillStyle='#e8c060';g.beginPath();g.arc(7,-31.4,.9,0,7);g.fill();g.strokeStyle='rgba(255,255,255,.6)';g.lineWidth=.7;g.beginPath();g.arc(7,-30,4.2,-2.6,-1.4);g.stroke()},
 mg(t,J,o){const sw=o.mv?Math.sin(+o.wk||0)*1.6:Math.sin(t/650)*.35;const P=()=>{g.beginPath();g.moveTo(-8,-32.5);g.quadraticCurveTo(0,-34,8,-32.5);g.quadraticCurveTo(11,-18,12.5+sw,-4.5);g.quadraticCurveTo(0,-2.2+Math.abs(sw)*.3,-12.5+sw*.7,-4.5);g.quadraticCurveTo(-11,-18,-8,-32.5);g.closePath()};
  P();cF(J.b,-12,-34,12,-3);sh2(P,'rgba(10,6,30,.32)');g.strokeStyle='rgba(0,0,0,.18)';g.lineWidth=.7;g.beginPath();g.moveTo(-5,-18);g.quadraticCurveTo(-6+sw*.3,-10,-7+sw*.6,-4);g.moveTo(5,-18);g.quadraticCurveTo(6+sw*.3,-10,7.4+sw*.8,-4.2);g.stroke();
  g.save();P();g.clip();g.fillStyle=J.b2;g.beginPath();g.moveTo(-14,-7.2);g.quadraticCurveTo(0,-5,14,-7.2+0);g.lineTo(14,0);g.lineTo(-14,0);g.closePath();g.fill();g.fillStyle=J.tr;for(let x=-10;x<=10;x+=4){g.beginPath();g.moveTo(x,-5.2);g.lineTo(x+1.2,-4);g.lineTo(x,-2.8);g.lineTo(x-1.2,-4);g.fill()}g.restore();
  g.beginPath();g.moveTo(-9,-34);g.quadraticCurveTo(-12,-28,-7,-26.5);g.quadraticCurveTo(0,-25,7,-26.5);g.quadraticCurveTo(12,-28,9,-34);g.quadraticCurveTo(0,-30,-9,-34);g.closePath();cF(J.tr,-12,-34,12,-25);g.strokeStyle='rgba(0,0,0,.25)';g.lineWidth=.6;g.stroke();
  g.fillStyle=J.b2;g.fillRect(-1,-27,2,21);cP(-8,-17.6,16,2.6,1);cF('#e8c050',-8,-17.6,8,-15);const tw=o.mv?Math.sin((+o.wk||0)+.8)*2:Math.sin(t/500);g.strokeStyle='#e8c050';g.lineWidth=1.1;g.beginPath();g.moveTo(-5,-15.5);g.quadraticCurveTo(-6+tw*.4,-11,-6.5+tw,-7.5);g.moveTo(-3.6,-15.5);g.quadraticCurveTo(-4+tw*.3,-11.5,-4+tw*.8,-8.5);g.stroke();g.fillStyle='#e8c050';g.beginPath();g.arc(-6.5+tw,-7,1,0,7);g.arc(-4+tw*.8,-8,1,0,7);g.fill();
  g.fillStyle='#ff9a5a';g.beginPath();g.arc(0,-29.6,1.6,0,7);g.fill();if(GFX>0)cGlow(0,-29.6,4,'255,150,80',.5)},
 ar(t,J,o){const sw=o.mv?Math.sin(+o.wk||0)*1.4:Math.sin(t/700)*.3;const P=()=>{g.beginPath();g.moveTo(-8,-32.5);g.quadraticCurveTo(0,-34,8,-32.5);g.lineTo(9,-9+0);g.lineTo(-9,-9);g.closePath()};
  P();cF(J.b,-9,-34,9,-9);for(const s of[-1,1]){g.beginPath();g.moveTo(s*.5,-13);g.lineTo(s*9,-13);g.lineTo(s*9.4+sw*.7,-5.5);g.lineTo(s*.8+sw*.5,-6.5);g.closePath();cF(J.b,-9,-13,9,-5)}g.strokeStyle='rgba(0,0,0,.2)';g.lineWidth=.6;g.beginPath();g.moveTo(0,-13);g.lineTo(sw*.5,-6.5);g.stroke();
  g.beginPath();g.moveTo(-6,-30);g.lineTo(6,-30);g.lineTo(6.5,-15);g.lineTo(-6.5,-15);g.closePath();cF('#7a5a34',-6.5,-30,6.5,-15);g.strokeStyle='#4a3018';g.lineWidth=.6;g.beginPath();for(let y=-27;y<-16;y+=3.4){g.moveTo(-1,y);g.lineTo(1,y+1.6)}g.stroke();sh2(P);
  g.beginPath();g.moveTo(-10,-34.5);g.quadraticCurveTo(0,-37,10,-34.5);g.quadraticCurveTo(10.5,-29,6,-27);g.quadraticCurveTo(0,-25.5,-6,-27);g.quadraticCurveTo(-10.5,-29,-10,-34.5);g.closePath();cF('#2e6a3a',-10,-37,10,-25);g.strokeStyle='rgba(0,0,0,.25)';g.lineWidth=.6;g.stroke();
  g.strokeStyle=OL;g.lineWidth=2.8;g.beginPath();g.moveTo(7,-32);g.lineTo(-7,-14);g.stroke();g.strokeStyle='#5a3a1a';g.lineWidth=1.7;g.stroke();cP(-9,-15,18,2.8,1);cF('#4a3018',-9,-15,9,-12.2);g.fillStyle='#c8b070';g.fillRect(-1,-15,2,2.8);cP(4,-13.6,4,3.4,1);cF('#7a5a34',4,-13.6,8,-10.2)},
 ac(t,J,o){const sw=o.mv?Math.sin(+o.wk||0)*1.5:Math.sin(t/650)*.3;const P=()=>{g.beginPath();g.moveTo(-8,-32.5);g.quadraticCurveTo(0,-34,8,-32.5);g.quadraticCurveTo(10,-18,11.5+sw,-4.5);g.quadraticCurveTo(0,-3,-11.5+sw*.7,-4.5);g.quadraticCurveTo(-10,-18,-8,-32.5);g.closePath()};
  P();cF(J.b,-11.5,-34,11.5,-3);sh2(P,'rgba(30,40,80,.25)');g.strokeStyle='rgba(60,80,140,.25)';g.lineWidth=.7;g.beginPath();g.moveTo(-4,-14);g.quadraticCurveTo(-5+sw*.3,-9,-6+sw*.6,-4.4);g.moveTo(5,-14);g.quadraticCurveTo(6+sw*.4,-9,7+sw*.8,-4.4);g.stroke();
  g.save();P();g.clip();g.fillStyle=J.b2;g.fillRect(-14,-7,28,8);g.restore();
  g.beginPath();g.moveTo(-3,-33);g.lineTo(3,-33);g.lineTo(3.4+sw*.4,-5.4);g.lineTo(0+sw*.4,-3.8);g.lineTo(-3.4+sw*.4,-5.4);g.closePath();cF(J.b2,-3.4,-33,3.4,-4);g.strokeStyle='#e8c050';g.lineWidth=.7;g.stroke();
  g.fillStyle='#e8c050';g.fillRect(-.6,-22,1.2,6);g.fillRect(-2.2,-20.4,4.4,1.2);
  g.beginPath();g.moveTo(-8.5,-33.5);g.quadraticCurveTo(0,-29,8.5,-33.5);g.quadraticCurveTo(0,-26.8,-8.5,-33.5);g.closePath();cF('#ffffff',-8.5,-34,8.5,-27);
  g.strokeStyle='#c8a060';g.lineWidth=1.3;g.beginPath();g.moveTo(-8.4,-16);g.quadraticCurveTo(0,-14,8.4,-16);g.stroke();const tw=o.mv?Math.sin((+o.wk||0)+.9)*1.8:0;g.lineWidth=.9;g.beginPath();g.moveTo(5,-15.4);g.quadraticCurveTo(5.5+tw*.4,-12,5.6+tw,-9);g.stroke();g.fillStyle='#c8a060';g.beginPath();g.arc(5.6+tw,-8.6,1.1,0,7);g.fill()}};

/* ===== v0.9.37 detailed outfits: Novice, Knight, Rune Knight, Wizard, Warlock, Hunter, Storm Ranger ===== */
function oPlate(P,c1,c2,c3){P();const gr=g.createLinearGradient(-9,-34,9,-12);gr.addColorStop(0,c1);gr.addColorStop(.5,c2);gr.addColorStop(1,c3);g.fillStyle=gr;g.fill();g.strokeStyle=OL;g.lineWidth=1.1;g.stroke()}
function rivs(L,c){g.fillStyle=c||'#e8d8a0';for(const[x,y]of L){g.beginPath();g.arc(x,y,.7,0,7);g.fill()}}
function oMail(x0,y0,x1,y1,c){g.fillStyle=c||'rgba(30,34,44,.45)';for(let y=y0;y<y1;y+=1.8)for(let x=x0+((y-y0)/1.8%2?0.9:0);x<x1;x+=1.8){g.beginPath();g.arc(x,y,.45,0,7);g.fill()}}
Object.assign(T2,{
 nv(t,J,o){tBase('nv',o,t,J);g.fillStyle='#e8dcc0';g.beginPath();g.moveTo(-3.6,-33);g.lineTo(3.6,-33);g.lineTo(0,-26);g.closePath();g.fill();g.strokeStyle='#6a4a2a';g.lineWidth=.5;g.beginPath();for(let i=0;i<3;i++){g.moveTo(-1.6+i*.2,-31.5+i*1.6);g.lineTo(1.6-i*.2,-30.7+i*1.6)}g.stroke();
  g.fillStyle='rgba(90,60,30,.5)';cP(-6.5,-24,4.2,3.6,.6);g.fill();g.strokeStyle='rgba(240,220,180,.7)';g.lineWidth=.4;g.setLineDash([.8,.8]);g.stroke();g.setLineDash([]);
  g.strokeStyle='#a88a5a';g.lineWidth=1.6;g.beginPath();g.moveTo(-8.6,-14.2);g.quadraticCurveTo(0,-12.6,8.6,-14.2);g.stroke();g.strokeStyle='#7a5a3a';g.lineWidth=.5;g.stroke();const tw=swOf(o,t,.9);g.strokeStyle='#a88a5a';g.lineWidth=1;g.beginPath();g.moveTo(-4,-13.6);g.lineTo(-4.5+tw*.6,-9);g.stroke();
  cP(3,-13.8,4.4,3.8,1.2);cF('#7a5a3a',3,-13.8,7.4,-10);g.fillStyle='#c8a060';g.fillRect(4.6,-13.2,1.2,1);tShade('nv',o,t,J)},
 kn(t,J,o){tBase('kn',o,t,J);oMail(-8,-16,8,-12.2,'rgba(200,210,224,.55)');
  const P=()=>{g.beginPath();g.moveTo(-7.6,-31.6);g.quadraticCurveTo(0,-33.4,7.6,-31.6);g.lineTo(6.8,-17.4);g.quadraticCurveTo(0,-13.6,-6.8,-17.4);g.closePath()};oPlate(P,'#8e98a8','#e8eef6','#a8b2c2');
  g.strokeStyle='rgba(40,50,70,.45)';g.lineWidth=.7;g.beginPath();g.moveTo(0,-32.6);g.lineTo(0,-15.4);g.moveTo(-6.4,-24);g.quadraticCurveTo(0,-21.8,6.4,-24);g.stroke();g.strokeStyle='rgba(255,255,255,.7)';g.lineWidth=.8;g.beginPath();g.moveTo(-4.8,-30);g.quadraticCurveTo(-5.6,-24,-4.6,-19);g.stroke();
  g.strokeStyle='#d8b44a';g.lineWidth=1;P();g.stroke();cCross(1.4,-25.4,3.4,'#d8b44a');
  g.beginPath();g.moveTo(-5.6,-34.2);g.quadraticCurveTo(0,-35.6,5.6,-34.2);g.lineTo(5,-31.6);g.quadraticCurveTo(0,-32.8,-5,-31.6);g.closePath();cF('#a8b2c2',-6,-35.6,6,-31.6);
  cP(-8.8,-15.4,17.6,3.2,1);cF('#5a3a22',-8.8,-15.4,8.8,-12.2);gold(-1.8,-15.8,3.6,4,.8);rivs([[-6,-13.8],[6,-13.8]]);
  for(const s of[-1,1]){cPauld(s*8.2,-30.4,6.6,4.8,'#c9d1dd');g.beginPath();g.ellipse(s*8.2,-28.6,5.6,2.6,0,Math.PI*1.05,Math.PI*1.95);g.strokeStyle='#d8b44a';g.lineWidth=.8;g.stroke();rivs([[s*8.2,-32.6]])}tShade('kn',o,t,J)},
 rk(t,J,o){tBase('rk',o,t,J);oMail(-8,-16,8,-12.2,'rgba(120,130,150,.6)');
  const P=()=>{g.beginPath();g.moveTo(-8,-32.4);g.lineTo(8,-32.4);g.lineTo(7.4,-17);g.lineTo(3,-13.4);g.lineTo(-3,-13.4);g.lineTo(-7.4,-17);g.closePath()};oPlate(P,'#3e4250','#8a90a2','#50566a');
  g.strokeStyle='#e8c060';g.lineWidth=1;P();g.stroke();g.strokeStyle='rgba(20,20,30,.55)';g.lineWidth=.7;g.beginPath();g.moveTo(-7.6,-24.6);g.lineTo(-3,-22.6);g.moveTo(7.6,-24.6);g.lineTo(3,-22.6);g.stroke();
  const p=.6+.4*Math.sin(t/260);if(GFX>0)cGlow(0,-24,10,'95,243,255',.55*p+.2);g.strokeStyle=`rgba(190,252,255,${.7+.3*p})`;g.lineWidth=1.3;g.beginPath();g.moveTo(0,-30);g.lineTo(0,-17);g.moveTo(-4,-27);g.lineTo(0,-23.4);g.lineTo(4,-27);g.moveTo(-5.6,-20);g.lineTo(-2.4,-18.6);g.moveTo(5.6,-20);g.lineTo(2.4,-18.6);g.stroke();
  g.beginPath();g.moveTo(-7,-35);g.quadraticCurveTo(0,-37,7,-35);g.lineTo(6,-31.6);g.quadraticCurveTo(0,-33,-6,-31.6);g.closePath();cF('#2a1a22',-7,-37,7,-31.6);g.fillStyle='rgba(200,180,160,.45)';for(let x=-6;x<=6;x+=2){g.beginPath();g.arc(x,-34.6+Math.abs(x)*.12,1.1,0,7);g.fill()}
  cP(-9,-15.4,18,3.2,1);cF('#e8c060',-9,-15.4,9,-12.2);g.fillStyle='#5ff3ff';g.beginPath();g.moveTo(0,-15.4);g.lineTo(1.6,-13.8);g.lineTo(0,-12.2);g.lineTo(-1.6,-13.8);g.fill();
  for(const s of[-1,1]){cPauld(s*8.6,-30.6,7.4,5.4,'#4a4e5c',1);cPauld(s*8.6,-28,6,3.4,'#6e7486');g.strokeStyle='#e8c060';g.lineWidth=.7;g.beginPath();g.ellipse(s*8.6,-28,6,3.4,0,Math.PI*1.05,Math.PI*1.95);g.stroke()}tShade('rk',o,t,J)},
 wz(t,J,o){tBase('wz',o,t,J);const sw=swOf(o,t);g.save();robeP(sw);g.clip();g.beginPath();g.moveTo(-2.4,-30);g.lineTo(2.4,-30);g.lineTo(4.2+sw,-2);g.lineTo(-4.2+sw*.7,-2);g.closePath();cF('#3a58b8',-4,-30,4,-2);g.fillStyle=J.tr;for(const[x,y]of[[-8,-6],[-4,-4.6],[5,-4.6],[9,-6]]){g.beginPath();for(let i=0;i<8;i++){const a=i*Math.PI/4,L=i%2?.5:1.4;g.lineTo(x+sw*.5+Math.cos(a)*L,y+Math.sin(a)*L)}g.fill()}g.restore();
  g.strokeStyle=J.tr;g.lineWidth=1.1;g.beginPath();g.moveTo(-2.4,-30);g.lineTo(-4.2+sw*.7,-3);g.moveTo(2.4,-30);g.lineTo(4.2+sw,-3);g.stroke();
  g.beginPath();g.moveTo(-10,-31);g.lineTo(-12.5,-40);g.quadraticCurveTo(-6,-35,0,-33.4);g.quadraticCurveTo(6,-35,12.5,-40);g.lineTo(10,-31);g.quadraticCurveTo(0,-28.6,-10,-31);g.closePath();cF(J.b2,-12.5,-40,12.5,-28.6);g.strokeStyle=J.tr;g.lineWidth=1;g.stroke();
  cP(-8.4,-17.6,16.8,2.8,1);cF('#a8842a',-8.4,-17.6,8.4,-14.8);const tw=swOf(o,t,.8);g.strokeStyle='#a8842a';g.lineWidth=.9;g.beginPath();g.moveTo(-5,-15);g.lineTo(-5.6+tw,-9);g.stroke();g.fillStyle='#e8e0c8';cP(-7.2+tw,-9.4,3.2,4.4,.6);g.fill();g.strokeStyle='#c8343a';g.lineWidth=.5;g.beginPath();g.moveTo(-6.6+tw,-8.4);g.lineTo(-4.6+tw,-6.2);g.stroke();
  const q=.7+.3*Math.sin(t/300);cStar(0,-25,3,J.tr);if(GFX>0)cGlow(0,-25,7,'255,220,90',.5*q);tShade('wz',o,t,J)},
 wl(t,J,o){tBase('wl',o,t,J);const sw=swOf(o,t),q=.6+.4*Math.sin(t/320);g.save();robeP(sw);g.clip();g.strokeStyle=`rgba(255,90,200,${.35+.25*q})`;g.lineWidth=.7;for(const[x,y,r]of[[-6,-9,2.6],[6.5,-10,2.2]]){g.beginPath();g.arc(x+sw*.5,y,r,0,7);g.moveTo(x+sw*.5-r,y);g.lineTo(x+sw*.5+r,y);g.moveTo(x+sw*.5,y-r);g.lineTo(x+sw*.5,y+r);g.stroke()}g.restore();
  g.strokeStyle=J.tr;g.lineWidth=1.3;g.beginPath();g.moveTo(0,-32);g.lineTo(sw*.6,-6);g.stroke();
  g.beginPath();g.moveTo(-10,-33.6);g.quadraticCurveTo(0,-37,10,-33.6);g.quadraticCurveTo(11,-28.6,7,-27.4);g.quadraticCurveTo(0,-26,-7,-27.4);g.quadraticCurveTo(-11,-28.6,-10,-33.6);g.closePath();cF('#2a0c44',-11,-37,11,-26);g.strokeStyle='#c9a24a';g.lineWidth=.8;g.stroke();
  for(let i=0;i<5;i++){const x=-8+i*4;g.fillStyle='#1a0830';g.beginPath();g.moveTo(x-1.4,-27.6);g.lineTo(x,-24+Math.sin(t/400+i)*.6);g.lineTo(x+1.4,-27.6);g.fill()}
  cP(-8,-20,16,2.8,1);cF('#c9a24a',-8,-20,8,-17.2);g.strokeStyle='rgba(201,162,74,.9)';g.lineWidth=.8;g.beginPath();g.moveTo(-6,-17.2);g.quadraticCurveTo(-3,-13+swOf(o,t,.5)*.4,1,-15.6);g.moveTo(-4,-17.2);g.quadraticCurveTo(0,-12.2,4,-15.8);g.stroke();
  orb(0,-29.6,2.4,'#ff5ac8');if(GFX>0)cGlow(0,-29.6,8,'255,90,200',.45*q);tShade('wl',o,t,J)},
 ht(t,J,o){tBase('ht',o,t,J);const P=()=>{g.beginPath();g.moveTo(-6.4,-31);g.lineTo(6.4,-31);g.lineTo(7,-15);g.lineTo(-7,-15);g.closePath()};P();cF('#7a5634',-7,-31,7,-15);g.strokeStyle='#4a3018';g.lineWidth=.7;g.stroke();
  g.strokeStyle='#e8d8b0';g.lineWidth=.5;g.beginPath();for(let y=-29;y<-17;y+=2.6){g.moveTo(-1.4,y);g.lineTo(1.4,y+1.3);g.moveTo(1.4,y);g.lineTo(-1.4,y+1.3)}g.stroke();
  g.beginPath();g.moveTo(-10,-33.4);g.quadraticCurveTo(0,-36.4,10,-33.4);g.quadraticCurveTo(9,-29.6,5,-29.4);g.quadraticCurveTo(0,-28.4,-5,-29.4);g.quadraticCurveTo(-9,-29.6,-10,-33.4);g.closePath();cF('#c8b090',-10,-36.4,10,-28.4);g.strokeStyle='rgba(120,90,60,.6)';g.lineWidth=.5;g.beginPath();for(let x=-8;x<=8;x+=2){g.moveTo(x,-31.6);g.lineTo(x+.6,-29.6)}g.stroke();
  g.strokeStyle=OL;g.lineWidth=2.8;g.beginPath();g.moveTo(-7,-31);g.lineTo(7,-14);g.stroke();g.strokeStyle='#6b4423';g.lineWidth=1.8;g.stroke();
  cP(-8.8,-15.4,17.6,3,1);cF('#5a3a1e',-8.8,-15.4,8.8,-12.4);gold(-1.6,-15.6,3.2,3.4,.6);cP(-8,-13.6,3.8,3.6,1);cF('#7a5030',-8,-13.6,-4.2,-10);cP(4.4,-13.6,3.6,3.4,1);cF('#7a5030',4.4,-13.6,8,-10.2);
  cPauld(-8,-30,5.6,4.2,'#7a5030');g.fillStyle=J.tr;g.beginPath();g.moveTo(-10,-31);g.lineTo(-6,-31);g.lineTo(-8,-28.6);g.fill();tShade('ht',o,t,J)},
 rg(t,J,o){tBase('rg',o,t,J);const w=swOf(o,t,.4);
  const P=()=>{g.beginPath();g.moveTo(-6.4,-31);g.lineTo(6.4,-31);g.lineTo(7,-15);g.lineTo(-7,-15);g.closePath()};P();cF('#3a5a44',-7,-31,7,-15);g.strokeStyle='rgba(10,20,14,.6)';g.lineWidth=.6;g.beginPath();for(let y=-28;y<-16;y+=3){g.moveTo(-6,y);g.quadraticCurveTo(0,y+1.6,6,y)}g.stroke();
  g.beginPath();g.moveTo(-10.6,-34);g.quadraticCurveTo(0,-30,10.6,-34);g.lineTo(11.4,-26);g.quadraticCurveTo(0,-21.6,-11.4,-26);g.closePath();cF('#a8a8ac',-11.4,-34,11.4,-22);for(let i=0;i<8;i++){const x=-10+i*2.85;g.fillStyle=i%2?'#8a8a90':'#c8c8cc';g.beginPath();g.moveTo(x-1.4,-25.6+Math.abs(x)*.05);g.lineTo(x+w*.3,-21.4+Math.sin(t/300+i)*.5);g.lineTo(x+1.4,-25.6+Math.abs(x)*.05);g.fill()}
  g.fillStyle='rgba(255,255,255,.45)';for(let x=-8;x<9;x+=3.4)el(x,-29,1.4,.9);
  g.strokeStyle=OL;g.lineWidth=2.4;g.beginPath();g.moveTo(-6,-24);g.lineTo(6,-15);g.stroke();g.strokeStyle='#4a3424';g.lineWidth=1.4;g.stroke();
  cP(-8.8,-15.4,17.6,3,1);cF('#4a3424',-8.8,-15.4,8.8,-12.4);const p=.6+.4*Math.sin(t/280);orb(0,-13.9,1.8,'#7ee0f0');if(GFX>0)cGlow(0,-13.9,6,'126,224,240',.45*p);
  g.strokeStyle=`rgba(180,240,255,${.35+.3*p})`;g.lineWidth=.6;g.beginPath();for(let i=0;i<2;i++){const y=-11-i*2.4;g.moveTo(2+i,y);g.quadraticCurveTo(5+i,y-1.6,8+w,y)}g.stroke();tShade('rg',o,t,J)}});

/* ===== v0.9.38 detailed outfits: Priest, Dawn Saint, Thief, Assassin, Shadow Cross, Rogue, Phantom Thief, Merchant, Blacksmith, Mechanic ===== */
function oTails(t,o,col,y,len,x){const w=swOf(o,t,.6);g.fillStyle=col;for(const[dx,k]of[[0,0],[1.6,.5]]){g.beginPath();g.moveTo(x+dx,y);g.quadraticCurveTo(x+dx-2+w*.6,y+len*.5,x+dx-3+w*1.2+Math.sin(t/260+k)*.6,y+len);g.lineTo(x+dx-1.4+w*1.2,y+len-.6);g.quadraticCurveTo(x+dx+.4+w*.5,y+len*.5,x+dx+1.4,y);g.closePath();g.fill()}}
function oBtn(L,c){for(const[x,y]of L){g.beginPath();g.arc(x,y,.75,0,7);g.fillStyle=c||'#e8c45a';g.fill();g.strokeStyle='rgba(0,0,0,.4)';g.lineWidth=.3;g.stroke()}}
Object.assign(T2,{
 pr(t,J,o){tBase('pr',o,t,J);const sw=swOf(o,t);for(const x of[-3.6,3.6]){g.beginPath();g.moveTo(x-1.6,-32);g.lineTo(x+1.6,-32);g.lineTo(x+1.8+sw*.5,-6);g.lineTo(x-1.8+sw*.5,-6);g.closePath();cF(J.b2,x-1.8,-32,x+1.8,-6);g.fillStyle=J.tr;g.fillRect(x-1.8+sw*.5,-8.4,3.6,1.1);cCross(x+sw*.5,-11.4,1.6,J.tr)}
  g.beginPath();g.moveTo(-9.6,-34);g.quadraticCurveTo(0,-36.4,9.6,-34);g.quadraticCurveTo(10.4,-28.6,6,-27.2);g.quadraticCurveTo(0,-25.8,-6,-27.2);g.quadraticCurveTo(-10.4,-28.6,-9.6,-34);g.closePath();cF('#f6f2e8',-10,-36.4,10,-25.8);g.strokeStyle=J.tr;g.lineWidth=.9;g.stroke();
  cCross(0,-30.4,2.4,J.tr);if(GFX>0)cGlow(0,-30.4,6,'255,230,140',.35);g.strokeStyle='#c8a060';g.lineWidth=1.2;g.beginPath();g.moveTo(-8.6,-16.6);g.quadraticCurveTo(0,-14.6,8.6,-16.6);g.stroke();
  g.save();g.translate(-7+swOf(o,t,.7)*.3,-15);g.rotate(.15);cP(-2,0,4,5,.8);cF('#5a3a1a',-2,0,2,5);g.fillStyle=J.tr;g.fillRect(-.4,1,.8,3);g.restore();tShade('pr',o,t,J)},
 ab(t,J,o){tBase('ab',o,t,J);const sw=swOf(o,t),q=.6+.4*Math.sin(t/300);g.beginPath();g.moveTo(-6,-32);g.lineTo(-1,-32);g.lineTo(-1+sw*.4,-5);g.lineTo(-4.4+sw*.4,-5.6);g.closePath();g.moveTo(6,-32);g.lineTo(1,-32);g.lineTo(1+sw*.5,-5);g.lineTo(4.4+sw*.5,-5.6);g.closePath();cF(J.b2,-6,-32,6,-5);
  g.strokeStyle=J.tr;g.lineWidth=.6;for(const s of[-1,1]){g.beginPath();for(let y=-28;y<-7;y+=4){g.moveTo(s*2.4+sw*.3,y);g.lineTo(s*3.6+sw*.3,y+1.6);g.lineTo(s*2.4+sw*.3,y+3.2)}g.stroke()}
  g.beginPath();g.ellipse(0,-31,10.4,4.4,0,0,Math.PI);cF(J.tr,-10.4,-31,10.4,-26.6);for(const x of[-6,0,6]){g.fillStyle=x?'#7a2a8a':'#ff5ac8';g.beginPath();g.arc(x,-28.4+Math.abs(x)*.12,.9,0,7);g.fill()}
  g.save();g.translate(0,-20);for(let i=0;i<8;i++){g.rotate(Math.PI/4);g.fillStyle=`rgba(255,220,90,${.7+.3*q})`;g.beginPath();g.moveTo(0,-2);g.lineTo(.7,-4.6);g.lineTo(-.7,-4.6);g.fill()}g.restore();cCross(0,-20,3,J.tr);if(GFX>0)cGlow(0,-20,8,'255,240,160',.45*q);
  cP(-8.4,-15.6,16.8,2.6,1);cF(J.tr,-8.4,-15.6,8.4,-13);tShade('ab',o,t,J)},
 th(t,J,o){tBase('th',o,t,J);const P=()=>{g.beginPath();g.moveTo(-6.6,-31);g.lineTo(6.6,-31);g.lineTo(7.2,-15);g.lineTo(-7.2,-15);g.closePath()};P();cF('#3a3226',-7,-31,7,-15);g.strokeStyle='#1e1a14';g.lineWidth=.6;g.stroke();
  g.fillStyle=J.b2;g.beginPath();g.moveTo(-6.6,-31);g.lineTo(0,-21);g.lineTo(6.6,-31);g.fill();g.beginPath();g.moveTo(-9.6,-34.4);g.quadraticCurveTo(0,-36,9.6,-34.4);g.quadraticCurveTo(8,-29,0,-28.4);g.quadraticCurveTo(-8,-29,-9.6,-34.4);g.closePath();cF('#5a6a5a',-9.6,-36,9.6,-28.4);
  for(const y of[-26,-22,-18]){g.fillStyle='#5a4632';g.fillRect(-6.8,y,13.6,1.1)}oBtn([[-4,-25.5],[-4,-21.5],[-4,-17.5]],'#c8a040');
  g.strokeStyle=OL;g.lineWidth=2.6;g.beginPath();g.moveTo(6,-30);g.lineTo(-7,-15);g.stroke();g.strokeStyle='#4a3422';g.lineWidth=1.5;g.stroke();g.save();g.translate(-4,-19);g.rotate(-.85);cP(-1,-4,2,8,.6);cF('#2a2018',-1,-4,1,4);g.restore();
  cP(-8.8,-15.4,17.6,3,1);cF('#4a3a28',-8.8,-15.4,8.8,-12.4);gold(-1.4,-15.6,2.8,3.2,.5);cP(-7.8,-13.6,3.4,3.4,1);cF('#5a4632',-7.8,-13.6,-4.4,-10.2);cP(3.6,-13.6,3.4,3.4,1);cF('#5a4632',3.6,-13.6,7,-10.2);cP(-3.2,-13.2,2.6,2.8,.8);cF('#6a5038',-3.2,-13.2,-.6,-10.4);tShade('th',o,t,J)},
 as(t,J,o){tBase('as',o,t,J);g.fillStyle=J.b2;g.beginPath();g.moveTo(-8,-32);g.lineTo(5,-15);g.lineTo(8,-15);g.lineTo(8,-19);g.lineTo(-3,-32);g.fill();g.strokeStyle='rgba(255,255,255,.12)';g.lineWidth=.6;g.beginPath();g.moveTo(-6,-31);g.lineTo(6,-16);g.stroke();
  for(const y of[-29,-25,-21]){g.strokeStyle='rgba(0,0,0,.35)';g.lineWidth=.5;g.beginPath();g.moveTo(-7.4,y);g.lineTo(-3,y+1);g.stroke()}
  oTails(t,o,'#a82a3a',-13.6,9,-7);cP(-8.8,-15.6,17.6,3.4,1);cF('#a82a3a',-8.8,-15.6,8.8,-12.2);g.beginPath();g.moveTo(0,-29);g.lineTo(4.4,-22);g.lineTo(0,-15);g.lineTo(-4.4,-22);g.closePath();cF('#c8343a',-4.4,-29,4.4,-15);g.fillStyle='rgba(255,255,255,.35)';g.beginPath();g.moveTo(0,-27.4);g.lineTo(1.6,-22.4);g.lineTo(0,-23.4);g.fill();
  cPauld(8,-30,5,3.6,'#2a1e36');tShade('as',o,t,J)},
 gx(t,J,o){tBase('gx',o,t,J);oTails(t,o,'#3a1018',-13.6,11,-7.6);const p=.6+.4*Math.sin(t/240);
  const P=()=>{g.beginPath();g.moveTo(-7.4,-31.6);g.lineTo(7.4,-31.6);g.lineTo(6.8,-17);g.lineTo(0,-14.4);g.lineTo(-6.8,-17);g.closePath()};oPlate(P,'#140c22','#3a2e52','#1e1430');
  g.strokeStyle=`rgba(255,60,70,${.5+.4*p})`;g.lineWidth=.8;g.beginPath();g.moveTo(-6,-29);g.lineTo(-2.4,-24);g.lineTo(-5,-18.6);g.moveTo(6,-29);g.lineTo(2.4,-24);g.lineTo(5,-18.6);g.stroke();
  const cy=-23;g.beginPath();g.moveTo(0,cy-6.4);g.lineTo(1.6,cy-1.6);g.lineTo(6.4,cy);g.lineTo(1.6,cy+1.6);g.lineTo(0,cy+6.4);g.lineTo(-1.6,cy+1.6);g.lineTo(-6.4,cy);g.lineTo(-1.6,cy-1.6);g.closePath();cF('#c8202a',-6.4,cy-6.4,6.4,cy+6.4);if(GFX>0)cGlow(0,cy,9,'220,40,50',.35+.25*p);
  cP(-9,-15.6,18,3.2,1);cF('#2a1e3a',-9,-15.6,9,-12.4);g.fillStyle='#ff3a4a';g.beginPath();g.arc(0,-14,1.3,0,7);g.fill();
  for(const s of[-1,1]){cPauld(s*8.6,-30.4,6.6,4.8,'#2e2048',1);cPauld(s*8.6,-28,5,2.8,'#4a3a6a')}tShade('gx',o,t,J)},
 ro(t,J,o){tBase('ro',o,t,J);g.fillStyle='#e8e0d0';g.beginPath();g.moveTo(-3.4,-32.6);g.lineTo(3.4,-32.6);g.lineTo(2.6,-15);g.lineTo(-2.6,-15);g.closePath();g.fill();g.strokeStyle='rgba(0,0,0,.2)';g.lineWidth=.4;g.beginPath();g.moveTo(0,-31);g.lineTo(0,-16);g.stroke();
  for(const s of[-1,1]){g.beginPath();g.moveTo(s*3.4,-32.6);g.lineTo(s*8,-32.4);g.lineTo(s*8.6,-12.4);g.lineTo(s*2.4,-14);g.lineTo(s*4.6,-24);g.closePath();cF(J.b2,-8.6,-32.6,8.6,-12.4);g.strokeStyle=J.tr;g.lineWidth=.6;g.stroke()}oBtn([[-5.6,-22],[-5.8,-18],[5.6,-22],[5.8,-18]]);
  g.strokeStyle=OL;g.lineWidth=2.4;g.beginPath();g.moveTo(-7,-31);g.lineTo(7,-15);g.stroke();g.strokeStyle='#3a2414';g.lineWidth=1.4;g.stroke();g.fillStyle='#c8b070';for(let i=0;i<3;i++){g.fillRect(-4.2+i*3.6,-27.4+i*4.2,1.2,1.8)}
  oTails(t,o,'#a82a2a',-13.6,8,5.4);cP(-8.8,-15.8,17.6,3.6,1);cF('#a82a2a',-8.8,-15.8,8.8,-12.2);gold(-1.8,-15.6,3.6,3.2,.7);tShade('ro',o,t,J)},
 sc(t,J,o){const w=swOf(o,t);for(const s of[-1,1]){g.beginPath();g.moveTo(s*8.5,-14);g.lineTo(s*11+w*.6,-2);g.quadraticCurveTo(s*7+w*.5,-1,s*3+w*.3,-2.4);g.lineTo(s*1,-14);g.closePath();cF(J.b,-11,-14,11,-1);g.fillStyle='#7a1420';g.fillRect(s<0?-10+w*.6:4+w*.6,-4.6,6,1.4)}
  tunicP();cF(J.b,-8,-34,8,-12);g.fillStyle='#5a1420';g.beginPath();g.moveTo(-4.6,-32);g.lineTo(4.6,-32);g.lineTo(4.2,-14);g.lineTo(-4.2,-14);g.closePath();g.fill();oBtn([[-2.4,-27],[-2.4,-23],[-2.4,-19]]);
  g.fillStyle='#f4efe6';g.beginPath();g.moveTo(-2.6,-33);g.lineTo(2.6,-33);g.lineTo(1.4,-29);g.lineTo(0,-27.4);g.lineTo(-1.4,-29);g.closePath();g.fill();g.strokeStyle='rgba(0,0,0,.25)';g.lineWidth=.4;g.stroke();
  for(const s of[-1,1]){g.beginPath();g.moveTo(s*4.6,-32.4);g.lineTo(s*7.8,-32.4);g.lineTo(s*8,-14);g.lineTo(s*4.2,-14);g.lineTo(s*6,-25);g.closePath();cF('#2c2c36',-8,-32.4,8,-14);g.strokeStyle=J.tr;g.lineWidth=.7;g.stroke()}
  g.strokeStyle='#e8c45a';g.lineWidth=.6;g.beginPath();g.moveTo(-2.4,-21);g.quadraticCurveTo(1,-17.6,4,-20);g.stroke();g.beginPath();g.arc(4.4,-19.4,1.1,0,7);g.fillStyle='#e8c45a';g.fill();
  cP(-8.5,-15,17,3,1);cF('#3a1e14',-8,-15,8,-12);tShade('sc',o,t,J)},
 mc(t,J,o){tBase('mc',o,t,J);g.fillStyle='#f2e8d4';g.beginPath();g.moveTo(-3,-32.6);g.lineTo(3,-32.6);g.lineTo(2.4,-15);g.lineTo(-2.4,-15);g.closePath();g.fill();
  for(const s of[-1,1]){g.beginPath();g.moveTo(s*3,-32.6);g.lineTo(s*8,-32.4);g.lineTo(s*8.6,-12.4);g.lineTo(s*2.4,-13.6);g.closePath();cF(J.b2,-8.6,-32.6,8.6,-12.4)}oBtn([[-3.4,-26],[-3.4,-21.6],[-3.4,-17.2]]);
  g.strokeStyle='#2a6a8a';g.lineWidth=2.2;g.lineCap='round';g.beginPath();g.moveTo(-5,-33);g.quadraticCurveTo(0,-30,5,-33);g.stroke();g.lineWidth=1.6;g.beginPath();g.moveTo(-3,-31.4);g.lineTo(-4.4+swOf(o,t,.4),-25);g.stroke();
  cP(-8.8,-15.4,17.6,3,1);cF('#6b4423',-8.8,-15.4,8.8,-12.4);gold(-1.4,-15.6,2.8,3.2,.5);
  const bb=swOf(o,t,1.2)*.4;g.beginPath();g.arc(5.2,-10.6+bb,3.8,0,7);cF('#e8c45a',1.4,-14.4,9,-6.8);g.fillStyle='#8a5a10';g.font='700 4.4px sans-serif';g.textAlign='center';g.fillText('z',5.2,-9.2+bb);g.strokeStyle='#8a5a10';g.lineWidth=.6;g.beginPath();g.moveTo(3.4,-13.6+bb);g.quadraticCurveTo(5.2,-15+bb,7,-13.6+bb);g.stroke();
  cP(-7.6,-13.6,4.4,5,.6);cF('#8a3a2a',-7.6,-13.6,-3.2,-8.6);g.fillStyle='#e8d8b0';g.fillRect(-7,-12.8,3.2,.6);tShade('mc',o,t,J)},
 bs(t,J,o){tBase('bs',o,t,J);g.fillStyle='#e8b890';g.beginPath();g.moveTo(-3,-32.6);g.lineTo(3,-32.6);g.lineTo(1.4,-27);g.lineTo(-1.4,-27);g.closePath();g.fill();
  const sw=swOf(o,t);g.beginPath();g.moveTo(-6.4,-27);g.lineTo(6.4,-27);g.lineTo(7.6+sw*.5,-4.6);g.lineTo(-7.6+sw*.4,-4.6);g.closePath();cF('#7a5030',-8,-27,8,-4.6);g.strokeStyle='#3a2410';g.lineWidth=.6;g.setLineDash([1,1]);g.beginPath();g.moveTo(-5.8,-25.6);g.lineTo(-6.8+sw*.4,-6);g.moveTo(5.8,-25.6);g.lineTo(6.8+sw*.5,-6);g.stroke();g.setLineDash([]);
  g.fillStyle='rgba(30,20,14,.35)';el(-2,-22,2.4,1.4);el(3,-9,1.8,1.1);g.fillStyle='#ff8a3a';g.beginPath();g.arc(-3.6+sw*.4,-7.4,.7,0,7);g.fill();if(GFX>0)cGlow(-3.6,-7.4,4,'255,140,60',.4+.2*Math.sin(t/200));
  g.strokeStyle='#4a2a14';g.lineWidth=1;g.beginPath();g.moveTo(-6,-27);g.lineTo(-7,-32.6);g.moveTo(6,-27);g.lineTo(7,-32.6);g.stroke();
  cP(-8.8,-16.4,17.6,2.8,1);cF('#3a2412',-8.8,-16.4,8.8,-13.6);gold(-1.6,-16.6,3.2,3,.6);cP(3.6,-15.2,4,4.4,.8);cF('#5a3a22',3.6,-15.2,7.6,-10.8);g.fillStyle='#9aa2ae';g.fillRect(4.4,-17.6,.9,3.4);g.fillRect(6,-17,.9,2.8);tShade('bs',o,t,J)},
 mt(t,J,o){tBase('mt',o,t,J);const p=.6+.4*Math.sin(t/250);
  const P=()=>{g.beginPath();g.moveTo(-7.6,-32.2);g.lineTo(7.6,-32.2);g.lineTo(7.2,-17);g.quadraticCurveTo(0,-13.2,-7.2,-17);g.closePath()};oPlate(P,'#6a7a8a','#c8d4e0','#7a8a9a');g.strokeStyle='#ffb43a';g.lineWidth=.9;P();g.stroke();
  g.strokeStyle='#5a6a7a';g.lineWidth=1.4;g.lineCap='round';g.beginPath();g.moveTo(-6,-30);g.quadraticCurveTo(-7.4,-24,-5,-18.6);g.stroke();g.strokeStyle='#9aa8b8';g.lineWidth=.5;g.stroke();rivs([[-5.6,-30.6],[5.6,-30.6],[-5.8,-18.4],[5.8,-18.4]],'#3a4450');
  g.save();g.translate(0,-24);g.rotate(t/500);g.strokeStyle='#3a4450';g.lineWidth=1.2;g.beginPath();for(let i=0;i<8;i++){const a=i*Math.PI/4;g.moveTo(Math.cos(a)*3.4,Math.sin(a)*3.4);g.lineTo(Math.cos(a)*4.6,Math.sin(a)*4.6)}g.stroke();g.restore();g.beginPath();g.arc(0,-24,3.4,0,7);cF('#ffb43a',-3,-27,3,-21);if(GFX>0)cGlow(0,-24,9,'255,180,60',.4+.25*p);
  cP(-9,-15.4,18,3.2,1);cF('#3a4450',-9,-15.4,9,-12.2);g.save();cP(-9,-15.4,18,3.2,1);g.clip();g.fillStyle='#ffb43a';for(let x=-10;x<10;x+=3.2){g.beginPath();g.moveTo(x,-12.2);g.lineTo(x+1.6,-12.2);g.lineTo(x+3.2,-15.4);g.lineTo(x+1.6,-15.4);g.fill()}g.restore();
  for(const s of[-1,1]){cPauld(s*8.6,-30.2,7,5,'#6a7a8a');rivs([[s*8.6,-32.4],[s*6,-31.4]],'#3a4450')}tShade('mt',o,t,J)}});

function drawChar0(c,o,t){SKO=o;const HZK=(!(o.skn&&SKN[o.skn])||SKN[o.skn].h)&&typeof o.hv==='string'&&HMZ[o.hv]||null,SK=skOf(o,c),J=SK?Object.assign({},CJ[c]||CJ.nv,SK.p):(CJ[c]||CJ.nv),P=J,wt=o.wt||DEFW[c]||'none',t3=CLS[c]&&CLS[c].t3,PZ=poseOf(o,t,wt,c);CPZ=PZ;
 if(PZ&&PZ.cast&&GFX>0)castRing(c,t);if(PZ&&PZ.dust&&GFX>0){for(const k of[0,.5]){const q=(((+o.wk||0)/6.283+k)%1+1)%1;g.fillStyle=`rgba(200,184,154,${(1-q)*.4})`;g.beginPath();g.arc(o.f*(-6-q*12),-2-q*4,2+q*4,0,7);g.fill()}}
 if(!NOSH){g.fillStyle='rgba(0,0,0,.22)';el(0,0,14,5)}if(o.ar>=7&&!o.dead&&!WFLY&&!HTL)groundAura(o.ar,t);if(t3&&!o.dead&&!WFLY){g.save();g.globalAlpha=.22+.12*Math.sin(t/300);g.fillStyle=P.tr;el(0,0,22,8);g.restore()}g.save();
 if(o.dead){const q=PZ?PZ.dq:1;g.translate(0,-4*q);g.rotate(-Math.PI/2*o.f*q)}
 g.scale(o.f,1);if(SK&&SK.sc)g.scale(SK.sc,SK.sc);if(SK&&SK.under&&!o.dead&&GFX>0){g.save();SK.under(t);g.restore()}if(PZ&&!o.dead){g.translate(PZ.dx||0,PZ.dy||0);if(PZ.lean)g.rotate(PZ.lean);if(PZ.sx)g.scale(PZ.sx,PZ.sy)}const mv=o.mv,ph=+o.wk||0,fly=WFLY&&!o.sit&&!o.dead&&t-(o.__flyT||-1e9)<250,bob=fly?0:mv?-12*(1-Math.cos(.55*Math.abs(Math.sin(ph))))+.7*(1-Math.abs(Math.sin(ph))):Math.sin(t/hT(420))*.8,sit=o.sit?7:0;
 if(fly&&SK&&SK.fleg)SK.fleg(o,t);else if(fly){const fm=+o.__flyM||0;[[-4,0],[3,1.7]].forEach(([x,p],i)=>{g.save();g.translate(x,-12);g.rotate(.12+fm*.4+(.1+.03*fm)*Math.sin(t/hT(520)+p)+(i?.08:0));cP(-2.5,0,5,12,2);cF(J.lg,-2.5,0,2.5,12);g.translate(0,7);g.rotate(.22+fm*.16+.08*Math.sin(t/hT(520)+p-.7));cP(-2.9,0,5.8,5,1.6);cF(J.bt,-2.9,0,2.9,5);g.restore()})}
 else if(o.sit&&SK&&SK.sitl)SK.sitl();else if(o.sit){cP(-8,-6,16,6,2);cF(J.lg,-8,-6,8,0)}else legs2(J,o);
 g.translate(0,sit-bob-(SK&&SK.lift&&!o.sit?SK.lift:0));
 if(!SK&&o.hv&&!o.dead&&o.hrf>=10)hatHalo(o.hrf|0,t);
 if(SK)SK.back(t);else cBack(c,o,t);
 if(!(SK&&SK.full)&&!HZK)cHair(o,true);
 /* back arm (not drawn while a weapon stance draws both arms itself) */
 if(!(PZ&&PZ.st)&&!(SK&&SK.noArm)){g.save();g.translate(-8.4,-31);g.rotate(PZ&&PZ.arm!=null?PZ.arm:fly?.3+.22*(+o.__flyM||0)+.14*Math.sin(t/hT(600)+.6):.12+(mv?Math.sin(ph)*.25:0));poArm(J.sl||J.b);if(LC[c]&&!SK)bracer(c);poHand(0,15,0);cAccH(o,t);g.restore()}
 if(SK)SK.torso(t,J);else if(T2[c])T2[c](t,J,o);else cTorso(c,o,t,J);if(!SK&&LC[c]){leafMantle(c,o,t);leafClasp(c,t)}
 if(!(SK&&SK.noArm)){g.beginPath();g.arc(0,-42,11,0,7);cF(CSK,-11,-53,11,-31)}
 if(!(SK&&SK.full)&&!HZK&&(SK||c!=='as'&&c!=='gx')){cFace(c,o,t)}
 if(!(SK&&SK.noArm))cAccN(o,t);
 if(HZK){if(o.hrf>=7)glowOn(o.hrf|0,t,10);HZK(t);if(o.hrf>=7)glowOff();if(SK&&SK.arm)SK.arm(t);if(o.hrf>=10)hatSparks(o.hrf|0,t)}else if(SK){if(!SK.full)cHair(o,false);SK.head(t)}else{ const hood=c==='as'||c==='gx'||c==='rg',helm=c==='kn'||c==='rk'||c==='mt';
 if(!hood&&!helm)cHair(o,false);else if(c==='rg'&&!o.hv)cHair(o,false);
 if(o.hv){if(hood||helm)cHair(o,false);if(c==='as'||c==='gx')cMaskAs(c,J);hatGlowOn(o.hrf|0,t);drawHead(o.hv,t);glowOff();hatSparks(o.hrf|0,t)}else cHat(c,o,t,J);}
 if(!(SK&&SK.full)&&!HZK){if(o.ey||o.mo)cFaceAcc(o);
 cAccE(o,t)}
 if(c==='ht'&&!o.dead&&!o.sit)petFalcon(HTL&&(o.mv||o.atkA>0||o.castP!=null)?4200:t,HTL?0:(o.x||0)*3);
 cWeapon(wt,o,t,c);
 if(o.sd&&SDRE.test(o.sd))cShield(o.sd,c,o,t);
 if(!o.dead&&(!SK||SK.ext))cExtra(c,o,t);if(SK&&SK.wolf&&!o.dead&&!o.sit)petWolf(t,o.mv,idPh(o)*3);if(SK&&SK.fx&&!o.dead&&GFX>0){g.save();SK.fx(t);g.restore()}
 if(PZ&&GFX>0)poseFx(PZ,o,t);
 g.restore();CPZ=null}
function poseFx(P,o,t){
 if(P.sl!=null&&P.sl<1){const q=P.sl;g.save();g.globalAlpha=1-q;g.lineCap='round';g.strokeStyle='rgba(170,225,255,.7)';g.lineWidth=7*(1-q);g.beginPath();g.arc(6,-24,26,-1.9,-1.9+Math.min(1,q*2)*2.4);g.stroke();g.strokeStyle='#fff';g.lineWidth=3*(1-q)+1;g.beginPath();g.arc(6,-24,30,-1.9,-1.9+Math.min(1,q*2)*2.4);g.stroke();g.restore()}
 if(P.cast){const rgb=castRgb(o.c);g.save();g.translate(-(P.dx||0),-(P.dy||0));for(let i=0;i<5;i++){const p=(t/hT(900,1)+i/5)%1;g.globalAlpha=1-p;g.fillStyle=`rgb(${rgb})`;g.beginPath();g.arc(Math.sin(i*2.3)*16,-p*46,1.4,0,7);g.fill()}g.restore()}
 if(P.cf!=null){g.save();for(let i=0;i<7;i++){const p=(P.cf*1.3+i/7)%1;g.globalAlpha=1-p;g.fillStyle=['#ffd84a','#ff7ab0','#7ae0ff','#9aff7a'][i%4];g.save();g.translate(Math.sin(i*1.9)*22,-60-p*20+p*p*30-(P.dy||0));g.rotate(p*6+i);g.fillRect(-1.5,-.8,3,1.6);g.restore()}g.restore()}
 if(P.fl!=null&&o.huT&&t-o.huT<200){const u=(t-o.huT)/200;g.save();g.globalAlpha=1-u;g.strokeStyle='#ffe04a';g.lineWidth=2;g.beginPath();for(let i=0;i<5;i++){const a=-1.2+i*.5;g.moveTo(8+Math.cos(a)*6,-34+Math.sin(a)*6);g.lineTo(8+Math.cos(a)*(14+u*10),-34+Math.sin(a)*(14+u*10))}g.stroke();g.restore()}}
function castRgb(c){return c==='mg'?'255,140,60':c==='wl'?'208,112,255':c==='wz'?'120,170,255':c==='ac'||c==='pr'||c==='ab'||c==='tp'||c==='lu'?'255,230,140':'170,220,255'}
function castRing(c,t){const rgb=castRgb(c);g.save();g.scale(1,.32);g.rotate(t/(6*hT(700/6)));g.strokeStyle=`rgba(${rgb},.85)`;g.lineWidth=1.6;g.beginPath();g.arc(0,0,22,0,7);g.stroke();g.beginPath();g.arc(0,0,16,0,7);g.stroke();g.beginPath();for(let i=0;i<6;i++){const a=i/6*6.283;g.moveTo(Math.cos(a)*16,Math.sin(a)*16);g.lineTo(Math.cos(a+2.1)*16,Math.sin(a+2.1)*16)}g.stroke();g.restore()}
function deadWisp(o,x,y,t){if(!o.dead||!o.dtT)return;const e=t-o.dtT;if(e<300||e>1900)return;const q=(e-300)/1600;g.save();g.globalAlpha=Math.sin(Math.PI*q)*.8;g.fillStyle='rgba(220,235,255,.95)';const yy=y-14-q*40,xx=x-36*o.f+Math.sin(q*9)*4;g.beginPath();g.arc(xx,yy,5,Math.PI,0);g.lineTo(xx+5,yy+7);g.lineTo(xx+2,yy+5);g.lineTo(xx,yy+8);g.lineTo(xx-2,yy+5);g.lineTo(xx-5,yy+7);g.closePath();g.fill();g.fillStyle='#334';g.beginPath();g.arc(xx-1.6,yy-1,.8,0,7);g.arc(xx+1.6,yy-1,.8,0,7);g.fill();g.restore()}
