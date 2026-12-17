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
