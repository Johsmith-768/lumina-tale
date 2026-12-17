/* v0.8.26 refine visuals: hat +7..9 glow, +10 rainbow halo behind head + front sparks; shield +9 sheen, +10 rainbow sparks */
function hatGlowOn(l,t){if(l>=7&&l<10&&GFX>0)glowOn(l,t,8)}
function hatHalo(l,t){if(!(l>=10)||GFX<1)return;const cy=-43;g.save();g.translate(0,cy);g.globalCompositeOperation='lighter';
 const R=g.createRadialGradient(0,0,6,0,0,24);const [r0,g0,b0]=hsl2((t/8)%360,1,.78);R.addColorStop(0,`rgba(${r0},${g0},${b0},.28)`);R.addColorStop(1,`rgba(${r0},${g0},${b0},0)`);g.fillStyle=R;g.beginPath();g.arc(0,0,24,0,7);g.fill();
 g.globalCompositeOperation='source-over';g.rotate(t/2600);const N=14;
 for(let i=0;i<N;i++){const a=i/N*6.283,long=i%2===0,len=(long?33:23)+4*Math.sin(t/380+i*1.3),w=long?3.4:2.4,[r,g2,b]=hsl2((i*360/N+t/6)%360,1,.58),al=(long?.62:.48)+.15*Math.sin(t/300+i*2.1);
  g.save();g.rotate(a);const gr=g.createLinearGradient(0,-9,0,-len);gr.addColorStop(0,`rgba(${r},${g2},${b},${al})`);gr.addColorStop(1,`rgba(${r},${g2},${b},0)`);g.fillStyle=gr;g.beginPath();g.moveTo(-1,-9);g.lineTo(-w,-len);g.lineTo(w,-len);g.lineTo(1,-9);g.closePath();g.fill();g.restore()}
 g.rotate(-t/2600);g.lineWidth=1.2;g.strokeStyle=`rgba(${r0},${g0},${b0},${.35+.15*Math.sin(t/400)})`;g.beginPath();g.arc(0,0,15.5,0,7);g.stroke();
 for(let i=0;i<5;i++){const p=((t/1600)+i/5)%1,a=i*1.256+t/1900,d=14+p*20,s=.8+1.6*(1-p),[r,g2,b]=hsl2((i*72+t/6)%360,1,.72);g.globalAlpha=1-p;g.fillStyle=`rgb(${r},${g2},${b})`;const x=Math.cos(a)*d,y=Math.sin(a)*d;g.fillRect(x-s,y-.5,s*2,1);g.fillRect(x-.5,y-s,1,s*2)}
 g.restore()}
function hatSparks(l,t){if(!(l>=10)||GFX<1)return;g.save();g.globalCompositeOperation='lighter';
 for(let i=0;i<5;i++){const P=820+i*90,u=t/P+i*.37,k=Math.floor(u),p=u-k,h=Math.sin((k+1)*12.9898+i*78.233)*43758.5453,f=h-Math.floor(h),h2=Math.sin((k+1)*39.346+i*11.135)*24634.634,f2=h2-Math.floor(h2);
  const x=-11+f*22,y=-61+f2*15,q=Math.sin(p*Math.PI),rr=.6+q*2.6;if(q<.05)continue;const [cr,cg2,cb]=hsl2((i*72+t/7)%360,1,.66);
  g.globalAlpha=q;g.fillStyle=`rgb(${cr},${cg2},${cb})`;g.beginPath();g.moveTo(x,y-rr*1.6);g.lineTo(x+rr*.32,y);g.lineTo(x,y+rr*1.6);g.lineTo(x-rr*.32,y);g.closePath();g.fill();
  g.beginPath();g.moveTo(x-rr*1.6,y);g.lineTo(x,y+rr*.32);g.lineTo(x+rr*1.6,y);g.lineTo(x,y-rr*.32);g.closePath();g.fill();
  g.fillStyle='#fff';g.beginPath();g.arc(x,y,.5+q*.7,0,7);g.fill()}
 g.restore()}
function shSheen(r,t){if(r<9||GFX<1)return;g.save();g.beginPath();g.ellipse(0,1,7.5,9.5,0,0,7);g.clip();g.globalCompositeOperation='lighter';const q=((t/1100)%1)*2-1,x=q*18;const gr=g.createLinearGradient(x-6,-6,x+6,6);gr.addColorStop(0,'rgba(255,255,255,0)');gr.addColorStop(.5,'rgba(255,255,255,.6)');gr.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=gr;g.fillRect(-14,-14,28,28);g.restore()}
function shSparks(r,t){if(r<10||GFX<1)return;g.save();g.globalCompositeOperation='lighter';for(let i=0;i<6;i++){const ph=i/6*6.283+t/700,q=(Math.sin(t/230+i*1.9)+1)/2,x=Math.cos(ph)*13,y=Math.sin(ph)*14,rr=1.2+q*1.8;const [cr,cg2,cb]=hsl2((i*60+t/8)%360,1,.65);g.globalAlpha=.4+.6*q;g.fillStyle=`rgb(${cr},${cg2},${cb})`;g.beginPath();g.moveTo(x,y-rr*1.5);g.lineTo(x+rr*.35,y);g.lineTo(x,y+rr*1.5);g.lineTo(x-rr*.35,y);g.closePath();g.fill();g.beginPath();g.moveTo(x-rr*1.5,y);g.lineTo(x,y+rr*.35);g.lineTo(x+rr*1.5,y);g.lineTo(x,y-rr*.35);g.closePath();g.fill()}g.restore()}
const hrfOf=p=>{const u=p&&p.eq&&p.eq.head;if(!u||!Array.isArray(p.inv))return 0;const x=p.inv.find(y=>y&&y.u===u);return x&&IT[x.id]&&IT[x.id].hv?cl(x.r|0,0,10):0};
