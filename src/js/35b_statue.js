/* ===== v0.9.88: new Lumina statue — an offering carved for the goddess (marble, gold halo, leaf crown, open hand with a feather,
   candles, garland, fruit). Moved out of the town to a flower garden north-west of the rest stop (SQS). Face stays blank until the
   story is finished (sqDone), then a serene carved face + golden glow. ===== */
MAPS.field.stg=1;
const STG={cv:null};
function stgBake(){const S=2,w=200,h=136,cv=document.createElement('canvas');cv.width=w*S;cv.height=h*S;const g0=g;const c=cv.getContext('2d');c.scale(S,S);c.translate(w/2,36);g=c;try{
 // flower bed around the statue (ground)
 {let S=11;const r=()=>(S=(S*16807)%2147483647)/2147483647;const gg=g.createRadialGradient(0,8,10,0,8,95);gg.addColorStop(0,'rgba(110,170,80,.95)');gg.addColorStop(.75,'rgba(100,160,70,.85)');gg.addColorStop(1,'rgba(100,160,70,0)');g.fillStyle=gg;g.beginPath();g.ellipse(0,8,95,40,0,0,7);g.fill();
  g.strokeStyle='#b8b2a0';g.lineWidth=3;g.beginPath();g.ellipse(0,8,78,32,0,0,7);g.stroke();g.strokeStyle='rgba(255,255,255,.4)';g.lineWidth=1;g.stroke();
  const fc=['#ff8fb8','#ffd24a','#ffffff','#b48cff','#ff7a5a','#8fd8ff'];for(let i=0;i<120;i++){const a=r()*6.283,d=46+r()*42,fx=Math.cos(a)*d,fy=8+Math.sin(a)*d*.42;const c=fc[i%6],s=1.6+r()*1.4;g.strokeStyle='#3a7a3a';g.lineWidth=.8;g.beginPath();g.moveTo(fx,fy);g.lineTo(fx,fy-s*2.2);g.stroke();g.fillStyle=c;for(let k=0;k<5;k++){const b=k*1.256;g.beginPath();g.arc(fx+Math.cos(b)*s*.55,fy-s*2.2+Math.sin(b)*s*.55,s*.48,0,7);g.fill()}g.fillStyle='#ffe9a0';g.beginPath();g.arc(fx,fy-s*2.2,s*.3,0,7);g.fill()}
  for(let i=0;i<7;i++){const yy=40+i*9;g.fillStyle='#cfc8b4';g.beginPath();g.ellipse(Math.sin(i)*4,yy,8-i*.3,3.4,0,0,7);g.fill()}}
 }finally{g=g0}return cv}
function stgProps(t){if(MAP.id!=='field'||Math.abs(cam.x-SQS.x)>W/Z/2+140||Math.abs(cam.y-SQS.y)>H/Z/2+140)return;if(!STG.cv)STG.cv=stgBake();g.drawImage(STG.cv,SQS.x-100,SQS.y-36,200,136)}
let STB=0;
function drawStatue(t){const done=sqDone(),S=sqSt(),hot=S&&S.k==='spot'&&S.map==='field'&&sqCh()===SQC[1];const{x,y}=SQS;const MB='#eef0f4',MS='#c9ced8',MD='#9aa1ae',OL='rgba(60,66,82,.75)',GD='#d9a93a',GL='#f6dc84';
 const P=(pts)=>{g.beginPath();pts.forEach(([a,b],i)=>i?g.lineTo(a,b):g.moveTo(a,b));g.closePath()};
 const mar=(x0,y0,x1,y1)=>{const gr=g.createLinearGradient(x0,y0,x1,y1);gr.addColorStop(0,'#ffffff');gr.addColorStop(.45,MB);gr.addColorStop(1,MS);return gr};
 g.save();g.translate(x,y);
 g.scale(1.15,1.15);
 // soft ground shadow + petals
 g.fillStyle='rgba(0,0,0,.22)';g.beginPath();g.ellipse(0,4,46,11,0,0,7);g.fill();
 const pc=['#ffb8d0','#fff0a8','#ffffff','#c8b0ff'];for(let i=0;i<26;i++){const a=i*2.4,r=30+((i*37)%22);g.fillStyle=pc[i%4];g.beginPath();g.ellipse(Math.cos(a)*r,4+Math.sin(a)*r*.28,2,1.2,a,0,7);g.fill()}
 // pedestal tiers
 const tier=(w,h,y0,c)=>{g.fillStyle=mar(-w,y0-h,w,y0);P([[-w,y0],[w,y0],[w-2,y0-h],[-w+2,y0-h]]);g.fill();g.strokeStyle=OL;g.lineWidth=1.2;g.stroke();g.fillStyle='rgba(255,255,255,.6)';g.fillRect(-w+3,y0-h+1,2*w-6,1.2)};
 tier(38,9,2,0);tier(31,8,-7,0);
 // main block with carved feather relief + gold trim
 g.fillStyle=mar(-24,-48,24,-15);P([[-24,-15],[24,-15],[22,-46],[-22,-46]]);g.fill();g.strokeStyle=OL;g.lineWidth=1.3;g.stroke();
 g.strokeStyle=GD;g.lineWidth=1.6;g.beginPath();g.moveTo(-23,-18);g.lineTo(23,-18);g.moveTo(-22,-43);g.lineTo(22,-43);g.stroke();
 g.save();g.translate(0,-31);g.strokeStyle='rgba(120,126,140,.8)';g.lineWidth=1;g.beginPath();g.moveTo(0,-9);g.quadraticCurveTo(6,-2,1,9);g.quadraticCurveTo(-6,-2,0,-9);g.stroke();g.beginPath();g.moveTo(0,-8);g.lineTo(.5,9);g.stroke();for(let k=0;k<4;k++){g.beginPath();g.moveTo(.3,-5+k*3.5);g.lineTo(3.6,-7+k*3.5);g.moveTo(.3,-5+k*3.5);g.lineTo(-3,-7+k*3.5);g.stroke()}
 for(const s of[-1,1]){g.beginPath();g.arc(s*14,0,4.5,0,7);g.stroke();g.beginPath();g.arc(s*14,0,1.6,0,7);g.stroke()}g.restore();
 // cap slab
 g.fillStyle=mar(-27,-53,27,-46);P([[-27,-46],[27,-46],[25,-52],[-25,-52]]);g.fill();g.strokeStyle=OL;g.stroke();g.fillStyle=GD;g.fillRect(-25,-52.6,50,1.6);
 // ---- goddess figure (feet at y=-52) ----
 g.save();g.translate(0,-52);
 // halo ring on a rod behind the head
 g.strokeStyle=GD;g.lineWidth=1.6;g.beginPath();g.moveTo(0,-60);g.lineTo(0,-82);g.stroke();
 g.save();if(done){g.shadowColor='#ffe08a';g.shadowBlur=14}g.strokeStyle=GD;g.lineWidth=3;g.beginPath();g.arc(0,-82,17,0,7);g.stroke();g.strokeStyle=GL;g.lineWidth=1;g.beginPath();g.arc(0,-82,17,0,7);g.stroke();for(let k=0;k<12;k++){const a=k*.5236;g.fillStyle=GL;g.beginPath();g.arc(Math.cos(a)*17,-82+Math.sin(a)*17,1.2,0,7);g.fill()}g.restore();
 // hair falling behind
 g.fillStyle=mar(-18,-86,18,-30);g.beginPath();g.moveTo(-9,-84);g.bezierCurveTo(-22,-70,-20,-46,-13,-30);g.lineTo(13,-30);g.bezierCurveTo(20,-46,22,-70,9,-84);g.closePath();g.fill();g.strokeStyle=OL;g.lineWidth=1;g.stroke();
 g.strokeStyle='rgba(120,126,140,.55)';g.lineWidth=.8;for(const s of[-1,1]){g.beginPath();g.moveTo(s*10,-78);g.bezierCurveTo(s*18,-62,s*16,-48,s*12,-34);g.stroke()}
 // flowing robe (long, flared, folds)
 g.fillStyle=mar(-22,-70,22,0);g.beginPath();g.moveTo(-8,-66);g.lineTo(8,-66);g.bezierCurveTo(13,-44,16,-20,24,0);g.quadraticCurveTo(8,4,0,2);g.quadraticCurveTo(-8,4,-26,0);g.bezierCurveTo(-17,-20,-13,-44,-8,-66);g.closePath();g.fill();g.strokeStyle=OL;g.lineWidth=1.2;g.stroke();
 g.strokeStyle='rgba(120,126,140,.6)';g.lineWidth=.9;for(const[a,b,c,d,e,f]of[[-3,-60,-6,-30,-12,-2],[3,-60,5,-30,10,-1],[0,-50,1,-24,0,0],[-7,-44,-13,-20,-20,-2],[7,-44,12,-20,18,-1]]){g.beginPath();g.moveTo(a,b);g.quadraticCurveTo(c,d,e,f);g.stroke()}
 // shawl draped across, trailing on one side
 g.fillStyle=mar(-18,-62,22,-10);g.beginPath();g.moveTo(-10,-64);g.quadraticCurveTo(4,-50,16,-44);g.quadraticCurveTo(22,-30,20,-8);g.lineTo(16,-8);g.quadraticCurveTo(17,-28,12,-40);g.quadraticCurveTo(0,-46,-12,-58);g.closePath();g.fill();g.strokeStyle=OL;g.lineWidth=1;g.stroke();
 // belt with gold leaf
 g.fillStyle=GD;g.beginPath();g.ellipse(0,-46,9,2,0,0,7);g.fill();
 // arms: right hand on chest, left arm lowered and open (offering)
 g.strokeStyle=OL;g.lineWidth=5.6;g.lineCap='round';g.beginPath();g.moveTo(8,-64);g.quadraticCurveTo(10,-56,2,-56);g.stroke();g.strokeStyle=MB;g.lineWidth=4;g.stroke();
 g.strokeStyle=OL;g.lineWidth=5.6;g.beginPath();g.moveTo(-8,-64);g.quadraticCurveTo(-14,-52,-18,-42);g.stroke();g.strokeStyle=MB;g.lineWidth=4;g.stroke();
 g.fillStyle=MB;g.strokeStyle=OL;g.lineWidth=1;g.beginPath();g.ellipse(-19,-40,3,2.2,.6,0,7);g.fill();g.stroke();g.beginPath();g.ellipse(2,-56,2.8,2,0,0,7);g.fill();g.stroke();
 // small glowing feather resting in the open hand
 g.save();if(done){g.shadowColor='#ffe08a';g.shadowBlur=10}g.translate(-21,-44);g.rotate(-.5);g.fillStyle=GL;g.beginPath();g.moveTo(0,-6);g.quadraticCurveTo(3,-1,.5,5);g.quadraticCurveTo(-3,-1,0,-6);g.fill();g.restore();
 // neck + head
 g.fillStyle=MB;g.fillRect(-2.6,-71,5.2,6);g.fillStyle=mar(-9,-90,9,-70);g.beginPath();g.ellipse(0,-79,8,9.4,0,0,7);g.fill();g.strokeStyle=OL;g.lineWidth=1.1;g.stroke();
 // front hair framing the face
 g.fillStyle=mar(-10,-90,10,-70);g.beginPath();g.moveTo(-8.6,-80);g.quadraticCurveTo(-8,-91,0,-90);g.quadraticCurveTo(8,-91,8.6,-80);g.quadraticCurveTo(4,-86,0,-84);g.quadraticCurveTo(-4,-86,-8.6,-80);g.closePath();g.fill();g.stroke();
 // leaf crown (gold)
 g.fillStyle=GD;for(let k=-3;k<=3;k++){g.save();g.translate(k*2.6,-88.5+Math.abs(k)*.6);g.rotate(k*.32);g.beginPath();g.ellipse(0,-2,1.3,3,0,0,7);g.fill();g.restore()}
 // face: blank until the story is finished, then a serene carved face
 if(done){g.strokeStyle='rgba(80,86,102,.85)';g.lineWidth=.9;g.beginPath();g.arc(-3,-79,1.8,.25,2.9);g.moveTo(4.8,-79);g.arc(3,-79,1.8,.25,2.9);g.stroke();g.beginPath();g.arc(0,-74.5,1.8,.35,2.8);g.stroke();
  const gr=g.createRadialGradient(0,-60,4,0,-60,60);gr.addColorStop(0,'rgba(255,240,190,.32)');gr.addColorStop(1,'rgba(255,240,190,0)');g.fillStyle=gr;g.beginPath();g.arc(0,-60,60,0,7);g.fill()}
 g.restore();
 // offerings: candles + flower garland + bowls
 for(const[cx,cy,h]of[[-32,-2,10],[-24,1,7],[26,1,8],[34,-2,11]]){g.fillStyle='#fff8e6';g.fillRect(cx-1.8,cy-h,3.6,h);g.strokeStyle='rgba(120,100,70,.5)';g.lineWidth=.6;g.strokeRect(cx-1.8,cy-h,3.6,h);if(STB)continue;const f=1+.15*Math.sin(t/90+cx);g.save();g.shadowColor='#ffb84a';g.shadowBlur=8;g.fillStyle='#ffd86a';g.beginPath();g.ellipse(cx,cy-h-3*f,1.6,3*f,0,0,7);g.fill();g.fillStyle='#fff6d0';g.beginPath();g.ellipse(cx,cy-h-2.4*f,.7,1.6*f,0,0,7);g.fill();g.restore()}
 const gc=['#ff8fb8','#ffd24a','#ffffff','#b48cff'];for(let k=0;k<13;k++){const u=k/12,xx=-22+u*44,yy=-15+Math.sin(u*Math.PI)*5;g.fillStyle=gc[k%4];g.beginPath();g.arc(xx,yy,2.3,0,7);g.fill();g.fillStyle='#4f9a44';g.beginPath();g.ellipse(xx+1.4,yy+1.6,1.6,.9,.6,0,7);g.fill()}
 for(const bx of[-12,12]){g.fillStyle='#c8962a';g.beginPath();g.ellipse(bx,3,5,1.8,0,0,7);g.fill();g.fillStyle='#e05a5a';g.beginPath();g.arc(bx-1.6,1.5,1.6,0,7);g.arc(bx+1.6,1.6,1.6,0,7);g.fill();g.fillStyle='#ffd24a';g.beginPath();g.arc(bx,.4,1.6,0,7);g.fill()}
 g.restore()
 if(hot&&!STB){cGlow(SQS.x,SQS.y-80,46+6*Math.sin(t/250),'255,236,160',.5)}}
