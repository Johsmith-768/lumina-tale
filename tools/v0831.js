/* v0.8.31: Astral Cipher legendary weapons (one per class line) */
function lgHandle(c0,c1,pom){cP(-1.6,-1,3.2,8,1.2);cF(c0,-2,-1,2,7);g.strokeStyle='rgba(0,0,0,.35)';g.lineWidth=.5;for(let y=0;y<7;y+=1.6){g.beginPath();g.moveTo(-1.6,y);g.lineTo(1.6,y+1);g.stroke()}orb(0,8.2,1.9,pom||c1)}
function lgSpark(x,y,s,c){g.fillStyle=c;g.beginPath();g.moveTo(x,y-s);g.lineTo(x+s*.28,y);g.lineTo(x,y+s);g.lineTo(x-s*.28,y);g.closePath();g.fill();g.beginPath();g.moveTo(x-s,y);g.lineTo(x,y+s*.28);g.lineTo(x+s,y);g.lineTo(x,y-s*.28);g.closePath();g.fill()}
function asGal(path,x0,y0,x1,y1,t){g.save();path();g.fillStyle='#0c0a1e';g.fill();g.clip();g.globalCompositeOperation='lighter';const H=y1-y0,W=x1-x0;
 for(let k=0;k<3;k++){const cy=y0+((k*H/3+t/60)%H),cx=x0+W*(.3+.4*((k*37)%10)/10),r=Math.max(W,8)*.9,gr=g.createRadialGradient(cx,cy,0,cx,cy,r);const c=k===1?'170,110,255':k===2?'255,120,210':'90,140,255';gr.addColorStop(0,`rgba(${c},.65)`);gr.addColorStop(1,`rgba(${c},0)`);g.fillStyle=gr;g.fillRect(x0-2,y0-2,W+4,H+4)}
 g.fillStyle='#fff';const n=Math.max(6,Math.round(Math.abs(H*W)/40));for(let i=0;i<n;i++){const x=x0+((i*7.31)%1)*W,y=y0+((i*.618+t/9000)%1)*H;g.globalAlpha=.35+.65*Math.abs(Math.sin(t/300+i));g.fillRect(x,y,.6,.6)}g.restore();path();g.lineWidth=1.2;g.strokeStyle=OL;g.stroke()}
function asEdge(pts){g.strokeStyle='#b89aff';g.lineWidth=.7;g.beginPath();pts.forEach(([x,y],i)=>i?g.lineTo(x,y):g.moveTo(x,y));g.stroke()}
function asMotes(cx,cy,rx,ry,t,n){if(GFX<1)return;for(let i=0;i<(n||3);i++){const a=t/800+i*6.283/(n||3);g.globalAlpha=.5+.5*Math.sin(a*2);cStar(cx+Math.cos(a)*rx,cy+Math.sin(a)*ry,1.3,'#d8ccff');g.globalAlpha=1}}
const AST={
 sword(t,S){S=S||1;g.save();g.scale(S,S);const L=46;lgHandle('#1e1a30','#9a86ff','#c8b8ff');
  const P=()=>{g.beginPath();g.moveTo(-3.6,-4);g.lineTo(-4.2,-L+12);g.lineTo(0,-L);g.lineTo(4.2,-L+12);g.lineTo(3.6,-4);g.closePath()};asGal(P,-4.2,-L,4.2,-4,t);asEdge([[3.3,-5],[3.9,-L+12],[0,-L+1]]);
  g.beginPath();g.moveTo(-8,-6);g.lineTo(-3,-3.4);g.lineTo(0,-6.5);g.lineTo(3,-3.4);g.lineTo(8,-6);g.lineTo(5,-1.6);g.lineTo(-5,-1.6);g.closePath();hS('#3a3060',-8,-7,8,-1.6,.9);cStar(0,-4.2,1.9,'#fff3a0');asMotes(0,-28,9,14,t);g.restore()},
 great(t){AST.sword(t,1.2);if(GFX>0){g.save();g.globalCompositeOperation='lighter';cGlow(0,-30,16,'150,110,255',.25+.1*Math.sin(t/300));g.restore()}},
 dagger(t){lgHandle('#1e1a30','#9a86ff','#c8b8ff');const P=()=>{g.beginPath();g.moveTo(-2.8,-4);g.quadraticCurveTo(-4.4,-16,1.6,-28);g.quadraticCurveTo(1,-18,3.6,-11);g.quadraticCurveTo(4.4,-7,2.8,-4);g.closePath()};asGal(P,-4.4,-28,4.4,-4,t);asEdge([[3.4,-8],[2.6,-14],[1.6,-26]]);
  g.beginPath();g.moveTo(-6,-5);g.lineTo(-2,-3);g.lineTo(0,-6);g.lineTo(2,-3);g.lineTo(6,-5);g.lineTo(4,-1.8);g.lineTo(-4,-1.8);g.closePath();hS('#3a3060',-6,-6,6,-1.8,.8);cStar(0,-3.8,1.5,'#fff3a0');asMotes(0,-18,7,9,t,2)},
 katar(t){for(const d of[-2.6,2.6]){const P=()=>{g.beginPath();g.moveTo(d-2.8,-3);g.lineTo(d-1.6,-24);g.lineTo(d,-31);g.lineTo(d+1.6,-24);g.lineTo(d+2.8,-3);g.closePath()};asGal(P,d-2.8,-31,d+2.8,-3,t+d*300);asEdge([[d+2.4,-4],[d+1.4,-24],[d,-30]])}
  cP(-7.5,-4,15,5,1.4);hS('#2a2448',-7,-4,7,1,.9);cStar(0,-1.6,1.7,'#fff3a0');asMotes(0,-18,9,10,t)},
 staff(t){cP(-1.5,-32,3,42,1.5);cF('#2a2440',-1.5,-32,1.5,10);g.strokeStyle='#9a86ff';g.lineWidth=.6;for(let y=-26;y<6;y+=5){g.beginPath();g.moveTo(-1.5,y);g.lineTo(1.5,y+1.6);g.stroke()}
  g.beginPath();g.moveTo(-1.5,-31);g.quadraticCurveTo(-9,-36,-6,-47);g.quadraticCurveTo(-5,-39,0,-36);g.quadraticCurveTo(5,-39,6,-47);g.quadraticCurveTo(9,-36,1.5,-31);g.closePath();hS('#3a3060',-9,-47,9,-31,.9);
  const fy=-42+Math.sin(t/400)*1.2,P=()=>{g.beginPath();g.arc(0,fy,4.6,0,7)};if(GFX>0){g.save();g.globalCompositeOperation='lighter';cGlow(0,fy,13,'150,110,255',.45);g.restore()}asGal(P,-4.6,fy-4.6,4.6,fy+4.6,t);
  g.save();g.translate(0,fy);g.rotate(t/900);g.strokeStyle='rgba(216,204,255,.8)';g.lineWidth=.8;g.beginPath();g.ellipse(0,0,8,2.4,0,0,7);g.stroke();g.restore();asMotes(0,fy,10,4,t,4)},
 scepter(t){cP(-1.5,-20,3,27,1.5);cF('#2a2440',-1.5,-20,1.5,7);g.save();g.translate(0,-27);g.rotate(t/2600);const P=()=>{g.beginPath();for(let i=0;i<16;i++){const a=-Math.PI/2+i*Math.PI/8,r=i%2?4.2:9.6;g.lineTo(Math.cos(a)*r,Math.sin(a)*r)}g.closePath()};asGal(P,-9.6,-9.6,9.6,9.6,t);g.restore();
  g.beginPath();g.arc(0,-27,2.6,0,7);g.fillStyle='#fff3a0';g.fill();g.strokeStyle=OL;g.lineWidth=.7;g.stroke();cP(-3.4,-18,6.8,2.4,1);hS('#c9a24a',-3,-18,3,-15.6,.6);asMotes(0,-27,13,7,t)},
 hammer(t){cP(-1.6,-20,3.2,28,1.4);cF('#2a2440',-1.6,-20,1.6,8);const P=()=>{cP(-10,-31,20,11,2.2)};asGal(P,-10,-31,10,-20,t);g.fillStyle='#3a3060';for(const x of[-10.6,8.6]){cP(x,-32,2,13,.8);g.fill();g.strokeStyle=OL;g.lineWidth=.8;g.stroke()}
  cStar(0,-25.5,2.4,'#fff3a0');g.strokeStyle='#b89aff';g.lineWidth=.6;g.beginPath();g.moveTo(-8,-30);g.lineTo(8,-30);g.stroke();asMotes(0,-26,14,6,t)},
 bow(t,o){const a=t-(o.atkA||0)<240?(t-o.atkA)/240:0;const P=()=>{g.beginPath();g.moveTo(1.6,-17);g.quadraticCurveTo(14,-13.5,10.4,-4);g.quadraticCurveTo(15,0,10.4,4);g.quadraticCurveTo(14,13.5,1.6,17);g.lineTo(2.6,12.6);g.quadraticCurveTo(8,9,6,3);g.quadraticCurveTo(8.4,0,6,-3);g.quadraticCurveTo(8,-9,2.6,-12.6);g.closePath()};
  asGal(P,1.6,-17,15,17,t);asEdge([[2.4,-15],[10.6,-11],[8.4,-4]]);asEdge([[2.4,15],[10.6,11],[8.4,4]]);
  const pull=a?Math.sin(a*Math.PI)*-7:0;g.save();g.globalCompositeOperation='lighter';g.strokeStyle='rgba(200,180,255,.95)';g.lineWidth=.9;g.beginPath();g.moveTo(2.2,-15);g.lineTo(pull,0);g.lineTo(2.2,15);g.stroke();g.restore();
  cStar(11.4,0,2,'#fff3a0');for(const s2 of[-1,1])cStar(2,16*s2,1.4,'#d8ccff');asMotes(6,0,8,17,t)}
};
