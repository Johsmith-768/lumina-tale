/* DRAFT (mockup only): Dragon Knight riding mount. Original design: sky-teal dragon, cream belly, gold horns, red saddle. */
function dkMount(t,layer){const fl=Math.sin(t/170),bob=Math.sin(t/340)*2,B='#3fa7c2',BD='#2a7f9a',BL='#f3e6c0',HN='#f2c14e',MW='#8fb6f0';
 g.save();g.translate(0,bob);
 const wing=(far)=>{g.save();g.translate(far?-2:-10,-50);g.scale(far?.82:1,1);const a=-.25+fl*.55;g.rotate(a);
  g.beginPath();g.moveTo(0,0);g.quadraticCurveTo(-16,-40,-6,-74);g.lineTo(4,-60);g.lineTo(10,-66);g.lineTo(18,-50);g.lineTo(28,-54);g.quadraticCurveTo(26,-30,8,-4);g.closePath();
  g.globalAlpha=far?.85:1;cF(far?shd(MW,-.2):MW,-10,-74,28,0);g.globalAlpha=1;
  g.strokeStyle=far?BD:'#2a6f8a';g.lineWidth=2.4;g.lineCap='round';g.beginPath();g.moveTo(0,0);g.quadraticCurveTo(-16,-40,-6,-74);g.moveTo(-3,-30);g.lineTo(4,-60);g.moveTo(1,-22);g.lineTo(18,-50);g.stroke();g.restore()};
 const leg=(x,k,c)=>{const l=Math.sin(t/260+k)*2;cP(x-4,-26,8,24,4);cF(c,x-4,-26,x+4,-2);g.beginPath();g.ellipse(x+1+l,-2,6,2.6,0,0,7);cF('#24485a',x-5,-5,x+7,0);g.fillStyle='#fff6dc';for(const q of[-2,1.5,5]){g.beginPath();g.moveTo(x+l+q,-2);g.lineTo(x+l+q+1.6,1);g.lineTo(x+l+q+2.6,-1.6);g.fill()}};
 if(layer===0){wing(1);wing(0);
  // tail
  g.beginPath();g.moveTo(-26,-40);g.quadraticCurveTo(-58,-38,-70,-22+Math.sin(t/300)*4);g.quadraticCurveTo(-56,-28,-24,-26);g.closePath();cF(B,-70,-42,-24,-22);
  g.beginPath();g.moveTo(-70,-22+Math.sin(t/300)*4);g.lineTo(-80,-30+Math.sin(t/300)*4);g.lineTo(-74,-14+Math.sin(t/300)*4);g.closePath();cF(HN,-80,-30,-70,-14);
  leg(-16,Math.PI,BD);leg(16,0,BD);
 } else {
  // body
  g.beginPath();g.ellipse(-2,-38,32,18,0,0,7);cF(B,-34,-56,30,-20);
  g.beginPath();g.ellipse(2,-28,24,8,0,0,Math.PI);g.closePath();g.fillStyle=BL;g.fill();
  g.strokeStyle='rgba(150,120,70,.5)';g.lineWidth=1;for(const x of[-12,-4,4,12]){g.beginPath();g.moveTo(x,-27);g.lineTo(x,-21);g.stroke()}
  // saddle
  g.beginPath();g.moveTo(-18,-50);g.quadraticCurveTo(-4,-58,12,-50);g.lineTo(14,-38);g.quadraticCurveTo(-2,-42,-18,-38);g.closePath();cF('#c8303a',-18,-58,14,-38);
  g.fillStyle='#f2c14e';cP(-19,-51,4,14,2);g.fill();cP(11,-51,4,14,2);g.fill();
  g.strokeStyle='#5a2a18';g.lineWidth=2;g.beginPath();g.moveTo(-2,-40);g.lineTo(-2,-22);g.stroke();
  // back spikes
  g.fillStyle=HN;for(const[x,y]of[[-24,-52],[-30,-46]]){g.beginPath();g.moveTo(x-4,y+4);g.lineTo(x,y-6);g.lineTo(x+4,y+4);g.fill()}
  leg(-22,0,B);leg(10,Math.PI,B);
  // neck + head
  const hy=Math.sin(t/340+1)*2;
  g.beginPath();g.moveTo(16,-50);g.quadraticCurveTo(34,-62,36,-80+hy);g.lineTo(50,-78+hy);g.quadraticCurveTo(44,-56,28,-30);g.closePath();cF(B,16,-82,50,-30);
  g.beginPath();g.moveTo(30,-36);g.quadraticCurveTo(42,-54,44,-74+hy);g.lineTo(48,-74+hy);g.quadraticCurveTo(46,-52,32,-32);g.closePath();g.fillStyle=BL;g.fill();
  g.save();g.translate(44,-86+hy);
  g.beginPath();g.ellipse(0,0,13,11,0,0,7);cF(B,-13,-11,13,11);
  g.beginPath();g.ellipse(12,4,10,7,.1,0,7);cF(B,2,-3,22,11);
  g.beginPath();g.ellipse(13,8,8,3.4,.1,0,Math.PI);g.fillStyle=BL;g.fill();
  g.fillStyle='#173848';el(19,1.6,1.3,1);
  // horns
  for(const[dx,s]of[[-6,1],[2,.85]]){g.save();g.translate(dx,-8);g.scale(s,s);g.beginPath();g.moveTo(-3,0);g.quadraticCurveTo(-10,-10,-16,-12);g.quadraticCurveTo(-6,-6,3,-1);g.closePath();cF(HN,-16,-12,3,0);g.restore()}
  // ear frill
  g.beginPath();g.moveTo(-8,-2);g.lineTo(-18,-6);g.lineTo(-14,2);g.lineTo(-19,6);g.lineTo(-8,6);g.closePath();cF(MW,-19,-6,-8,6);
  nEye(3,-2,3.2,3.6,'#ffcf3a',0,t,900);
  g.restore();
 }
 g.restore()}
window.__dkInstall=function(){window.__drawMe=function(c,o,t,orig){if(!window.__ride)return orig(c,o,t);const f=o.f||1,sx=f<0?-1:1;g.save();g.scale(1.15,1.15);g.save();g.scale(sx,1);dkMount(t,0);g.restore();g.save();g.translate(-4*sx,-40+Math.sin(t/340)*2);orig(c,Object.assign({},o,{mv:0}),t);g.restore();g.save();g.scale(sx,1);dkMount(t,1);g.restore();g.restore()}};
