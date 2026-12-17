/* ===== v0.9.30 Templar line: class looks (sw → tp เทมพลาร์ → lu ผู้พิทักษ์ลูมินา) · Lumina crescent-and-star emblem ===== */
function lmMoon(x,y,r,c1,c2,t,gl){const k=r/10;g.save();g.translate(x,y);g.scale(k,k);if(gl&&GFX>0)cGlow(0,0,18,'255,220,120',gl*(.6+.4*Math.sin(t/260)));
 const cx=3.6,cy=-3.2,ri=8.2,d=Math.hypot(cx,cy),A=(100-ri*ri+d*d)/(2*d),h=Math.sqrt(100-A*A),ux=cx/d,uy=cy/d,px=A*ux,py=A*uy,I1=[px-h*uy,py+h*ux],I2=[px+h*uy,py-h*ux],a1=Math.atan2(I1[1],I1[0]),a2=Math.atan2(I2[1],I2[0]);
 g.beginPath();g.arc(0,0,10,a1,a2+(a2<a1?Math.PI*2:0));g.arc(cx,cy,ri,Math.atan2(I2[1]-cy,I2[0]-cx),Math.atan2(I1[1]-cy,I1[0]-cx),true);g.closePath();
 const gr=g.createLinearGradient(-10,-10,10,10);gr.addColorStop(0,c1);gr.addColorStop(1,c2);g.fillStyle=gr;g.fill();g.lineWidth=1.4;g.strokeStyle='#2a1d1a';g.stroke();
 g.beginPath();for(let i=0;i<8;i++){const a=i*Math.PI/4-Math.PI/2,L=i%2?1.7:5.8;g.lineTo(3.2+Math.cos(a)*L,-2.6+Math.sin(a)*L)}g.closePath();g.fillStyle='#fff8d8';g.fill();g.lineWidth=1;g.stroke();g.restore()}
const CLK={};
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
