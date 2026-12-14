/* DRAFT (mockup only): Muay boxer look. Bare chest, shorts, barefoot, mongkol headband, white hand wraps. */
const BXS='#f6d2b0',BXW='#f7f4ec';
SKN.boxer={n:'นักมวย',p:{b:BXS,b2:'#d9a982',tr:'#f2c14e',lg:BXS,bt:BXS,sl:BXS,robe:0},
 back(t){CSK=BXW},
 torso(t,J){CSK=BXS0;
  // bare chest
  g.beginPath();g.moveTo(-9,-34);g.quadraticCurveTo(0,-36.5,9,-34);g.lineTo(8,-15);g.lineTo(-8,-15);g.closePath();cF(BXS,-9,-36,9,-15);
  g.strokeStyle='rgba(170,110,80,.55)';g.lineWidth=.9;g.lineCap='round';
  g.beginPath();g.moveTo(-6,-27.5);g.quadraticCurveTo(-2.5,-25.5,0,-27);g.quadraticCurveTo(2.5,-25.5,6,-27.5);g.stroke();
  g.beginPath();g.moveTo(0,-26);g.lineTo(0,-17);g.moveTo(-3,-22.5);g.lineTo(3,-22.5);g.moveTo(-2.8,-19.5);g.lineTo(2.8,-19.5);g.stroke();
  // shorts: wide, red, gold waistband, white side stripe
  g.beginPath();g.moveTo(-9,-16.5);g.lineTo(9,-16.5);g.lineTo(11.5,-4);g.lineTo(1.6,-4);g.lineTo(0,-8);g.lineTo(-1.6,-4);g.lineTo(-11.5,-4);g.closePath();cF('#d0243a',-11.5,-17,11.5,-4);
  cP(-9.4,-18,18.8,3.6,1.2);cF('#f2c14e',-9.4,-18,9.4,-14.4);
  g.strokeStyle='#fff';g.lineWidth=1.3;g.beginPath();g.moveTo(9.4,-14);g.lineTo(11.2,-4.6);g.moveTo(-9.4,-14);g.lineTo(-11.2,-4.6);g.stroke();
  g.fillStyle='#f2c14e';g.beginPath();g.moveTo(-6,-12.6);g.lineTo(-4.8,-10.2);g.lineTo(-2.4,-10.2);g.lineTo(-4.2,-8.8);g.lineTo(-3.6,-6.4);g.lineTo(-6,-7.8);g.lineTo(-8.4,-6.4);g.lineTo(-7.8,-8.8);g.lineTo(-9.6,-10.2);g.lineTo(-7.2,-10.2);g.closePath();g.fill();
},
 head(t){
  // mongkol: twisted rope ring + tail at the back
  const sw=Math.sin(t/380)*1.4;
  g.lineCap='round';g.strokeStyle=OL;g.lineWidth=4.4;g.beginPath();g.moveTo(-10,-48);g.quadraticCurveTo(-19,-46+sw,-23,-38+sw);g.stroke();
  g.strokeStyle='#f3ead2';g.lineWidth=2.4;g.stroke();
  g.fillStyle='#d0243a';g.beginPath();g.arc(-23,-38+sw,2.4,0,7);g.fill();g.strokeStyle=OL;g.lineWidth=1;g.stroke();
  g.beginPath();g.ellipse(0,-49,10.8,3.2,0,0,7);g.strokeStyle=OL;g.lineWidth=4.6;g.stroke();g.strokeStyle="#f3ead2";g.lineWidth=2.8;g.stroke();
  g.strokeStyle='#d0243a';g.lineWidth=1.3;for(let i=0;i<14;i++){const a=i/14*6.283,x=Math.cos(a)*10.8,y=-49+Math.sin(a)*3.2;if(Math.sin(a)<-.2)continue;g.beginPath();g.moveTo(x-1.3,y-1.4);g.lineTo(x+1.3,y+1.4);g.stroke()}
  g.fillStyle='#f2c14e';g.beginPath();g.arc(0,-46.2,1.5,0,7);g.fill();
  CSK=BXW},
 fx(t){CSK=BXS0}};
