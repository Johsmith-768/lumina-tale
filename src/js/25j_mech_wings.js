/* ===== v0.9.87: mysterious mech wings (eye slot, unique, GM-only for now): ปีกไอพ่นสีชาด (mxjet) + ปีกสุริยะจักรกล (mxsun). ===== */
const W3={
 shade(c,a){const n=parseInt(c.slice(1),16);let r=n>>16,g2=n>>8&255,b=n&255;const f=a<0?0:255,t=Math.abs(a);return`rgb(${Math.round(r+(f-r)*t)},${Math.round(g2+(f-g2)*t)},${Math.round(b+(f-b)*t)})`},
 poly(P){g.beginPath();P.forEach(([x,y],i)=>i?g.lineTo(x,y):g.moveTo(x,y));g.closePath()},
 /* beveled plate: base colour, light from top-left, dark outline, inner highlight on the upper edges */
 plate(P,col,ol,o){o=o||{};let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;for(const[x,y]of P){x0=Math.min(x0,x);y0=Math.min(y0,y);x1=Math.max(x1,x);y1=Math.max(y1,y)}
  const gr=g.createLinearGradient(x0,y0,x1,y1);gr.addColorStop(0,W3.shade(col,.35));gr.addColorStop(.5,col);gr.addColorStop(1,W3.shade(col,-.45));g.fillStyle=gr;W3.poly(P);g.fill();
  if(o.side){g.save();W3.poly(P);g.clip();g.fillStyle=W3.shade(col,-.55);g.beginPath();const n=P.length;for(let i=0;i<n;i++){const[a,b]=P[i];i?g.lineTo(a+o.side[0],b+o.side[1]):g.moveTo(a+o.side[0],b+o.side[1])}for(let i=n-1;i>=0;i--)g.lineTo(P[i][0],P[i][1]);g.globalAlpha=.0;g.restore()}
  g.strokeStyle=ol||'#0e1016';g.lineWidth=o.lw||1.2;W3.poly(P);g.stroke();
  if(o.hi!==false){g.strokeStyle='rgba(255,255,255,.55)';g.lineWidth=.8;g.beginPath();const k=Math.min(o.hiN||2,P.length-1);g.moveTo(P[0][0]+.8,P[0][1]+.8);for(let i=1;i<=k;i++)g.lineTo(P[i][0]+(i===k?-.8:.4),P[i][1]+.9);g.stroke()}},
 line(a,b,c,d,col,w){g.strokeStyle=col;g.lineWidth=w||.7;g.beginPath();g.moveTo(a,b);g.lineTo(c,d);g.stroke()},
 glow(x,y,r,rgb,a){g.save();g.globalCompositeOperation='lighter';const gr=g.createRadialGradient(x,y,0,x,y,r);gr.addColorStop(0,`rgba(${rgb},${a})`);gr.addColorStop(1,`rgba(${rgb},0)`);g.fillStyle=gr;g.beginPath();g.arc(x,y,r,0,7);g.fill();g.restore()},
 /* hard-light blade: white core, coloured body, soft halo */
 energy(L,W,rgb,p,t,i){g.save();g.globalCompositeOperation='lighter';
  const halo=g.createLinearGradient(0,0,0,-L);halo.addColorStop(0,`rgba(${rgb},.05)`);halo.addColorStop(.5,`rgba(${rgb},${.18+.1*p})`);halo.addColorStop(1,`rgba(${rgb},.02)`);g.fillStyle=halo;g.beginPath();g.moveTo(-W*1.9,0);g.quadraticCurveTo(-W*2.1,-L*.6,0,-L*1.06);g.quadraticCurveTo(W*2.1,-L*.6,W*1.9,0);g.closePath();g.fill();
  const body=g.createLinearGradient(0,0,0,-L);body.addColorStop(0,`rgba(${rgb},.35)`);body.addColorStop(.35,`rgba(${rgb},${.75+.2*p})`);body.addColorStop(1,`rgba(${rgb},.95)`);g.fillStyle=body;g.beginPath();g.moveTo(-W,0);g.lineTo(-W*.85,-L*.72);g.lineTo(0,-L);g.lineTo(W*.85,-L*.72);g.lineTo(W,0);g.closePath();g.fill();
  g.fillStyle=`rgba(255,255,255,${.75+.25*p})`;g.beginPath();g.moveTo(-W*.28,-L*.08);g.lineTo(0,-L*.94);g.lineTo(W*.28,-L*.08);g.closePath();g.fill();
  const s=((t/900)+i*.17)%1;g.fillStyle='rgba(255,255,255,.9)';g.fillRect(-W*.6,-L*s-.6,W*1.2,1.2);g.restore()},
 thruster(x,y,a,len,core,rgb,t,k){g.save();g.translate(x,y);g.rotate(a);const fl=.75+.25*Math.sin(t/38+k*1.7)+.08*Math.sin(t/13+k);
  g.save();g.globalCompositeOperation='lighter';const L=len*fl;
  const out=g.createLinearGradient(0,0,0,L);out.addColorStop(0,`rgba(${rgb},.85)`);out.addColorStop(1,`rgba(${rgb},0)`);g.fillStyle=out;g.beginPath();g.moveTo(-4.2,0);g.quadraticCurveTo(-3,L*.5,0,L);g.quadraticCurveTo(3,L*.5,4.2,0);g.closePath();g.fill();
  const inn=g.createLinearGradient(0,0,0,L*.6);inn.addColorStop(0,core);inn.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=inn;g.beginPath();g.moveTo(-2,0);g.lineTo(0,L*.6);g.lineTo(2,0);g.closePath();g.fill();
  for(let d=1;d<=3;d++){const yy=L*(.18+d*.16);g.fillStyle=`rgba(255,255,255,${.45-d*.1})`;g.beginPath();g.ellipse(0,yy,1.8-d*.3,1,0,0,7);g.fill()}g.restore();
  g.fillStyle='#262a33';g.strokeStyle='#0b0c10';g.lineWidth=1;g.beginPath();g.moveTo(-5,-5);g.lineTo(5,-5);g.lineTo(4,1);g.lineTo(-4,1);g.closePath();g.fill();g.stroke();g.fillStyle='#4a505c';g.fillRect(-4.2,-4.2,8.4,1.4);g.restore()}
};
/* ===== 2 · ปีกไอพ่นสีชาด · red strike-fighter blades + twin afterburners ===== */
WNG.mxjet={au:'255,130,60',n:'ปีกไอพ่นสีชาด',fl:(t,mv)=>Math.sin(t/(mv?260:540))*(mv?.08:.05),
 draw(t,far){g.save();g.scale(.8,.8);g.save();g.rotate(.32);g.lineJoin='round';const p=.5+.5*Math.sin(t/200);
  // 4 long fins
  const F=[[-1.05,74,8],[-0.62,82,9],[-0.2,70,8],[0.22,54,7]];
  F.forEach(([a,L,Wd],i)=>{g.save();g.translate(12,0);g.rotate(a+Math.sin(t/900+i)*.015);
   W3.plate([[2,-Wd*.55],[L*.82,-Wd*.6],[L,-Wd*.1],[L*.94,Wd*.5],[2,Wd*.5]],'#d42e36','#12080a',{hiN:2});
   W3.plate([[L*.12,-Wd*.55],[L*.5,-Wd*.55],[L*.46,-Wd*.05],[L*.12,-Wd*.05]],'#9aa1ae','#12080a',{hi:false,lw:.8});
   g.fillStyle='#1a1c22';g.fillRect(L*.55,-Wd*.5,L*.04,Wd);g.fillStyle='#ffd24a';for(let k=0;k<3;k++)g.fillRect(L*.62+k*3.2,Wd*.18,1.6,Wd*.3);
   W3.line(L*.7,-Wd*.55,L*.66,Wd*.45,'rgba(10,4,6,.5)',.7);
   g.fillStyle=i===1?'#7dff9a':i===3?'#ffe08a':'#ff6a6a';g.beginPath();g.arc(L*.97,0,1.5,0,7);g.fill();W3.glow(L*.97,0,5,i===1?'125,255,154':'255,200,120',.5*p);
   g.restore()});
  g.restore();g.save();g.lineJoin='round';
  // central backpack: each side draws its half, mirror line at x=-3 (spine), centred on the back
  const X=-3.75;g.translate(0,12);
  W3.plate([[X,-26],[X+14,-24],[X+20,-12],[X+16,8],[X,12]],'#3a3e48','#0b0c10',{hiN:2});
  W3.plate([[X,-22],[X+10,-20],[X+15,-10],[X+11,3],[X,5]],'#c8282f','#12080a',{hiN:2});
  g.fillStyle='#ffd24a';g.fillRect(X,-8,9,1.6);g.fillStyle='#7dff9a';g.beginPath();g.arc(X+12,-18,1.2,0,7);g.fill();
  W3.thruster(X+7,12,.08,30,'rgba(255,245,220,.98)','255,120,50',t,1);
  g.restore();g.restore()},
 fx(t,x,y){g.save();g.globalCompositeOperation='lighter';for(let i=0;i<8;i++){const p=((t/520)+i/8)%1,s=i%2?1:-1;g.fillStyle=`rgba(255,170,90,${(1-p)*.75})`;g.beginPath();g.arc(x+s*(10+(i*5)%10)+Math.sin(i*3)*3,y-18+p*44,1.6-p,0,7);g.fill()}g.restore()}};
WNG.mxsun={au:'255,170,60',n:'ปีกสุริยะจักรกล',fl:(t,mv)=>0,
 draw(t,far){const p=.55+.45*Math.sin(t/240);g.save();g.translate(-3,10);g.scale(.74,.74);g.translate(3,-10);g.lineJoin='round';
  const cx=-3,cy=10,spin=t/6000;
  g.save();g.beginPath();g.rect(cx,-140,200,260);g.clip();
  // corona glow
  W3.glow(cx,cy,86,'255,150,40',.28+.1*p);W3.glow(cx,cy,48,'255,210,120',.35+.1*p);
  // rays: long gold blades + short dark blades, alternating
  const N=7;for(let i=0;i<N;i++){const a=-Math.PI/2+i*(Math.PI*.86/(N-1)),long=i%2===0,L=(long?62:44)*(1-Math.max(0,Math.sin(a))*.5),Wd=long?9:7,breathe=Math.sin(t/700+i)*1.5;g.save();g.translate(cx,cy);g.rotate(a);
   const r0=24;W3.plate([[r0,-Wd*.5],[r0+L*.78+breathe,-Wd*.42],[r0+L+breathe,0],[r0+L*.78+breathe,Wd*.42],[r0,Wd*.5]],long?'#e0a838':'#5a4a3a','#1a0e04',{hiN:2});
   g.fillStyle=long?'#8a6a3a':'#2a2018';g.fillRect(r0+L*.32,-Wd*.5,2.4,Wd);
   g.save();g.globalCompositeOperation='lighter';const gr=g.createLinearGradient(r0,0,r0+L,0);gr.addColorStop(0,`rgba(255,200,90,${.85*p+.1})`);gr.addColorStop(1,'rgba(255,90,20,.15)');g.fillStyle=gr;g.fillRect(r0+2,-.9,L*.85,1.8);g.restore();
   if(long){g.fillStyle='#fff2c0';g.beginPath();g.arc(r0+L+breathe-3,0,1.3,0,7);g.fill();W3.glow(r0+L+breathe-3,0,6,'255,200,100',.5*p)}
   g.restore()}
  // gear ring (rotating teeth)
  g.save();g.translate(cx,cy);g.rotate(spin*6);g.fillStyle='#b8862c';g.strokeStyle='#1a0e04';g.lineWidth=1.1;g.beginPath();for(let k=0;k<36;k++){const a0=k*Math.PI/18,r=k%2?22:25.5;g.lineTo(Math.cos(a0)*r,Math.sin(a0)*r);g.lineTo(Math.cos(a0+.17)*r,Math.sin(a0+.17)*r)}g.closePath();g.fill();g.stroke();
  g.fillStyle='#3a2a1a';g.beginPath();g.arc(0,0,19,0,7);g.fill();g.strokeStyle='#e8b84a';g.lineWidth=1;for(let k=0;k<8;k++){g.beginPath();g.arc(0,0,16.5,k*.785+.1,k*.785+.6);g.stroke()}g.restore();
  // plasma core
  const cg=g.createRadialGradient(cx,cy,1,cx,cy,15);cg.addColorStop(0,'#ffffff');cg.addColorStop(.35,'#fff0a0');cg.addColorStop(.7,'#ffa030');cg.addColorStop(1,'#c84a10');g.fillStyle=cg;g.beginPath();g.arc(cx,cy,14+.8*p,0,7);g.fill();
  g.save();g.globalCompositeOperation='lighter';g.strokeStyle=`rgba(255,240,180,${.5+.4*p})`;g.lineWidth=1;for(let k=0;k<5;k++){const a=t/400+k*1.256;g.beginPath();g.arc(cx,cy,9,a,a+.7);g.stroke()}g.restore();
  // outer broken ring segments
  g.save();g.translate(cx,cy);g.rotate(-spin*3);g.strokeStyle='#c89434';g.lineWidth=2.4;for(let k=0;k<4;k++){const a=-Math.PI/2+k*.8+.15;g.beginPath();g.arc(0,0,92,a,a+.42);g.stroke()}g.strokeStyle='#1a0e04';g.lineWidth=.8;for(let k=0;k<4;k++){const a=-Math.PI/2+k*.8+.15;g.beginPath();g.arc(0,0,93.4,a,a+.42);g.stroke()}g.restore();
  g.restore();g.restore()},
 fx(t,x,y){g.save();g.globalCompositeOperation='lighter';for(let i=0;i<12;i++){const p=((t/1600)+i/12)%1,a=-Math.PI+i*(Math.PI/11),r=30+p*70,xx=x+Math.cos(a)*r,yy=y-40+Math.sin(a)*r*.9;g.fillStyle=`rgba(255,${180-p*80|0},80,${(1-p)*.7})`;g.beginPath();g.arc(xx,yy,1.5-p,0,7);g.fill()}g.restore()}};
WEV.mj='mxjet';WEV.mu='mxsun';for(const k of['mj','mu'])if(!EVS.includes(k))EVS.push(k);
WGC.mxjet=[255,130,60];WGC.mxsun=[255,170,60];
Object.assign(IT,ITJ.mech_wings||{});
