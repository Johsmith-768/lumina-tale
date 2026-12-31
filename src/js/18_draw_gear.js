/* ---------- shields on the character: small buckler on the off-hand (style A) ---------- */
const SHV={guard:'w',bshield:'k',dshield:'d',kshield:'K',stshield:'S',xs_abyss:'A',xs_coni:'B',xs_aseraph:'C',xs_waste:'D',xs_void:'E',xs_chrono:'F',xs_bone:'G',xs_valk:'H',xs_plague:'I',xs_shogun:'J'},SDRE=/^[wkdA-JKMNOS]\d{1,2}$/;
function arOf(p){if(!p||!p.eq||!Array.isArray(p.inv))return 0;let m=99;for(const sl of['armor','garment','shoes']){const u=p.eq[sl],x=u&&p.inv.find(y=>y&&y.u===u);if(!x)return 0;m=Math.min(m,x.r|0)}return m===99?0:cl(m,0,10)}
const weOf=e=>WEP[e]?e:'';
function shOf(p){const u=p&&p.eq&&p.eq.shield;if(!u||!Array.isArray(p.inv))return'';const x=p.inv.find(y=>y&&y.u===u);if(!x||!IT[x.id])return'';return(SHV[x.id]||'k')+cl(x.r|0,0,10)}
/* v0.8.26 refine visuals: hat +7..9 glow, +10 rainbow halo behind head + front sparks; shield +9 sheen, +10 rainbow sparks */
function hatGlowOn(l,t){if(l>=7&&l<10&&GFX>0)glowOn(l,t,8)}
const HALOC={};function haloSpr(b){let c=HALOC[b];if(c)return c;c=HALOC[b]=document.createElement('canvas');c.width=c.height=216;const x=c.getContext('2d');x.translate(108,108);x.scale(3,3);const N=14;
 for(let i=0;i<N;i++){const a=i/N*6.283,long=i%2===0,len=long?33:23,w=long?3.4:2.4,[r,g2,bb]=hsl2((i*360/N+b*15)%360,1,.58),al=long?.62:.48;x.save();x.rotate(a);const gr=x.createLinearGradient(0,-9,0,-len);gr.addColorStop(0,`rgba(${r},${g2},${bb},${al})`);gr.addColorStop(1,`rgba(${r},${g2},${bb},0)`);x.fillStyle=gr;x.beginPath();x.moveTo(-1,-9);x.lineTo(-w,-len);x.lineTo(w,-len);x.lineTo(1,-9);x.closePath();x.fill();x.restore()}return c}
function hatHalo(l,t){if(!(l>=10)||GFX<1)return;emiPush({k:'halo',l});const cy=-43;g.save();g.translate(0,cy);g.globalCompositeOperation='lighter';
 const [r0,g0,b0]=hsl2((t/hT(8,360))%360,1,.78),ga=g.globalAlpha;g.globalAlpha=ga*.32;g.drawImage(emiSpr([r0,g0,b0]),-24,-24,48,48);g.globalAlpha=ga;
 g.globalCompositeOperation='source-over';g.rotate(t/hT(2600));const sc=1+.07*Math.sin(t/hT(380));g.drawImage(haloSpr(Math.floor(((t/hT(6,360))%360)/15)),-36*sc,-36*sc,72*sc,72*sc);
 g.rotate(-t/hT(2600));g.lineWidth=1.2;g.strokeStyle=`rgba(${r0},${g0},${b0},${.35+.15*Math.sin(t/hT(400))})`;g.beginPath();g.arc(0,0,15.5,0,7);g.stroke();
 for(let i=0;i<5;i++){const p=((t/hT(1600,1))+i/5)%1,a=i*1.256+t/hT(1900),d=14+p*20,s=.8+1.6*(1-p),[r,g2,b]=hsl2((i*72+t/hT(6,360))%360,1,.72);g.globalAlpha=ga*(1-p);g.fillStyle=`rgb(${r},${g2},${b})`;const x=Math.cos(a)*d,y=Math.sin(a)*d;g.fillRect(x-s,y-.5,s*2,1);g.fillRect(x-.5,y-s,1,s*2)}
 g.restore()}
function hatSparks(l,t){if(!(l>=10)||GFX<1)return;g.save();g.globalCompositeOperation='lighter';
 for(let i=0;i<5;i++){const P=820+i*90,u=t/P+i*.37,k=Math.floor(u),p=u-k,h=Math.sin((k+1)*12.9898+i*78.233)*43758.5453,f=h-Math.floor(h),h2=Math.sin((k+1)*39.346+i*11.135)*24634.634,f2=h2-Math.floor(h2);
  const x=-11+f*22,y=-61+f2*15,q=Math.sin(p*Math.PI),rr=.6+q*2.6;if(q<.05)continue;const [cr,cg2,cb]=hsl2((i*72+t/hT(7,360))%360,1,.66);
  g.globalAlpha=q;g.fillStyle=`rgb(${cr},${cg2},${cb})`;g.beginPath();g.moveTo(x,y-rr*1.6);g.lineTo(x+rr*.32,y);g.lineTo(x,y+rr*1.6);g.lineTo(x-rr*.32,y);g.closePath();g.fill();
  g.beginPath();g.moveTo(x-rr*1.6,y);g.lineTo(x,y+rr*.32);g.lineTo(x+rr*1.6,y);g.lineTo(x,y-rr*.32);g.closePath();g.fill();
  g.fillStyle='#fff';g.beginPath();g.arc(x,y,.5+q*.7,0,7);g.fill()}
 g.restore()}
function shSheen(r,t){if(r<9||GFX<1)return;g.save();g.beginPath();g.ellipse(0,1,7.5,9.5,0,0,7);g.clip();g.globalCompositeOperation='lighter';const q=((t/hT(1100,1))%1)*2-1,x=q*18;const gr=g.createLinearGradient(x-6,-6,x+6,6);gr.addColorStop(0,'rgba(255,255,255,0)');gr.addColorStop(.5,'rgba(255,255,255,.6)');gr.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=gr;g.fillRect(-14,-14,28,28);g.restore()}
function shSparks(r,t){if(r<10||GFX<1)return;g.save();g.globalCompositeOperation='lighter';for(let i=0;i<6;i++){const ph=i/6*6.283+t/hT(700),q=(Math.sin(t/hT(230)+i*1.9)+1)/2,x=Math.cos(ph)*13,y=Math.sin(ph)*14,rr=1.2+q*1.8;const [cr,cg2,cb]=hsl2((i*60+t/hT(8,360))%360,1,.65);g.globalAlpha=.4+.6*q;g.fillStyle=`rgb(${cr},${cg2},${cb})`;g.beginPath();g.moveTo(x,y-rr*1.5);g.lineTo(x+rr*.35,y);g.lineTo(x,y+rr*1.5);g.lineTo(x-rr*.35,y);g.closePath();g.fill();g.beginPath();g.moveTo(x-rr*1.5,y);g.lineTo(x,y+rr*.35);g.lineTo(x+rr*1.5,y);g.lineTo(x,y-rr*.35);g.closePath();g.fill()}g.restore()}
const hrfOf=p=>{const u=p&&p.eq&&p.eq.head;if(!u||!Array.isArray(p.inv))return 0;const x=p.inv.find(y=>y&&y.u===u);return x&&IT[x.id]&&IT[x.id].hv?cl(x.r|0,0,10):0};
/* v0.8.27: 10 helmet + 10 shield sets (HY drawn by drawHeadNew, SHY by cShield) */
function rsGlow(col,b){if(GFX>0){g.shadowColor=col;g.shadowBlur=b}}
function rsNo(){g.shadowBlur=0}
const HY={
 abyss(t){const p=.6+.4*Math.sin(t/260);
  if(GFX>0)for(let i=0;i<4;i++){const q=((t/1600)+i/4)%1;g.fillStyle=`rgba(20,16,24,${.35*(1-q)})`;g.beginPath();g.arc(-8+Math.sin(i*2+t/500)*3-q*4,-56-q*12,3+q*4,0,7);g.fill()}
  for(const[x,y,a]of[[-12.8,-44,Math.PI],[-12,-53,Math.PI*1.2],[13.4,-44,0],[12.4,-53,-.25],[0,-64,-Math.PI/2]]){g.save();g.translate(x,y);g.rotate(a);g.beginPath();g.moveTo(0,-1.8);g.lineTo(5,0);g.lineTo(0,1.8);g.closePath();hS('#4a4a55',0,-2,5,2,.8);g.restore()}
  g.beginPath();g.moveTo(-12.4,-31);g.lineTo(-13,-46);g.quadraticCurveTo(-12,-57,0,-64);g.quadraticCurveTo(12,-57,13.4,-46);g.lineTo(13,-31);g.quadraticCurveTo(0,-27.5,-12.4,-31);g.closePath();
  const gr=g.createLinearGradient(-12,-64,12,-28);gr.addColorStop(0,'#5a5a66');gr.addColorStop(1,'#15151a');g.fillStyle=gr;g.fill();g.lineWidth=1.2;g.strokeStyle=OL;g.stroke();
  g.strokeStyle='rgba(255,255,255,.18)';g.lineWidth=1;g.beginPath();g.moveTo(-1,-62);g.quadraticCurveTo(-3,-55,-2,-46);g.stroke();
  cP(-2.5,-45,14,12,2);g.fillStyle='#08080b';g.fill();g.lineWidth=.8;g.strokeStyle=OL;g.stroke();
  rsGlow('#ff2020',6*p);g.fillStyle=`rgba(255,${40+40*p},40,1)`;el(2.2,-40.5,1.6,.9);el(7.6,-40.5,1.6,.9);rsNo();
  g.strokeStyle='#62626e';g.lineWidth=1.1;for(const x of[-.2,2.6,5.2,7.8,10.4]){g.beginPath();g.moveTo(x,-45);g.lineTo(x,-33);g.stroke()}
  rsGlow('#ff2a2a',5*p);g.strokeStyle=`rgba(255,60,50,${.6+.4*p})`;g.lineWidth=.8;g.beginPath();
  g.moveTo(-1,-52);g.lineTo(-1,-48.5);g.moveTo(-2,-51);g.lineTo(0,-50);g.moveTo(3,-52.5);g.lineTo(3,-48.5);g.lineTo(4.6,-50);g.moveTo(7,-52);g.lineTo(7,-48.5);g.moveTo(7,-52);g.lineTo(8.6,-50.5);g.lineTo(7,-50);g.stroke();rsNo()},
 coni(t){const p=.6+.4*Math.sin(t/300);
  g.beginPath();g.arc(0,-44,12.3,Math.PI*.55,Math.PI*2.1);g.closePath();hS('#4c535e',-12,-57,12,-32);g.strokeStyle='rgba(255,255,255,.12)';g.lineWidth=.5;for(let k=-10;k<4;k+=2.2){g.beginPath();g.moveTo(k,-56);g.lineTo(k-4,-33);g.stroke()}
  for(const[hx,s,c]of[[-1.5,-1,'#c99a24'],[8,1,'#f2c33a']]){g.beginPath();g.moveTo(hx-2.8,-50.5);g.quadraticCurveTo(hx-2.4+s*1.6,-58,hx+s*5.5,-62.5);g.quadraticCurveTo(hx+3+s*1.6,-57,hx+2.8,-51);g.closePath();hS(c,hx-4,-63,hx+4,-50,.9);g.strokeStyle='rgba(120,80,10,.5)';g.lineWidth=.5;g.beginPath();g.moveTo(hx-1.6+s*.6,-54);g.lineTo(hx+1.8+s*.6,-54.4);g.moveTo(hx-1+s*1.4,-57);g.lineTo(hx+1.6+s*1.4,-57.3);g.stroke()}
  g.beginPath();g.moveTo(-3,-50);g.quadraticCurveTo(4,-55,12,-49);g.quadraticCurveTo(13.5,-40,11.5,-33);g.quadraticCurveTo(5,-27.5,-1,-31);g.quadraticCurveTo(-4,-40,-3,-50);g.closePath();
  const gr=g.createLinearGradient(-3,-54,12,-28);gr.addColorStop(0,'#f2f5fa');gr.addColorStop(1,'#8a93a3');g.fillStyle=gr;g.fill();g.lineWidth=1.1;g.strokeStyle=OL;g.stroke();
  g.fillStyle='#5a6270';for(const sx of[0,1]){const x=sx?7.6:1.6;g.beginPath();g.moveTo(x-3.4,-45.5);g.lineTo(x+2.8,-43.6+(sx?-.2:0));g.lineTo(x+2.6,-42.4);g.lineTo(x-3,-43.6);g.closePath();g.fill()}
  for(const x of[1.8,7.6]){g.fillStyle='#0b1018';el(x,-40.4,2.3,1.4);rsGlow('#39e6ff',7*p);g.fillStyle=`rgb(${120+80*p|0},240,255)`;el(x+.3,-40.5,1.2,.7);rsNo()}
  g.beginPath();g.moveTo(-.5,-35.6);g.quadraticCurveTo(5,-38,10.6,-35.8);g.quadraticCurveTo(5.5,-30.5,-.5,-35.6);g.closePath();g.fillStyle='#1a1418';g.fill();
  g.fillStyle='#f2c33a';for(const x of[1.4,9]){g.beginPath();g.moveTo(x-.9,-36.6);g.lineTo(x,-33.4);g.lineTo(x+.9,-36.6);g.fill()}g.fillStyle='#e8e2d0';for(let x=2.6;x<8.4;x+=1.4)g.fillRect(x,-36.4,1,1.2);
  g.strokeStyle='#3a4250';g.lineWidth=.6;for(const y of[-38,-36.5]){g.beginPath();g.moveTo(10.8,y);g.lineTo(12.6,y+.4);g.stroke()}g.fillStyle='rgba(255,255,255,.55)';el(1,-48,3,1)},
 aseraph(t){const by=-66+Math.sin(t/520)*1.2;
  g.beginPath();g.ellipse(0,by,8.5,2.4,0,0,7);g.lineWidth=3.2;g.strokeStyle=OL;g.stroke();rsGlow('#ffe68a',6);g.lineWidth=2;g.strokeStyle='#ffe07a';g.stroke();rsNo();
  for(const sx of[-1,1]){g.save();g.translate(sx*11.5,-47);g.rotate(sx*-.15+Math.sin(t/320+sx)*.06);for(let k=0;k<4;k++){const L=12-k*2.4,a=-.35-k*.3;g.save();g.rotate(sx*a);g.beginPath();g.moveTo(0,0);g.quadraticCurveTo(sx*L*.45,-L*.6-1,sx*L,-L*.25);g.quadraticCurveTo(sx*L*.55,1.6,0,1.8);g.closePath();hS(k?'#eef2fa':'#ffffff',0,-L,sx*L,1,.8);g.restore()}g.restore()}
  g.beginPath();g.moveTo(-12.4,-31);g.lineTo(-12.8,-46);g.quadraticCurveTo(-11,-57,0,-58);g.quadraticCurveTo(11,-57,12.8,-46);g.lineTo(12.4,-31);g.quadraticCurveTo(0,-28,-12.4,-31);g.closePath();hS('#f6f4ee',-12,-58,12,-30);
  g.beginPath();g.moveTo(-1.5,-52);g.lineTo(5,-56);g.lineTo(11.5,-52);g.lineTo(11,-40);g.lineTo(5,-29);g.lineTo(-1,-40);g.closePath();const gr=g.createLinearGradient(-1,-56,11,-29);gr.addColorStop(0,'#ffe98a');gr.addColorStop(.5,'#e8b22c');gr.addColorStop(1,'#a8721a');g.fillStyle=gr;g.fill();g.lineWidth=1.1;g.strokeStyle=OL;g.stroke();
  g.fillStyle='rgba(255,255,255,.45)';g.beginPath();g.moveTo(5,-56);g.lineTo(-1.5,-52);g.lineTo(-1,-40);g.lineTo(5,-33);g.closePath();g.fill();g.strokeStyle='rgba(120,70,10,.6)';g.lineWidth=.6;g.beginPath();g.moveTo(5,-56);g.lineTo(5,-29);g.moveTo(-1,-44);g.lineTo(11,-44);g.stroke();hSpark(9,-53,2.2,t,0)},
 waste(t){g.strokeStyle='#8a8478';g.lineWidth=.9;for(const sx of[-1,1]){g.beginPath();for(let k=0;k<5;k++){const x=sx*12.4+sx*Math.sin(k)*.6,y=-44+k*2.4;g.moveTo(x+1,y);g.ellipse(x,y,1,1.3,0,0,7)}g.stroke()}
  for(const[sx,c]of[[-1,'#cbb894'],[1,'#e8d8b4']]){g.beginPath();g.moveTo(sx*10,-51);g.bezierCurveTo(sx*17,-52,sx*20,-58,sx*17,-63);g.bezierCurveTo(sx*17,-58,sx*14,-55,sx*10.5,-47);g.closePath();hS(c,sx*10,-63,sx*20,-47,.9)}
  g.beginPath();g.arc(0,-46,12.4,Math.PI*1.02,Math.PI*1.98);g.closePath();hS('#8a5232',-12,-59,12,-46);g.fillStyle='rgba(60,30,15,.5)';for(const[x,y,r]of[[-6,-52,1.6],[3,-55,1.1],[7,-50,1.4],[-2,-49,.9]]){g.beginPath();g.arc(x,y,r,0,7);g.fill()}
  cP(-12.6,-48,25.4,2.8,1);hS('#5a3a22',-12,-48,12,-45,.8);for(const x of[1,7.4]){g.beginPath();g.arc(x,-50.5,2.8,0,7);hS('#6a6456',x-3,-53,x+3,-48,.9);g.beginPath();g.arc(x,-50.5,1.8,0,7);const gg=g.createLinearGradient(x-2,-52,x+2,-49);gg.addColorStop(0,'#cfe0d8');gg.addColorStop(1,'#5a7066');g.fillStyle=gg;g.fill()}
  g.strokeStyle='#4a4038';g.lineWidth=2.2;g.beginPath();g.moveTo(1,-31.5);g.bezierCurveTo(-6,-28,-12,-33,-10,-40);g.stroke();g.strokeStyle='#6e6256';g.lineWidth=1.2;g.setLineDash([.8,.9]);g.stroke();g.setLineDash([]);
  g.beginPath();g.moveTo(-.5,-37.5);g.quadraticCurveTo(5,-39.5,11.5,-37);g.quadraticCurveTo(12.5,-31,6,-29);g.quadraticCurveTo(0,-30,-.5,-37.5);g.closePath();hS('#5a554c',-1,-40,12,-29);
  g.beginPath();g.arc(6.2,-32.6,3.1,0,7);hS('#3e3a34',3,-36,9,-29,.9);g.strokeStyle='#8a8070';g.lineWidth=.5;for(let a=0;a<6;a++){g.beginPath();g.moveTo(6.2,-32.6);g.lineTo(6.2+Math.cos(a)*2.6,-32.6+Math.sin(a)*2.6);g.stroke()}g.fillStyle='#8a8070';g.beginPath();g.arc(6.2,-32.6,.8,0,7);g.fill()},
 void(t){g.beginPath();g.arc(0,-43,14,0,7);const gr=g.createRadialGradient(-4,-50,2,0,-43,14);gr.addColorStop(0,'#5a5e6a');gr.addColorStop(1,'#14151a');g.fillStyle=gr;g.fill();g.lineWidth=1.2;g.strokeStyle=OL;g.stroke();
  for(const[x,w]of[[-9,6],[-2.5,6],[4,6]]){cP(x,-31.5,w,3.4,1.2);hS('#2a2c33',x,-31.5,x+w,-28,.8)}
  g.save();g.beginPath();g.ellipse(3,-43,9.4,9,0,0,7);g.clip();g.fillStyle='#06061a';g.fillRect(-8,-54,22,22);
  g.translate(3,-43);g.rotate(t/1400);g.globalCompositeOperation='lighter';for(let k=0;k<3;k++){g.rotate(2.09);const s=g.createLinearGradient(0,0,9,0);s.addColorStop(0,'rgba(180,120,255,.0)');s.addColorStop(.5,k?'rgba(120,140,255,.55)':'rgba(255,140,220,.5)');s.addColorStop(1,'rgba(80,60,200,0)');g.strokeStyle=s;g.lineWidth=2.4;g.beginPath();g.arc(0,0,4.5,0,2.6);g.stroke();g.lineWidth=1.4;g.beginPath();g.arc(1,0,7,0.4,2.2);g.stroke()}
  g.rotate(-t/700);g.fillStyle='#fff';for(let i=0;i<9;i++){const a=i*2.4,r=3+((i*37)%6);g.globalAlpha=.4+.6*((Math.sin(t/200+i)+1)/2);g.fillRect(Math.cos(a)*r,Math.sin(a)*r,.6,.6)}g.globalAlpha=1;g.globalCompositeOperation='source-over';
  g.beginPath();g.arc(0,0,2.6,0,7);g.fillStyle='#000';g.fill();g.strokeStyle='rgba(255,210,160,.85)';g.lineWidth=.6;g.beginPath();g.ellipse(0,0,3.6,1.3,.3,0,7);g.stroke();g.restore();
  g.beginPath();g.ellipse(3,-43,9.4,9,0,0,7);g.lineWidth=1.6;g.strokeStyle='#0c0d10';g.stroke();g.fillStyle='rgba(255,255,255,.3)';g.beginPath();g.ellipse(-1,-48,2.6,1.1,-.6,0,7);g.fill();
  for(const y of[-48,-38]){g.fillStyle='#7af';g.globalAlpha=.5+.5*Math.sin(t/300+y);g.beginPath();g.arc(-11.5,y,.9,0,7);g.fill()}g.globalAlpha=1},
 chrono(t){g.beginPath();g.moveTo(-12.4,-30);g.lineTo(-12.8,-46);g.quadraticCurveTo(-11,-57.5,0,-57.5);g.quadraticCurveTo(11,-57.5,12.8,-46);g.lineTo(12.4,-36);g.quadraticCurveTo(10,-33,8,-30);g.quadraticCurveTo(0,-29,-12.4,-30);g.closePath();hS('#7a4a2a',-12,-58,12,-29);
  g.strokeStyle='rgba(40,20,10,.5)';g.lineWidth=.6;g.setLineDash([1,1]);g.beginPath();g.moveTo(-2,-57);g.quadraticCurveTo(-4,-45,-3,-30);g.stroke();g.setLineDash([]);
  g.fillStyle='rgba(30,15,5,.35)';g.beginPath();g.ellipse(4,-37,6.6,5,0,0,7);g.fill();
  cP(-1.2,-57.5,3,13,1);hS('#c9952e',-1,-58,2,-44,.8);g.fillStyle='#ffe08a';for(const y of[-55,-50.5,-47])el(.3,y,.6,.6);
  cP(-12.8,-46.5,25.6,2.4,1);hS('#b07a26',-12,-46,12,-44,.8);
  g.beginPath();g.arc(-.8,-41,3.6,0,7);hS('#c9952e',-4,-45,3,-37,.9);g.beginPath();g.arc(-.8,-41,2.5,0,7);g.fillStyle='rgba(170,220,255,.45)';g.fill();
  g.save();g.translate(14,-41.5);cP(-2,-1.9,6,3.8,1);hS('#a8771e',-2,-2,4,2,.8);g.beginPath();g.arc(4.6,0,2,0,7);hS('#6a4a14',3,-2,7,2,.8);g.beginPath();g.arc(4.6,0,1.2,0,7);g.fillStyle='#1a2a3a';g.fill();g.fillStyle='#fff';el(4.2,-.4,.4,.4);g.restore();
  g.beginPath();g.arc(6.6,-41.4,4.6,0,7);hS('#e2b04a',2,-46,11,-37,1);g.beginPath();g.arc(6.6,-41.4,3.5,0,7);g.fillStyle='#fbf4e2';g.fill();g.strokeStyle='#5a4020';g.lineWidth=.4;for(let i=0;i<12;i++){const a=i/12*6.283;g.beginPath();g.moveTo(6.6+Math.cos(a)*3,-41.4+Math.sin(a)*3);g.lineTo(6.6+Math.cos(a)*3.4,-41.4+Math.sin(a)*3.4);g.stroke()}
  g.lineWidth=.6;g.strokeStyle='#2a1a10';const a1=t/400,a2=t/4800;g.beginPath();g.moveTo(6.6,-41.4);g.lineTo(6.6+Math.sin(a1)*2.8,-41.4-Math.cos(a1)*2.8);g.moveTo(6.6,-41.4);g.lineTo(6.6+Math.sin(a2)*1.8,-41.4-Math.cos(a2)*1.8);g.stroke()},
 bone(t){const p=.55+.45*Math.sin(t/240);
  for(const[sx,c,hy]of[[-1,'#cbbd9c',-53],[1,'#eadcbc',-54]]){const ox=sx<0?-6:5;g.beginPath();g.moveTo(ox-4,hy+2);g.bezierCurveTo(ox-4.5,hy-9,ox-9,hy-14,ox-15,hy-13);g.bezierCurveTo(ox-10.5,hy-10,ox-6.5,hy-5,ox+3.6,hy+.5);g.closePath();hS(c,ox-14,hy-13,ox+3,hy+2,1)}
  g.beginPath();g.moveTo(-12.6,-44);g.quadraticCurveTo(-12,-57,0,-58.5);g.quadraticCurveTo(12,-57,14,-46);g.lineTo(13.5,-44.5);g.quadraticCurveTo(0,-47.5,-12.6,-44);g.closePath();hS('#e6d8b8',-12,-58,14,-44);
  g.fillStyle='rgba(120,100,70,.35)';el(-6,-53,3,1.4);el(5,-55,2.2,1);
  for(const x of[1,8]){g.beginPath();g.ellipse(x,-50,2.4,1.8,x<4?.3:-.3,0,7);g.fillStyle='#2a1a12';g.fill();rsGlow('#ff7a1a',6*p);g.fillStyle=`rgb(255,${120+80*p|0},40)`;el(x,-50,1.1,.8);rsNo()}
  rsGlow('#ff5a10',4*p);g.strokeStyle=`rgba(255,${110+60*p|0},30,.9)`;g.lineWidth=.6;g.beginPath();g.moveTo(-8,-55);g.lineTo(-5,-52);g.lineTo(-6,-49);g.moveTo(10,-55.5);g.lineTo(11.5,-51);g.moveTo(3,-57);g.lineTo(4.2,-54.6);g.lineTo(3.4,-53);g.stroke();rsNo();
  for(const[x,s,c]of[[-3,-1,'#d8c8a4'],[11,1,'#f2e6c8']]){g.beginPath();g.moveTo(x-1.6,-45.5);g.quadraticCurveTo(x+s*1.2,-38,x+s*-1,-31.5);g.quadraticCurveTo(x+s*2.6,-38,x+1.8,-45.8);g.closePath();hS(c,x-2,-46,x+3,-31,.8)}
  g.fillStyle='#f6eed8';for(const x of[2,5,8]){g.beginPath();g.moveTo(x-1,-45.2);g.lineTo(x,-42.8);g.lineTo(x+1,-45.4);g.fill()}},
 valk(t){g.beginPath();g.moveTo(-12.6,-31);g.lineTo(-13,-46);g.quadraticCurveTo(-11.5,-58,1,-58);g.quadraticCurveTo(12,-57,13.4,-46);g.lineTo(13,-33);g.quadraticCurveTo(0,-28,-12.6,-31);g.closePath();hS('#e9eef3',-12,-58,13,-29);
  g.strokeStyle='#2bb5c8';g.lineWidth=1.2;g.beginPath();g.moveTo(-4,-57);g.lineTo(-6,-46);g.lineTo(-11,-40);g.stroke();
  cP(-12.5,-44,5.6,9,2);hS('#9aa6b4',-12,-44,-7,-35,.8);g.fillStyle='#2bb5c8';g.fillRect(-11,-42,2.6,1);g.fillRect(-11,-39.5,2.6,1);
  g.strokeStyle='#6a7480';g.lineWidth=.8;g.beginPath();g.moveTo(-10,-44);g.lineTo(-11.5,-60);g.stroke();g.fillStyle='#ff5a5a';g.globalAlpha=.5+.5*Math.sin(t/250);g.beginPath();g.arc(-11.5,-60.4,.9,0,7);g.fill();g.globalAlpha=1;
  g.beginPath();g.moveTo(-2.4,-45.5);g.lineTo(11.6,-46.5);g.quadraticCurveTo(13.6,-41,11.4,-36);g.lineTo(2,-35.4);g.quadraticCurveTo(-3,-39,-2.4,-45.5);g.closePath();const gr=g.createLinearGradient(-2,-47,12,-35);gr.addColorStop(0,'#bff6ff');gr.addColorStop(.45,'#28b8d6');gr.addColorStop(1,'#0c4a6a');g.fillStyle=gr;g.fill();g.lineWidth=1.1;g.strokeStyle=OL;g.stroke();
  g.fillStyle='rgba(255,255,255,.65)';g.beginPath();g.moveTo(0,-44.6);g.lineTo(5,-45);g.lineTo(1.4,-38);g.closePath();g.fill();
  cP(1,-34.5,10,3.6,1.4);hS('#c8d0da',1,-34.5,11,-31,.8);g.fillStyle='#6a7480';for(const x of[3,5,7,9])g.fillRect(x,-33.6,.7,1.8)},
 plague(t){const p=.6+.4*Math.sin(t/300);
  g.beginPath();g.moveTo(-3,-46);g.quadraticCurveTo(4,-50,11.4,-45);g.quadraticCurveTo(12.4,-38,9,-34.4);g.bezierCurveTo(14,-34,19,-32,22,-27.5);g.bezierCurveTo(17,-28,12,-29.4,6,-30.6);g.quadraticCurveTo(-1,-32,-2.6,-38);g.closePath();
  const gr=g.createLinearGradient(-3,-48,20,-28);gr.addColorStop(0,'#5e6066');gr.addColorStop(1,'#26272c');g.fillStyle=gr;g.fill();g.lineWidth=1.1;g.strokeStyle=OL;g.stroke();
  g.strokeStyle='rgba(255,255,255,.2)';g.lineWidth=.6;g.beginPath();g.moveTo(9,-33.6);g.bezierCurveTo(14,-33,18,-31,21,-28.2);g.stroke();g.strokeStyle='rgba(0,0,0,.35)';g.beginPath();g.moveTo(10.5,-32);g.lineTo(11,-30.2);g.moveTo(14,-31);g.lineTo(14.3,-29.4);g.stroke();
  for(const x of[1.2,7.4]){g.beginPath();g.arc(x,-41,2.7,0,7);hS('#8a8a92',x-3,-44,x+3,-38,.9);g.beginPath();g.arc(x,-41,1.9,0,7);rsGlow('#4aff8a',6*p);g.fillStyle=`rgb(${60+40*p|0},${200+40*p|0},110)`;g.fill();rsNo();g.fillStyle='rgba(255,255,255,.6)';el(x-.6,-41.8,.6,.5)}
  g.beginPath();g.ellipse(0,-49.5,16,3.6,0,0,7);hS('#2a2a30',-16,-53,16,-46);cP(-9,-67,18,18,1.5);hS('#34343c',-9,-67,9,-49);g.beginPath();g.ellipse(0,-67,9,2,0,0,7);hS('#45454e',-9,-69,9,-65,.8);
  cP(-9,-54.5,18,3.2,.6);hS('#6a4a2a',-9,-55,9,-51,.7);g.fillStyle='#b89a5a';g.fillRect(3,-54.4,2.4,3);
  for(const x of[-5.5,5.5]){cP(x-1.4,-61,2.8,6.6,1);hS('#a0a8b0',x-1.4,-61,x+1.4,-54,.6);rsGlow('#4aff8a',5*p);g.fillStyle=`rgba(90,255,140,${.7+.3*p})`;g.fillRect(x-.8,-59,1.6,4);rsNo();g.fillStyle='#6a6a72';g.fillRect(x-1.2,-62,2.4,1.4)}},
 shogun(t){g.beginPath();g.moveTo(-13,-46);g.quadraticCurveTo(-16,-38,-13,-31);g.lineTo(-3,-31.5);g.lineTo(-3,-46);g.closePath();hS('#b02a26',-16,-46,-3,-31,.9);g.strokeStyle='#1a1418';g.lineWidth=.7;for(const y of[-42.5,-39,-35.5]){g.beginPath();g.moveTo(-14.4,y);g.lineTo(-3,y);g.stroke()}g.fillStyle='#e8c060';for(const y of[-44,-40.6,-37.2,-33.8])for(const x of[-12,-8.5,-5])el(x,y,.35,.35);
  for(const sx of[-1,1]){g.beginPath();g.moveTo(sx*11,-47);g.lineTo(sx*16,-51);g.lineTo(sx*16.4,-44);g.lineTo(sx*12,-43);g.closePath();hS('#b02a26',sx*11,-51,sx*16,-43,.8)}
  g.beginPath();g.arc(0,-46,12.6,Math.PI*1.02,Math.PI*1.98);g.closePath();hS('#2b2a33',-12,-59,12,-46);g.strokeStyle='rgba(255,255,255,.22)';g.lineWidth=.5;for(let a=1.15;a<1.95;a+=.1){g.beginPath();g.moveTo(Math.cos(Math.PI*a)*12.2,-46+Math.sin(Math.PI*a)*12.2);g.lineTo(0,-58.4);g.stroke()}
  cP(-12.8,-48,25.6,2.6,1);hS('#c9952e',-12,-48,12,-45,.8);
  g.beginPath();g.moveTo(1,-55);g.bezierCurveTo(-4,-58,-7,-64,-6,-70);g.bezierCurveTo(-3.6,-64,-1,-60.5,4,-58.6);g.bezierCurveTo(9,-60.5,11.6,-64,14,-70);g.bezierCurveTo(15,-64,12,-58,7,-55);g.closePath();const gr=g.createLinearGradient(-6,-70,14,-55);gr.addColorStop(0,'#ffe98a');gr.addColorStop(1,'#c08a1c');g.fillStyle=gr;g.fill();g.lineWidth=1;g.strokeStyle=OL;g.stroke();g.beginPath();g.arc(4,-55.4,1.8,0,7);hS('#f2c33a',2,-57,6,-53,.7);
  g.beginPath();g.moveTo(-.5,-38);g.quadraticCurveTo(5.5,-40.5,12,-38);g.quadraticCurveTo(12.6,-31.5,7,-29.6);g.quadraticCurveTo(0,-30,-.5,-38);g.closePath();hS('#c22a26',-1,-41,12,-29);
  g.fillStyle='#1a1012';g.beginPath();g.moveTo(1.6,-34.6);g.quadraticCurveTo(6,-36.2,10.6,-34.8);g.quadraticCurveTo(6,-31.4,1.6,-34.6);g.fill();g.fillStyle='#fff';for(let x=2.6;x<10;x+=1.5){g.fillRect(x,-35.4,1,1)}g.fillStyle='#f6eed8';g.beginPath();g.moveTo(2.4,-35);g.lineTo(3.1,-33);g.lineTo(3.8,-35);g.fill();
  g.strokeStyle='rgba(60,0,0,.6)';g.lineWidth=.5;g.beginPath();g.moveTo(5,-38.4);g.quadraticCurveTo(6.6,-37.4,7.6,-36.4);g.stroke();g.strokeStyle='#d63848';g.lineWidth=.9;g.beginPath();g.moveTo(-1,-34);g.quadraticCurveTo(-2.5,-31,-1.5,-28);g.moveTo(-1.5,-31);g.lineTo(-3.6,-27.6);g.stroke()}
};
/* shields (centre 0,0, ~16x22) */
function syP(k){g.beginPath();if(k==='tower'){g.moveTo(-7.5,-10);g.lineTo(7.5,-10);g.lineTo(7.5,9);g.lineTo(0,12.5);g.lineTo(-7.5,9);g.closePath()}else if(k==='hex'){g.moveTo(-7,-10);g.lineTo(7,-10);g.lineTo(8.6,-2);g.lineTo(4.6,8);g.lineTo(0,11.5);g.lineTo(-4.6,8);g.lineTo(-8.6,-2);g.closePath()}
 else if(k==='kite'){g.moveTo(-7.5,-9);g.quadraticCurveTo(0,-11.5,7.5,-9);g.lineTo(7,0);g.quadraticCurveTo(5,7,0,12);g.quadraticCurveTo(-5,7,-7,0);g.closePath()}else if(k==='round')g.arc(0,0,9,0,7);else if(k==='rect'){if(g.roundRect)g.roundRect(-7.5,-11,15,22.5,2.5);else g.rect(-7.5,-11,15,22.5)}}
function syF(k,c0,c1){const gr=g.createLinearGradient(-8,-11,8,11);gr.addColorStop(0,c0);gr.addColorStop(1,c1);syP(k);g.fillStyle=gr;g.fill();g.shadowBlur=0;g.lineWidth=1.3;g.strokeStyle=OL;g.stroke()}
const SHY={
 A(t){const p=.6+.4*Math.sin(t/260);for(const[x,y,a]of[[-7.5,-6,Math.PI],[-7.5,3,Math.PI],[7.5,-6,0],[7.5,3,0],[-4,-10,-1.9],[4,-10,-1.25]]){g.save();g.translate(x,y);g.rotate(a);g.beginPath();g.moveTo(0,-1.5);g.lineTo(4,0);g.lineTo(0,1.5);g.closePath();hS('#4a4a55',0,-2,4,2,.7);g.restore()}
  syF('tower','#4a4a54','#141418');g.strokeStyle='#5c5c68';g.lineWidth=.8;g.beginPath();g.moveTo(0,-10);g.lineTo(0,12.5);g.stroke();
  rsGlow('#ff2020',5*p);g.strokeStyle=`rgba(255,${50+50*p|0},40,1)`;g.lineWidth=.8;g.beginPath();g.moveTo(-5,-7);g.lineTo(-5,-3.5);g.moveTo(-6,-6);g.lineTo(-4,-5.2);g.moveTo(-1.5,-7.2);g.lineTo(-1.5,-3.5);g.lineTo(0,-5);g.moveTo(2.6,-7);g.lineTo(2.6,-3.5);g.moveTo(2.6,-7);g.lineTo(4.4,-5.6);g.lineTo(2.6,-5);g.stroke();
  g.lineWidth=.6;g.strokeStyle=`rgba(255,40,30,${.5+.4*p})`;g.beginPath();g.moveTo(-4,0);g.lineTo(-2.5,3);g.lineTo(-3.6,6);g.moveTo(3,1);g.lineTo(4.5,4);g.lineTo(3.4,7.5);g.stroke();rsNo()},
 B(t){syF('hex','#2a2e36','#0c0e12');g.save();syP('hex');g.clip();g.strokeStyle='rgba(255,255,255,.06)';g.lineWidth=.5;for(let k=-14;k<14;k+=1.6){g.beginPath();g.moveTo(k,-12);g.lineTo(k+12,12);g.stroke()}g.restore();
  const p=.55+.45*Math.sin(t/300);rsGlow('#3ae0ff',5*p);g.strokeStyle=`rgba(90,230,255,${.65+.35*p})`;g.lineWidth=1;g.beginPath();const H=(cx,cy,r)=>{for(let i=0;i<6;i++){const a=Math.PI/6+i*Math.PI/3;g[i?'lineTo':'moveTo'](cx+Math.cos(a)*r,cy+Math.sin(a)*r)}g.closePath()};H(0,-4.5,3.4);H(0,2.4,3.4);g.moveTo(0,-11);g.lineTo(0,-7.9);g.moveTo(-2.9,-2.8);g.lineTo(-7,-4);g.moveTo(2.9,-2.8);g.lineTo(7,-4);g.moveTo(0,5.8);g.lineTo(0,11);g.stroke();rsNo();
  g.strokeStyle='#5aa8c8';g.lineWidth=.6;syP('hex');g.save();g.scale(.9,.9);g.stroke();g.restore()},
 C(t){for(const sx of[-1,1]){g.save();g.translate(sx*6,-8);for(let k=0;k<4;k++){g.save();g.rotate(sx*(-.7-k*.28));g.beginPath();g.moveTo(0,0);g.quadraticCurveTo(sx*4,-3,sx*(9-k*1.4),-1);g.quadraticCurveTo(sx*5,1.6,0,1.6);g.closePath();hS(k?'#eef2fa':'#fff',0,-3,sx*9,2,.7);g.restore()}g.restore()}
  syF('kite','#ffffff','#d6dce8');g.strokeStyle='#d9a520';g.lineWidth=.9;g.beginPath();g.moveTo(0,-10.4);g.lineTo(0,11.4);g.moveTo(-7,-3);g.quadraticCurveTo(0,-1,7,-3);g.moveTo(-6,4);g.quadraticCurveTo(0,1,6,4);g.stroke();g.save();g.scale(.86,.86);syP('kite');g.lineWidth=1;g.stroke();g.restore();
  g.beginPath();g.moveTo(0,-7);g.lineTo(3,-1);g.lineTo(0,6);g.lineTo(-3,-1);g.closePath();const gr=g.createLinearGradient(-3,-7,3,6);gr.addColorStop(0,'#fff3a0');gr.addColorStop(1,'#c08a1c');g.fillStyle=gr;g.fill();g.lineWidth=.8;g.strokeStyle=OL;g.stroke();g.fillStyle='rgba(255,255,255,.7)';g.beginPath();g.moveTo(0,-7);g.lineTo(-3,-1);g.lineTo(0,-1);g.closePath();g.fill()},
 D(t){g.save();g.rotate(t/2200);g.beginPath();for(let i=0;i<24;i++){const a=i/24*6.283;g.lineTo(Math.cos(a)*10,Math.sin(a)*10);g.lineTo(Math.cos(a+.13)*8.6,Math.sin(a+.13)*8.6)}g.closePath();const gr=g.createRadialGradient(-2,-2,1,0,0,10);gr.addColorStop(0,'#a8a29a');gr.addColorStop(1,'#6a4a32');g.fillStyle=gr;g.fill();g.lineWidth=1;g.strokeStyle=OL;g.stroke();
  g.fillStyle='rgba(140,70,30,.55)';for(const[x,y,r]of[[3,-4,2],[-4,3,1.6],[4,5,1.2],[-3,-5,1]]){g.beginPath();g.arc(x,y,r,0,7);g.fill()}g.restore();
  g.beginPath();g.arc(0,0,3.2,0,7);g.fillStyle='#7a7670';g.fill();g.strokeStyle=OL;g.lineWidth=.8;g.stroke();
  g.strokeStyle='#4a4640';g.lineWidth=1.6;g.setLineDash([1.2,.8]);g.beginPath();g.moveTo(-8,-8);g.lineTo(8,8);g.moveTo(8,-8);g.lineTo(-8,8);g.stroke();g.strokeStyle='#9a948a';g.lineWidth=.7;g.stroke();g.setLineDash([])},
 E(t){g.beginPath();g.arc(0,0,9.4,0,7);g.fillStyle='#22232a';g.fill();g.lineWidth=1.3;g.strokeStyle=OL;g.stroke();g.save();g.beginPath();g.arc(0,0,7.6,0,7);g.clip();g.fillStyle='#07061a';g.fillRect(-9,-9,18,18);g.rotate(t/1300);g.globalCompositeOperation='lighter';
  for(let k=0;k<3;k++){g.rotate(2.09);g.strokeStyle=k?'rgba(120,150,255,.55)':'rgba(255,140,220,.5)';g.lineWidth=2;g.beginPath();g.arc(0,0,3.6,0,2.6);g.stroke();g.lineWidth=1.2;g.beginPath();g.arc(.8,0,6,.4,2.2);g.stroke()}
  g.fillStyle='#fff';for(let i=0;i<10;i++){const a=i*2.4,r=2.6+((i*37)%5);g.globalAlpha=.4+.6*((Math.sin(t/200+i)+1)/2);g.fillRect(Math.cos(a)*r,Math.sin(a)*r,.55,.55)}g.globalAlpha=1;g.globalCompositeOperation='source-over';
  g.beginPath();g.arc(0,0,2.2,0,7);g.fillStyle='#000';g.fill();g.strokeStyle='rgba(255,210,160,.85)';g.lineWidth=.5;g.beginPath();g.ellipse(0,0,3.1,1.1,.3,0,7);g.stroke();g.restore();g.strokeStyle='#4a4c56';g.lineWidth=.8;g.beginPath();g.arc(0,0,8.4,0,7);g.stroke()},
 F(t){g.beginPath();g.arc(0,0,9.3,0,7);const gr=g.createRadialGradient(-3,-3,1,0,0,10);gr.addColorStop(0,'#f2c46a');gr.addColorStop(1,'#8a5a1c');g.fillStyle=gr;g.fill();g.lineWidth=1.3;g.strokeStyle=OL;g.stroke();g.beginPath();g.arc(0,0,7.8,0,7);g.fillStyle='#5a3a1a';g.fill();
  const gear=(x,y,r,n,a,c)=>{g.save();g.translate(x,y);g.rotate(a);g.beginPath();for(let i=0;i<n*2;i++){const q=i/(n*2)*6.283,rr=i%2?r:r*.78;g.lineTo(Math.cos(q)*rr,Math.sin(q)*rr)}g.closePath();g.fillStyle=c;g.fill();g.strokeStyle='rgba(40,20,5,.8)';g.lineWidth=.5;g.stroke();g.beginPath();g.arc(0,0,r*.3,0,7);g.fillStyle='#5a3a1a';g.fill();g.restore()};
  gear(-2.6,2.6,3.6,8,t/900,'#d9a53a');gear(3.4,2.4,2.6,6,-t/650,'#c08a2c');gear(.6,-1,2,6,t/500,'#e8bc5a');
  g.beginPath();g.arc(-2.4,-3.8,2.8,0,7);g.fillStyle='#fbf4e2';g.fill();g.strokeStyle='#8a5a1c';g.lineWidth=.6;g.stroke();g.strokeStyle='#2a1a10';g.lineWidth=.5;g.beginPath();g.moveTo(-2.4,-3.8);g.lineTo(-2.4+Math.sin(t/400)*2.2,-3.8-Math.cos(t/400)*2.2);g.moveTo(-2.4,-3.8);g.lineTo(-2.4+1.3,-3.8);g.stroke();
  g.fillStyle='#e8c060';for(let i=0;i<10;i++){const a=i/10*6.283;g.beginPath();g.arc(Math.cos(a)*8.55,Math.sin(a)*8.55,.45,0,7);g.fill()}},
 G(t){const p=.55+.45*Math.sin(t/240);for(const sx of[-1,1]){g.beginPath();g.moveTo(sx*4,-7);g.bezierCurveTo(sx*8,-11,sx*10,-14,sx*8,-17);g.bezierCurveTo(sx*10,-12,sx*9,-8,sx*7,-4);g.closePath();hS(sx<0?'#d2c4a0':'#eadcbc',sx*4,-17,sx*10,-4,.8)}
  g.beginPath();g.moveTo(-7.5,-6);g.quadraticCurveTo(0,-12,7.5,-6);g.lineTo(8,2);g.quadraticCurveTo(5,8,3,12);g.lineTo(-3,12);g.quadraticCurveTo(-5,8,-8,2);g.closePath();hS('#e6d8b8',-8,-12,8,12);
  for(const x of[-3.4,3.4]){g.beginPath();g.ellipse(x,-2.5,2.2,1.7,x<0?.35:-.35,0,7);g.fillStyle='#2a1a12';g.fill();rsGlow('#ff7a1a',5*p);g.fillStyle=`rgb(255,${120+80*p|0},40)`;el(x,-2.5,1,.8);rsNo()}
  g.fillStyle='#2a1a12';g.beginPath();g.ellipse(0,6.5,3.4,2.4,0,0,7);g.fill();g.fillStyle='#f6eed8';for(const x of[-2.6,2.6]){g.beginPath();g.moveTo(x-.8,4.4);g.lineTo(x,8.6);g.lineTo(x+.8,4.4);g.fill()}
  rsGlow('#ff5a10',4*p);g.strokeStyle=`rgba(255,${110+60*p|0},30,.9)`;g.lineWidth=.6;g.beginPath();g.moveTo(-5,-8);g.lineTo(-3.4,-6);g.lineTo(-4,-4.6);g.moveTo(5.5,1);g.lineTo(6.4,4);g.moveTo(1,-9);g.lineTo(.4,-6.4);g.stroke();rsNo()},
 H(t){syF('rect','#7c8aa0','#3a4658');g.strokeStyle='rgba(255,255,255,.25)';g.lineWidth=.6;g.save();g.scale(.86,.88);syP('rect');g.stroke();g.restore();
  cP(-5,-9,10,2.6,1);g.fillStyle='#1a2230';g.fill();g.fillStyle='rgba(200,230,255,.6)';g.fillRect(-4.2,-8.6,3,.7);
  g.beginPath();g.moveTo(-6,-3);g.lineTo(6,-3);g.lineTo(6,2.4);g.lineTo(3,5);g.lineTo(-3,5);g.lineTo(-6,2.4);g.closePath();const gr=g.createLinearGradient(0,-3,0,5);gr.addColorStop(0,'#bff6ff');gr.addColorStop(.5,'#28b8d6');gr.addColorStop(1,'#0c4a6a');g.fillStyle=gr;g.fill();g.lineWidth=.9;g.strokeStyle=OL;g.stroke();
  g.fillStyle='rgba(255,255,255,.55)';g.beginPath();g.moveTo(-5,-2.4);g.lineTo(-1,-2.4);g.lineTo(-4,3);g.closePath();g.fill();g.fillStyle='#5a6678';for(const y of[7.5,9.2])g.fillRect(-4,y,8,.8)},
 I(t){const p=.6+.4*Math.sin(t/300);syF('kite','#8a909a','#3a3e46');g.save();g.scale(.84,.84);syP('kite');g.fillStyle='#2a2c34';g.fill();g.restore();
  for(const sx of[-1,1]){for(let k=0;k<4;k++){g.save();g.translate(sx*.5,-4);g.rotate(sx*(.55+k*.32));g.beginPath();g.moveTo(0,0);g.quadraticCurveTo(sx*3,-1.6,sx*(7-k*.6),.6);g.quadraticCurveTo(sx*3,2,0,1.4);g.closePath();g.fillStyle=k%2?'#1c1e26':'#2c2f3a';g.fill();g.strokeStyle='#0a0a0e';g.lineWidth=.5;g.stroke();g.restore()}}
  for(const x of[-2.6,0,2.6]){cP(x-1,-3,2,6.4,.9);g.fillStyle='#a0a8b0';g.fill();rsGlow('#4aff8a',5*p);g.fillStyle=`rgba(90,255,140,${.7+.3*p})`;g.fillRect(x-.6,-1,1.2,3.8);rsNo();g.fillStyle='#6a6a72';g.fillRect(x-1,-3.8,2,1)}},
 J(t){g.fillStyle='#c22a26';syF('rect','#d0342e','#7a1414');g.strokeStyle='#1a1012';g.lineWidth=.8;g.save();g.scale(.88,.9);syP('rect');g.stroke();g.restore();
  for(const sx of[-1,1]){g.beginPath();g.moveTo(sx*3,-6);g.quadraticCurveTo(sx*5.5,-9,sx*5,-12.5);g.quadraticCurveTo(sx*4,-9,sx*1.6,-7);g.closePath();hS('#f2c33a',sx*2,-12,sx*5,-6,.7)}
  g.beginPath();g.moveTo(-5,-6);g.quadraticCurveTo(0,-9,5,-6);g.quadraticCurveTo(6,1,3.6,5);g.quadraticCurveTo(0,7,-3.6,5);g.quadraticCurveTo(-6,1,-5,-6);g.closePath();const gr=g.createLinearGradient(-5,-8,5,6);gr.addColorStop(0,'#ffe98a');gr.addColorStop(1,'#b0801c');g.fillStyle=gr;g.fill();g.lineWidth=.9;g.strokeStyle=OL;g.stroke();
  g.fillStyle='#3a1a0a';for(const sx of[-1,1]){g.beginPath();g.moveTo(sx*1,-3);g.lineTo(sx*4,-4);g.lineTo(sx*3.4,-2);g.closePath();g.fill()}g.beginPath();g.ellipse(0,2.2,2.6,1.4,0,0,7);g.fill();g.fillStyle='#fff';g.fillRect(-1.8,1.4,3.6,.7);
  g.strokeStyle='#e04a4a';g.lineWidth=.9;for(const sx of[-1,1]){g.beginPath();g.moveTo(sx*6.5,8);g.quadraticCurveTo(sx*7.5,11,sx*6.8,14);g.stroke();g.fillStyle='#e04a4a';cP(sx*6.8-.9,13,1.8,2.4,.6);g.fill()}}
};

/* v0.8.29: own looks for the Death Knight shield (K) and the Star shield (S) — they used to fall back to the iron shield */
SHY.K=function(t){const p=.6+.4*Math.sin(t/320);syF('kite','#5e5a78','#1e1c2c');g.strokeStyle='#8c88a8';g.lineWidth=.8;g.save();g.scale(.84,.84);syP('kite');g.stroke();g.restore();
 for(const[x,y,a]of[[-7.6,-6,Math.PI],[7.6,-6,0]]){g.save();g.translate(x,y);g.rotate(a);g.beginPath();g.moveTo(0,-1.4);g.lineTo(3.6,0);g.lineTo(0,1.4);g.closePath();hS('#4a4660',0,-2,4,2,.7);g.restore()}
 g.beginPath();g.moveTo(0,-7.5);g.quadraticCurveTo(-4.6,-6.4,-4.4,-1.6);g.quadraticCurveTo(-4,2.4,-1.8,3);g.lineTo(-1.6,5.4);g.lineTo(1.6,5.4);g.lineTo(1.8,3);g.quadraticCurveTo(4,2.4,4.4,-1.6);g.quadraticCurveTo(4.6,-6.4,0,-7.5);g.closePath();hS('#d8d2e4',-4.6,-7.5,4.6,5.4,.8);
 rsGlow('#b070ff',6*p);g.fillStyle=`rgb(${180+50*p|0},120,255)`;el(-1.8,-2,1.3,1.1);el(1.8,-2,1.3,1.1);rsNo();g.fillStyle='#2a2438';g.beginPath();g.moveTo(0,-.2);g.lineTo(.8,1.4);g.lineTo(-.8,1.4);g.closePath();g.fill();for(const x of[-.9,.9])g.fillRect(x-.3,3.6,.6,1.6);
 if(GFX>0)for(let i=0;i<3;i++){const q=((t/1100)+i/3)%1;g.fillStyle=`rgba(170,110,255,${.5*(1-q)})`;el(-3+i*3+Math.sin(t/300+i)*.8,-8-q*7,1.2*(1-q)+.4,1.4*(1-q)+.4)}};
SHY.S=function(t){g.beginPath();g.arc(0,0,9.2,0,7);const gr=g.createRadialGradient(-3,-3,1,0,0,10);gr.addColorStop(0,'#c8bcff');gr.addColorStop(1,'#4a3aa8');g.fillStyle=gr;g.fill();g.lineWidth=1.3;g.strokeStyle=OL;g.stroke();
 g.beginPath();g.arc(0,0,7.9,0,7);g.strokeStyle='#e8ecf6';g.lineWidth=1.1;g.stroke();g.fillStyle='#e8ecf6';for(let i=0;i<8;i++){const a=i/8*6.283;g.beginPath();g.arc(Math.cos(a)*7.9,Math.sin(a)*7.9,.55,0,7);g.fill()}
 const tw=.9+.12*Math.sin(t/260);g.save();g.scale(tw,tw);g.beginPath();for(let i=0;i<8;i++){const a=-Math.PI/2+i*Math.PI/4,r=i%2?1.8:6.2;g.lineTo(Math.cos(a)*r,Math.sin(a)*r)}g.closePath();const sg=g.createLinearGradient(0,-6,0,6);sg.addColorStop(0,'#fffbe0');sg.addColorStop(1,'#ffd34a');g.fillStyle=sg;g.fill();g.lineWidth=.8;g.strokeStyle='#8a6a10';g.stroke();g.restore();
 g.fillStyle='rgba(255,255,255,.9)';for(const[x,y,k]of[[-4.6,-4,0],[4.4,3.8,1],[4.2,-4.6,2],[-4,4.4,3]]){const s=.5+.4*Math.max(0,Math.sin(t/300+k*1.6));g.fillRect(x-s,y-.25,s*2,.5);g.fillRect(x-.25,y-s,.5,s*2)}
 g.fillStyle='rgba(255,255,255,.45)';g.beginPath();g.ellipse(-4,-5,1.1,2.4,-.6,0,7);g.fill()};
function shBody(ty,t){const OL='#2a1d1a';g.lineJoin='round';
 if(SHY[ty])SHY[ty](t);else if(ty==='w'){g.beginPath();g.arc(0,0,8.5,0,7);g.fillStyle='#8c949e';g.fill();g.shadowBlur=0;g.lineWidth=1.3;g.strokeStyle=OL;g.stroke();
  const gr=g.createRadialGradient(-2,-2,1,0,0,9);gr.addColorStop(0,'#c89160');gr.addColorStop(1,'#7a4a24');g.beginPath();g.arc(0,0,7,0,7);g.fillStyle=gr;g.fill();
  g.strokeStyle='rgba(60,30,10,.55)';g.lineWidth=.7;for(const k of[-3.5,0,3.5]){g.beginPath();g.moveTo(k,-6.2);g.lineTo(k,6.2);g.stroke()}
  g.beginPath();g.arc(0,0,2.3,0,7);g.fillStyle='#b8c0ca';g.fill();g.strokeStyle=OL;g.lineWidth=.8;g.stroke();g.fillStyle='#fff';g.beginPath();g.arc(-.7,-.7,.7,0,7);g.fill()}
 else if(ty==='k'){const p=()=>{g.beginPath();g.moveTo(-7,-9);g.quadraticCurveTo(0,-11,7,-9);g.lineTo(7,-1);g.quadraticCurveTo(6,6,0,11);g.quadraticCurveTo(-6,6,-7,-1);g.closePath()};
  const gr=g.createLinearGradient(-7,-10,7,10);gr.addColorStop(0,'#e4e9f0');gr.addColorStop(.5,'#a9b3c0');gr.addColorStop(1,'#6c7685');p();g.fillStyle=gr;g.fill();g.shadowBlur=0;g.lineWidth=1.3;g.strokeStyle=OL;g.stroke();
  g.save();p();g.clip();g.beginPath();g.moveTo(0,5.6);g.bezierCurveTo(-8.2,-.6,-4.6,-6.6,0,-2.9);g.bezierCurveTo(4.6,-6.6,8.2,-.6,0,5.6);g.closePath();const hg=g.createLinearGradient(-4,-5,4,6);hg.addColorStop(0,'#ff8a96');hg.addColorStop(.5,'#dc3a4c');hg.addColorStop(1,'#962038');g.fillStyle=hg;g.fill();g.fillStyle='rgba(255,255,255,.6)';g.beginPath();g.ellipse(-2.5,-2,1.1,.8,-.6,0,7);g.fill();g.restore();
  g.strokeStyle='#e2c35a';g.lineWidth=.9;g.beginPath();g.moveTo(-5.6,-7.8);g.quadraticCurveTo(0,-9.6,5.6,-7.8);g.stroke();g.fillStyle='rgba(255,255,255,.55)';g.beginPath();g.ellipse(-3.6,-5,1.2,3,-.3,0,7);g.fill()}
 else{const p=()=>{g.beginPath();g.moveTo(-8,-8);g.lineTo(-4,-10);g.lineTo(0,-8.5);g.lineTo(4,-10);g.lineTo(8,-8);g.lineTo(7.5,0);g.quadraticCurveTo(6,7,0,12);g.quadraticCurveTo(-6,7,-7.5,0);g.closePath()};
  g.fillStyle='#f0e0c0';for(const sx of[-1,1]){g.beginPath();g.moveTo(sx*6.5,-8.5);g.quadraticCurveTo(sx*12,-14,sx*11,-18);g.quadraticCurveTo(sx*9,-12,sx*3.5,-9.5);g.closePath();g.fill();g.lineWidth=.9;g.strokeStyle=OL;g.stroke()}
  const gr=g.createLinearGradient(0,-10,0,12);gr.addColorStop(0,'#e0442c');gr.addColorStop(1,'#7a1410');p();g.fillStyle=gr;g.fill();g.shadowBlur=0;g.lineWidth=1.4;g.strokeStyle=OL;g.stroke();
  if(GFX>0){g.save();p();g.clip();g.strokeStyle='rgba(255,170,120,.45)';g.lineWidth=.7;for(let yy=-8;yy<12;yy+=3)for(let xx=-9+((yy/3|0)%2)*1.5;xx<9;xx+=3){g.beginPath();g.arc(xx,yy,1.6,0,Math.PI);g.stroke()}g.restore()}
  g.strokeStyle='#e8c060';g.lineWidth=.9;g.save();g.scale(.84,.84);p();g.stroke();g.restore();
  g.beginPath();g.ellipse(0,-1,2.6,3.4,0,0,7);g.fillStyle='#ffd84a';g.fill();g.strokeStyle=OL;g.lineWidth=.8;g.stroke();g.fillStyle='#2a0a0a';g.beginPath();g.ellipse(0,-1,.7,2.6,0,0,7);g.fill()}
}
function cShield(sd,c,o,t){const ty=sd[0],r=+sd.slice(1)||0,big=c==='kn'||c==='rk'||c==='tp'||c==='lu'?1.12:1,OL='#2a1d1a';g.save();
 if(o.sit){g.translate(-14,-6);g.rotate(-.35)}else{g.translate(-10.5,-21+(o.atkA&&t-o.atkA<180?-1.5:0));g.rotate(-.08)}g.scale(big,big);g.lineJoin='round';
 if(r>=7&&GFX>0)glowOn(r,t,15);
 if(ty==='k'&&(c==='tp'||c==='lu'))tpShield(c,t);else shBody(ty,t);
 glowOff();shSheen(r,t);shSparks(r,t)
 g.restore()}
function drawHeadOld(h){if(h==='ribbon'){g.fillStyle='#e5484d';g.beginPath();g.moveTo(3,-52);g.lineTo(-7,-60);g.lineTo(-7,-45);g.closePath();g.moveTo(3,-52);g.lineTo(13,-60);g.lineTo(13,-45);g.closePath();g.fill();el(3,-52,3,3)}
 else if(h==='bandana'){g.fillStyle='#3d7bff';g.beginPath();g.arc(0,-45,12,Math.PI*1.02,Math.PI*1.98);g.fill();g.beginPath();g.moveTo(-11,-47);g.lineTo(-20,-38);g.lineTo(-13,-42);g.fill();g.fillStyle='#fff';el(-4,-51,1.2,1.2);el(4,-52,1.2,1.2)}
 else if(h==='cap'){g.fillStyle='#3d7bff';g.beginPath();g.arc(0,-47,11.8,Math.PI,0);g.fill();el(9,-47,9,2.6);g.fillStyle='#fff';el(0,-58,2,1.5)}
 else if(h==='helm'){g.fillStyle='#9aa3ad';g.beginPath();g.arc(0,-46,12.3,Math.PI*1.02,Math.PI*1.98);g.fill();g.fillStyle='#c9d1dd';rr(-12,-47,24,3,1);g.fillStyle='#6e7680';rr(-1.5,-60,3,10,1)}
 else if(h==='skull'){g.fillStyle='#efe9da';g.beginPath();g.arc(0,-49,10,Math.PI,0);g.fill();rr(-6,-50,12,5,2);g.fillStyle='#1a1414';el(-3,-50,1.8,1.6);el(3,-50,1.8,1.6)}
 else if(h==='qhat'){g.fillStyle='#8a5a2b';el(0,-49,17,4.5);g.beginPath();g.arc(0,-50,10.5,Math.PI,0);g.fill();g.fillStyle='#c8343a';rr(-10,-53,20,3,1);g.strokeStyle='#ffd84a';g.lineWidth=2.5;g.beginPath();g.moveTo(6,-55);g.quadraticCurveTo(16,-70,22,-64);g.stroke()}
 else if(h==='fcrown'){g.fillStyle='#bfe8ff';g.beginPath();g.moveTo(-10,-50);g.lineTo(-10,-60);g.lineTo(-5,-55);g.lineTo(0,-67);g.lineTo(5,-55);g.lineTo(10,-60);g.lineTo(10,-50);g.closePath();g.fill();g.fillStyle='#ffffff';el(0,-56,2,2)}
 else if(h==='cat'){for(const sx of[-1,1]){g.beginPath();g.moveTo(sx*10.5,-48);g.lineTo(sx*8.5,-60);g.lineTo(sx*2.5,-52);g.closePath();g.fillStyle='#3a2a30';g.fill();g.lineWidth=1;g.strokeStyle=OL;g.stroke();g.beginPath();g.moveTo(sx*8.8,-50);g.lineTo(sx*7.8,-56.5);g.lineTo(sx*4.6,-52.4);g.closePath();g.fillStyle='#ff9ab8';g.fill()}}
 else if(h==='flower'){const C=['#ff8ab8','#ffd84a','#ffffff','#b88aff','#ff8ab8','#ffd84a'];for(let i=0;i<6;i++){const a=Math.PI*1.08+i/5*Math.PI*.84,x=Math.cos(a)*11.6,y=-43+Math.sin(a)*11.6;g.fillStyle=C[i];for(let k=0;k<5;k++){g.beginPath();g.arc(x+Math.cos(k*1.257)*1.5,y+Math.sin(k*1.257)*1.5,1.25,0,7);g.fill()}g.fillStyle='#ffb020';g.beginPath();g.arc(x,y,.8,0,7);g.fill()}}
 else if(h==='crown'){g.fillStyle='#f2c33a';g.beginPath();g.moveTo(-9,-50);g.lineTo(-9,-61);g.lineTo(-4,-55);g.lineTo(0,-64);g.lineTo(4,-55);g.lineTo(9,-61);g.lineTo(9,-50);g.closePath();g.fill();g.fillStyle='#e2352f';el(0,-55,1.8,1.8)}}



function drawMob2(T,t,ph,s){}
