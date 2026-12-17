/* ===== v0.9.24: Ancient Dragon world boss redesign — obsidian body with lava cracks, tattered wings, horn crown; one outer outline only (silhouette pass), cached as mob sprite frames; rage (<30% HP) bakes gold cracks ===== */
let ANOL=0,ANOG=0;function nAncient(t,ph,s,T){const rage=!!ANCRG,U=ph;const F=(c,a,b,d,e)=>shade(c,a,b,d,e,ANOL?0:1.1),GL=(...a)=>{if(!ANOG&&GFX>0)cGlow(...a)},SB=(c,b)=>{if(!ANOG){g.shadowColor=c;g.shadowBlur=b}};const B='#4a3d46',BD='#2a2028',BL='#5e463e',CR=rage?'#ffd040':'#ff6a1a',CRg=rage?'255,200,60':'255,110,30',HN='#e6dac0',HD='#9a8a70',wf=Math.sin(U),br=.5,run=U;
 const crack=(pts,w)=>{g.save();g.strokeStyle=CR;g.lineWidth=w||1.1;SB(CR,6+br*6);g.globalAlpha=.65+.35*br;g.beginPath();pts.forEach(([x,y],i)=>i?g.lineTo(x,y):g.moveTo(x,y));g.stroke();g.restore()};
 const wing=(far)=>{g.save();g.translate(far?2:-3,-31);if(far){g.scale(.82,.82)}g.rotate(-.42+wf*.14+(far?.22:0));g.scale(1.15,1.15);const M=far?'#1c1014':'#2c1418',BN=far?'#2a2026':B;
  const tips=[[-46,-40],[-54,-18],[-46,2]];g.beginPath();g.moveTo(0,0);g.lineTo(-14,-34);g.lineTo(-6,-46);
  g.lineTo(-24,-44);g.lineTo(tips[0][0],tips[0][1]);g.lineTo(-38,-34);g.lineTo(-44,-30);g.lineTo(tips[1][0],tips[1][1]);g.lineTo(-44,-14);g.lineTo(-46,-8);g.lineTo(tips[2][0],tips[2][1]);g.lineTo(-34,-2);g.lineTo(-30,4);g.lineTo(-20,0);g.lineTo(-14,6);g.lineTo(-6,2);g.closePath();
  const gr=g.createLinearGradient(-50,-40,0,0);gr.addColorStop(0,M);gr.addColorStop(1,far?'#160c10':'#3a1a1e');g.fillStyle=gr;g.fill();if(!ANOL){g.strokeStyle=OL;g.lineWidth=1.2;g.stroke()}
  g.save();g.strokeStyle=CR;g.globalAlpha=.55+.3*br;SB(CR,5);g.lineWidth=.8;g.beginPath();g.moveTo(-24,-44);g.lineTo(-46,-40);g.lineTo(-38,-34);g.lineTo(-44,-30);g.lineTo(-54,-18);g.lineTo(-44,-14);g.lineTo(-46,-8);g.lineTo(-46,2);g.lineTo(-34,-2);g.stroke();g.restore();
  g.fillStyle='rgba(0,0,0,.55)';for(const[x,y,r]of[[-30,-24,2.2],[-38,-6,1.6],[-20,-12,1.4]]){g.beginPath();g.arc(x,y,r,0,7);g.fill()}
  g.strokeStyle=BN;g.lineWidth=3;g.lineCap='round';g.beginPath();g.moveTo(0,0);g.lineTo(-14,-34);g.lineTo(-6,-46);g.stroke();g.lineWidth=1.8;for(const[x,y]of tips){g.beginPath();g.moveTo(-14,-34);g.lineTo(x,y);g.stroke()}
  g.beginPath();g.moveTo(-6,-46);g.lineTo(-4,-53);g.lineTo(-9,-47);g.closePath();g.fillStyle=HN;g.fill();g.restore()};
 const leg=(x,k,c,big)=>{const l=Math.sin(run+k)*2.4;g.beginPath();g.moveTo(x-5,-20);g.quadraticCurveTo(x-6+l*.3,-10,x-3+l*.5,-3);g.lineTo(x+4+l*.5,-3);g.quadraticCurveTo(x+5,-12,x+5,-20);g.closePath();F(c,x-6,-20,x+5,-3);
  g.beginPath();g.ellipse(x+1+l*.6,-2,6,2.6,0,0,7);F(BD,x-5,-4.6,x+7,0);for(const q of[-2.5,.8,4]){g.beginPath();g.moveTo(x+l*.6+q,-2.4);g.quadraticCurveTo(x+l*.6+q+2.6,-1.6,x+l*.6+q+3.4,1);g.lineTo(x+l*.6+q+1.2,-.6);g.closePath();g.fillStyle=HN;g.fill();if(!ANOL){g.strokeStyle=OL;g.lineWidth=.6;g.stroke()}}
  if(big)crack([[x-2,-17],[x,-12],[x-1,-8]],.8)};
 /* heat on the ground + embers */
 {GL(4,-2,46,rage?'255,80,30':'255,90,20',.22+.1*br)}
 wing(1);wing(0);leg(-14,0,BD);leg(10,Math.PI,BD);
 /* tail */const tw=Math.sin(U+1)*3;g.beginPath();g.moveTo(-16,-28);g.quadraticCurveTo(-36,-30+tw*.3,-48,-14+tw);g.quadraticCurveTo(-54,-6+tw,-60,-8+tw*1.2);g.quadraticCurveTo(-52,-2+tw,-44,-6+tw);g.quadraticCurveTo(-32,-12,-16,-14);g.closePath();F(B,-60,-30,-16,-2);
 crack([[-22,-22],[-32,-20],[-40,-14+tw*.6]],.8);for(const[x,y,h]of[[-26,-27,5],[-35,-24,4.4],[-43,-18,3.8]]){g.beginPath();g.moveTo(x-2,y+tw*.2*(x<-30?1:0));g.lineTo(x-1,y-h);g.lineTo(x+2,y);g.closePath();F(HN,x-2,y-h,x+2,y)}
 g.beginPath();g.moveTo(-60,-8+tw*1.2);g.lineTo(-70,-16+tw*1.3);g.lineTo(-66,-6+tw*1.2);g.lineTo(-72,-2+tw*1.2);g.lineTo(-58,-3+tw);g.closePath();F(HN,-72,-16+tw,-58,-2+tw);
 /* body */g.save();g.translate(-2,-23);g.rotate(-.1);g.beginPath();g.ellipse(0,0,21,12.5,0,0,7);F(B,-21,-12.5,21,12.5);g.save();g.beginPath();g.ellipse(0,0,21,12.5,0,0,7);g.clip();
  g.fillStyle=BL;g.beginPath();g.ellipse(5,9,15,5.6,0,0,7);g.fill();g.strokeStyle='rgba(0,0,0,.35)';g.lineWidth=.7;for(const x of[-4,1,6,11]){g.beginPath();g.moveTo(x,4);g.lineTo(x+1,13);g.stroke()}
  g.fillStyle='rgba(255,255,255,.06)';for(let r=0;r<3;r++)for(let c=-4;c<5;c++){g.beginPath();g.arc(c*4.6+(r%2)*2.3,-8+r*4.4,2.2,Math.PI,0);g.fill()}g.restore();
  g.strokeStyle='rgba(255,200,170,.25)';g.lineWidth=1.4;g.beginPath();g.ellipse(0,0,19.5,11,0,3.5,5.9);g.stroke();crack([[-14,-4],[-8,-1],[-4,-6],[2,-3]],1.1);crack([[-10,6],[-5,3],[0,5]],.9);
  g.restore();
 /* chest core */GL(12,-18,10+br*4,CRg,.55+.25*br);g.save();g.beginPath();g.moveTo(9,-22);g.lineTo(14,-23);g.lineTo(16,-17);g.lineTo(12,-14);g.lineTo(8,-17);g.closePath();g.fillStyle=CR;SB(CR,10);g.fill();g.restore();
 /* spine */for(let i=0;i<7;i++){const x=-18+i*4.4,y=-33.5+Math.abs(i-3.5)*.9,h=4+(i>2&&i<6?4:1.5);g.beginPath();g.moveTo(x-2.4,y+2);g.lineTo(x-.8,y-h);g.lineTo(x+2.4,y+2);g.closePath();F(HN,x-2.4,y-h,x+2.4,y+2)}
 if(ANOL){const ao=(x,y,r,a)=>{const q=g.createRadialGradient(x,y,0,x,y,r);q.addColorStop(0,'rgba(10,4,8,'+a+')');q.addColorStop(1,'rgba(10,4,8,0)');g.fillStyle=q;g.beginPath();g.arc(x,y,r,0,7);g.fill()};ao(-10,-17,8,.55);ao(13,-17,8,.55);ao(-14,-12,9,.35)}leg(-10,Math.PI,B,1);leg(13,0,B,1);if(ANOL){const q=g.createLinearGradient(0,-22,0,-12);q.addColorStop(0,'rgba(255,180,140,0)');q.addColorStop(1,'rgba(0,0,0,0)');}
 /* neck lowered forward */g.beginPath();g.moveTo(6,-32);g.quadraticCurveTo(16,-38,26,-34);g.lineTo(30,-24);g.quadraticCurveTo(20,-24,14,-16);g.closePath();F(B,6,-38,30,-16);g.fillStyle=BL;g.beginPath();g.moveTo(14,-17);g.quadraticCurveTo(21,-25,29,-25);g.lineTo(29,-23.4);g.quadraticCurveTo(21,-23.6,15.6,-16);g.closePath();g.fill();crack([[12,-30],[18,-33],[22,-30]],.8);
 for(let i=0;i<3;i++){const x=10+i*5,y=-35-i*.8;g.beginPath();g.moveTo(x-1.6,y+1.6);g.lineTo(x-2,y-4.4);g.lineTo(x+2,y+1);g.closePath();F(HN,x-2,y-4.4,x+2,y+1.6)}
 if(ANOL){const q=g.createRadialGradient(24,-24,0,24,-24,9);q.addColorStop(0,'rgba(10,4,8,.5)');q.addColorStop(1,'rgba(10,4,8,0)');g.fillStyle=q;g.beginPath();g.arc(24,-24,9,0,7);g.fill()}
 /* head */const roar=rage?1:.5+.5*Math.max(0,Math.sin(U)),jaw=.18+roar*.28;g.save();g.translate(30,-31+Math.sin(U)*.6);g.rotate(.12);g.scale(1.35,1.35);
  /* horns (back) */for(const[x,y,L,H,c]of[[-7,-5,20,16,HD],[-3,-7,24,22,HN]]){g.beginPath();g.moveTo(x-1,y+2.5);g.quadraticCurveTo(x-8,y-4,x-L*.7,y-H*.55);g.quadraticCurveTo(x-L,y-H*.8,x-L*.92,y-H);g.quadraticCurveTo(x-L*.6,y-H*.5,x+4,y-1.5);g.closePath();F(c,x-L,y-H,x+4,y+2.5)}g.beginPath();g.moveTo(1,-8.6);g.lineTo(-1,-15);g.lineTo(4,-9);g.closePath();F(HN,-1,-15,4,-8.6);
  /* lower jaw */g.save();g.translate(1,3);g.rotate(jaw);g.beginPath();g.moveTo(-4,-1);g.lineTo(16,-1);g.lineTo(14,3.4);g.quadraticCurveTo(4,5,-3,3);g.closePath();F(BD,-4,-1,16,5);g.fillStyle='#f2ead2';for(const x of[3,7,11]){g.beginPath();g.moveTo(x-1,-1);g.lineTo(x,-3.6);g.lineTo(x+1,-1);g.closePath();g.fill()}g.restore();
  /* maw glow */g.save();g.beginPath();g.moveTo(-2,2);g.lineTo(15,1);g.lineTo(14,2+jaw*14);g.lineTo(-2,4+jaw*5);g.closePath();const mg=g.createLinearGradient(0,0,15,0);mg.addColorStop(0,'#ffeaa0');mg.addColorStop(1,CR);g.fillStyle=mg;SB(CR,10);g.fill();g.restore();
  /* skull */g.beginPath();g.moveTo(-8,-4);g.quadraticCurveTo(-4,-10,6,-8.4);g.lineTo(19,-3);g.lineTo(18,1.6);g.lineTo(-2,3);g.quadraticCurveTo(-9,2,-8,-4);g.closePath();F(B,-9,-10,19,3);
  g.fillStyle='#f2ead2';for(const x of[4,8,12,15.6]){g.beginPath();g.moveTo(x-1,1.4);g.lineTo(x,4.4);g.lineTo(x+1,1.2);g.closePath();g.fill()}
  g.beginPath();g.moveTo(-1,-7.6);g.quadraticCurveTo(5,-10.6,11,-6.4);g.lineTo(9,-5);g.quadraticCurveTo(4,-7.4,0,-5.6);g.closePath();F(BD,-1,-10.6,11,-5);
  GL(6,-4.6,7+br*3,rage?'255,60,40':'255,150,40',.85);g.beginPath();g.moveTo(3,-5.2);g.lineTo(9.6,-4.6);g.lineTo(4,-3.4);g.closePath();g.fillStyle=rage?'#ff4a2a':'#ffd040';g.fill();
  for(const[x,y]of[[-6,1],[-3,2.6],[1,3]]){g.beginPath();g.moveTo(x,y);g.lineTo(x-4,y+3);g.lineTo(x+1,y+1);g.closePath();F(HN,x-4,y,x+1,y+3)}
  g.beginPath();g.moveTo(17,-3.4);g.lineTo(19,-6.6);g.lineTo(18.6,-2.6);g.closePath();F(HN,17,-6.6,19,-2.6);g.fillStyle='#120808';g.beginPath();g.ellipse(16.4,-2.2,.9,.6,0,0,7);g.fill();
  crack([[-5,-3],[0,-1.6],[3,0]],.7);
    g.restore();
}
let ANCRG=0;
function ancRage(m){return!!m&&!m.dying&&m.hp<mxh(m)*.3}
NMOB.ancient=(t,ph,s,T)=>{const M=g.getTransform(),cv=g.canvas,ks=Math.hypot(M.a,M.b)||1;
 if(cv&&cv.width>0&&cv.width<=2400&&cv.height<=2400){const A=document.createElement('canvas');A.width=cv.width;A.height=cv.height;const og=g;let ok=0;try{g=A.getContext('2d');g.setTransform(M);g.lineJoin='round';ANOL=1;ANOG=1;nAncient(t,ph,s,T);ok=1}catch(e){}finally{g=og}
  if(ok){const ac=A.getContext('2d');ac.setTransform(1,0,0,1,0,0);ac.globalCompositeOperation='source-in';ac.fillStyle=OL;ac.fillRect(0,0,A.width,A.height);g.save();g.setTransform(1,0,0,1,0,0);const w=Math.max(1,1.15*ks);for(let k=0;k<12;k++){const a=k/12*6.283;g.drawImage(A,Math.cos(a)*w,Math.sin(a)*w)}g.restore()}}
 ANOL=1;ANOG=0;try{nAncient(t,ph,s,T)}finally{ANOL=0;ANOG=0}};
/* live effects over the cached sprite: breath cone, nostril smoke, embers, heat pulse */
function ancFx(m,T,t){if(GFX<=0||m.dying)return;const rage=ancRage(m),U=t/1000*5+(m.ph||0),sc=T.sc||1,CR=rage?'#ffd040':'#ff6a1a';g.save();g.translate(m.rx,m.ry);g.scale(sc*(m.f<0?-1:1),sc);
 const br=.5+.5*Math.sin(t/(rage?140:260));g.save();g.globalCompositeOperation='lighter';g.globalAlpha=.18+.22*br;cGlow(4,-22,30,rage?'255,190,60':'255,110,30',.6);g.restore();
 const roar=rage?1:.5+.5*Math.max(0,Math.sin(U)),jaw=.18+roar*.28;g.save();g.translate(30,-31+Math.sin(U)*.6);g.rotate(.12);g.scale(1.35,1.35);
 const fb=rage?((t/900)%1):((t/1800)%1);if(fb<.5){const q=Math.min(1,fb/.25),L=10+q*40;g.save();g.translate(14,2+jaw*6);g.rotate(jaw*.6);const fg=g.createLinearGradient(0,0,L,0);fg.addColorStop(0,'rgba(255,250,210,.95)');fg.addColorStop(.35,'rgba(255,190,60,.9)');fg.addColorStop(1,'rgba(255,70,20,0)');g.fillStyle=fg;g.beginPath();g.moveTo(0,-1.5);for(let k=0;k<=8;k++){const x=L*k/8;g.lineTo(x,-1.5-x*.22-Math.sin(t/40+k)*1.4)}for(let k=8;k>=0;k--){const x=L*k/8;g.lineTo(x,1.5+x*.22+Math.sin(t/50+k)*1.4)}g.closePath();g.globalCompositeOperation='lighter';g.fill();g.restore()}
 else{for(let i=0;i<2;i++){const p=(t/900+i*.5)%1;g.globalAlpha=(1-p)*.5;g.fillStyle='#6a6060';g.beginPath();g.arc(19+p*6,-4-p*10,1.2+p*2.4,0,7);g.fill()}g.globalAlpha=1}
 if(rage){g.globalCompositeOperation='lighter';cGlow(6,-4.6,8,'255,60,40',.6+.3*br);g.globalCompositeOperation='source-over'}g.restore();
 for(let i=0;i<10;i++){const p=(t/1600+i/10)%1;g.globalAlpha=(1-p)*.9;g.fillStyle=i%3?CR:'#ffe9a0';g.fillRect(Math.sin(i*2.7+t/700)*34-1,-6-p*80,1.6,1.6)}g.globalAlpha=1;g.restore()}
