/* ===== draft: 6 new wings (owner's reference boards 23 ธ.ค.): w6a เซราฟหกปีก w6b เกราะสวรรค์ w6c แสงดารา · w6d วัลคีรีออบซิเดียน w6e ไอพ่นเงา w6f ห้วงลึกพลาสมา.
   Local space of WNG: right wing, root (0,0), +x outward, -y up; back centre x=-3. Everything inside loops in WPER (6 baked frames). ===== */
const w6L=(a,b,u)=>a+(b-a)*u,w6S=(t,k)=>Math.sin(t/WPER*6.28318+(k||0)),
w6B=(P,u)=>{const v=1-u;return[v*v*P[0][0]+2*v*u*P[1][0]+u*u*P[2][0],v*v*P[0][1]+2*v*u*P[1][1]+u*u*P[2][1]]};
/* one curved feather along -y. C=[root,mid,tip,outline,shaft] */
function w6F(L,W,b,C){const p=()=>{g.beginPath();g.moveTo(-W*.3,0);g.bezierCurveTo(-W*.85,-L*.3,-W*.62+b*.45,-L*.8,b,-L);g.bezierCurveTo(W*.42+b*.7,-L*.82,W*.72+b*.1,-L*.35,W*.3,0);g.closePath()};
 p();const q=g.createLinearGradient(0,0,b,-L);q.addColorStop(0,C[0]);q.addColorStop(.55,C[1]);q.addColorStop(.72,C[1]);q.addColorStop(.97,C[2]);q.addColorStop(1,C[2]);g.fillStyle=q;g.fill();
 g.save();p();g.clip();g.fillStyle='rgba(60,50,70,.13)';g.beginPath();g.moveTo(0,0);g.quadraticCurveTo(b*.2,-L*.6,b,-L);g.lineTo(W*2+b,-L*.6);g.lineTo(W*2,0);g.closePath();g.fill();g.restore();
 g.strokeStyle=C[3];g.lineWidth=.55;p();g.stroke();g.strokeStyle=C[4];g.lineWidth=.45;g.beginPath();g.moveTo(0,-1);g.quadraticCurveTo(b*.15,-L*.6,b*.9,-L*.92);g.stroke()}
/* rows of feathers on a curved arm. o: P arm (root,mid,tip) · n · r=[root angle, tip angle] · L=[root,tip] · W · C · cov = covert rows */
function w6Fan(o,t,k){const n=o.n;for(let i=0;i<n;i++){const u=i/(n-1),q=w6B(o.P,u*.96+.04),s=w6S(t,k-u*1.6)*(o.sw==null?.035:o.sw)*(.3+u);g.save();g.translate(q[0],q[1]);g.rotate(w6L(o.r[0],o.r[1],Math.pow(u,o.e||1))+s);const L=w6L(o.L[0],o.L[1],Math.pow(u,o.le||.8));w6F(L,o.W,L*(o.b||.1),o.C);g.restore()}
 for(let r=0;r<(o.cov||0);r++){const m=Math.max(5,n-r),f=[.52,.3,.17][r];for(let i=0;i<m;i++){const u=(i+.35)/(m-.3),q=w6B(o.P,u);g.save();g.translate(q[0],q[1]);g.rotate(w6L(o.r[0],o.r[1],Math.pow(u,o.e||1)));w6F(w6L(o.L[0],o.L[1],Math.pow(u,o.le||.8))*f,o.W*.86,.5,o.C2||o.C);g.restore()}}}
function w6Arm(P,w,c,ol){g.lineCap='round';for(const[W,C]of[[w+1.2,ol],[w,c]]){g.strokeStyle=C;g.lineWidth=W;g.beginPath();g.moveTo(...P[0]);g.quadraticCurveTo(...P[1],...P[2]);g.stroke()}}
/* size of a wing: shrinks toward the middle of the back (x=-3), dy = lower it a little */
const w6Z=(k,dy)=>{g.translate(-3,dy);g.scale(k,k);g.translate(3,0)};
const w6Half=()=>{g.beginPath();g.rect(-3,-140,220,280);g.clip()},w6Gl=(x,y,r,c,a)=>W3.glow(x,y,r,c,a);

/* 1 เซราฟหกปีก: three pairs of white-gold wings, thorn halo behind the head */
WNG.w6a={au:'255,222,130',n:'ปีกเซราฟหกปีก',fl:()=>0,draw(t,far){const C=['#d9cdb4','#ffffff','#eeb53a','rgba(150,112,40,.75)','rgba(200,160,80,.6)'],C2=['#efe6d2','#fffdf8','#f6e2ae','rgba(160,125,60,.6)','rgba(255,255,255,0)'];g.save();g.lineJoin='round';
 for(const o of[{P:[[1,7],[12,6],[18,18]],n:9,r:[3.12,2.66],L:[32,54],W:10.5,b:-.12,cov:3,k:2},{P:[[2,1],[16,-9],[29,-3]],n:9,r:[2.62,1.72],L:[26,46],W:10.5,b:.12,cov:3,k:1},{P:[[2,-5],[8,-22],[23,-34]],n:11,r:[1.72,.4],L:[28,60],W:10.8,b:-.1,cov:3,k:0}]){const f=w6S(t,o.k*.7)*.045;g.save();g.rotate(o.k===2?f:-f);w6Fan({...o,C,C2},t,o.k);w6Arm(o.P,3.4,'#fffaf0','rgba(170,130,60,.7)');g.restore()}
 // halo
 g.save();w6Half();g.translate(-3,-24);const p=.5+.5*w6S(t);if(GFX>0)w6Gl(0,0,34,'255,220,120',.3+.12*p);for(const[r,w,c]of[[21,4.6,'#8a5f14'],[21,3.4,'#eebf4c'],[21.6,1,'#fff3c0']]){g.strokeStyle=c;g.lineWidth=w;g.beginPath();g.arc(0,0,r,0,7);g.stroke()}
 for(let i=0;i<8;i++){const a=-Math.PI/2+i*Math.PI/4,L=i%2?6:i?10:15;g.save();g.rotate(a);g.beginPath();g.moveTo(21,-2.6);g.lineTo(23+L,0);g.lineTo(21,2.6);g.closePath();g.fillStyle='#ffdc78';g.fill();g.strokeStyle='#8a5f14';g.lineWidth=.6;g.stroke();g.restore()}
 w6Gl(0,-34,9,'255,245,200',.5+.4*p);g.restore();g.restore()},fx:WNG.seraph.fx};

/* 2 เกราะสวรรค์: engraved pauldrons, rune plates, long hanging feathers */
WNG.w6b={au:'120,190,255',n:'ปีกเกราะสวรรค์',fl:()=>0,draw(t,far){const C=['#aeb4c4','#fbfcff','#ffffff','rgba(90,98,122,.8)','rgba(150,160,185,.6)'],p=.5+.5*w6S(t),f=w6S(t)*.03;g.save();g.lineJoin='round';g.rotate(-f);w6Z(.74,3);
 w6Fan({P:[[4,2],[14,-6],[26,-14]],n:6,r:[3.05,2.95],L:[20,36],W:8,C,b:.05,cov:1},t,1);
 w6Fan({P:[[24,-24],[36,-26],[45,-12]],n:8,r:[3.22,2.86],L:[82,46],W:9.4,C,b:-.05,le:.7,cov:1,sw:.05},t,0);
 const gold='#e2ad45',gd='#6a4712',wh='#f4f6fb',pl=(P,c,w)=>{g.beginPath();P(g);g.closePath();const q=g.createLinearGradient(10,-60,60,10);q.addColorStop(0,'#fff');q.addColorStop(.5,c);q.addColorStop(1,W3.shade(c,-.3));g.fillStyle=q;g.fill();g.strokeStyle=gd;g.lineWidth=w+1.3;g.stroke();g.strokeStyle=gold;g.lineWidth=w;g.stroke();g.strokeStyle='rgba(255,246,205,.8)';g.lineWidth=.5;g.stroke()};
 const rune=(x,y,s,i)=>{g.strokeStyle=`rgba(70,190,255,${.55+.45*Math.max(0,w6S(t,-i*.9))})`;g.lineWidth=1;g.beginPath();g.moveTo(x,y-s);g.lineTo(x,y+s);g.moveTo(x,y-s*.3);g.lineTo(x+s*(i%2?1:-1),y+(i%3?-s:s*.5));g.stroke()};
 // strap to the back
 pl(c=>{c.moveTo(-3,-3);c.quadraticCurveTo(10,-6,20,-32);c.lineTo(28,-26);c.quadraticCurveTo(18,2,-3,8)},'#dfe5f2',1.5);for(let i=0;i<3;i++)rune(10+i*5.2,-4-i*8,2.1,i);
 // lower, middle, top plate
 pl(c=>{c.moveTo(22,-22);c.quadraticCurveTo(40,-24,56,-4);c.lineTo(60,12);c.quadraticCurveTo(46,-2,34,-1);c.quadraticCurveTo(26,-8,22,-22)},'#e3e8f4',1.7);for(let i=0;i<4;i++)rune(33+i*6,-11+i*3.4,2.3,i+2);
 pl(c=>{c.moveTo(20,-40);c.quadraticCurveTo(44,-42,58,-16);c.lineTo(60,-4);c.quadraticCurveTo(42,-20,26,-17);c.quadraticCurveTo(20,-26,20,-40)},wh,1.8);
 pl(c=>{c.moveTo(24,-68);c.quadraticCurveTo(50,-58,57,-28);c.quadraticCurveTo(42,-36,24,-30);c.quadraticCurveTo(16,-46,24,-68)},wh,2.1);
 const scr=(x,y,k,a,z)=>{g.save();g.translate(x,y);g.rotate(a);g.scale(k,k*z);g.beginPath();g.moveTo(-9,3);g.bezierCurveTo(-5,-4,2,-4,3,1);g.bezierCurveTo(3.4,4.4,-1.6,4.6,-1.4,1.6);g.bezierCurveTo(-1.2,.2,.6,.2,.8,1.4);g.moveTo(-3,-2);g.quadraticCurveTo(0,-6,5,-5.4);g.stroke();g.restore()};for(const[c,w]of[['#8a5f1e',1.5],['#efc25a',.8]]){g.strokeStyle=c;g.lineWidth=w;scr(32,-37,1,.15,1);scr(29,-53,.8,-.9,1);scr(49,-34,.7,.9,-1);scr(36,-26,.75,.35,1);scr(48,-19,.7,.6,1)}
 const gem=(x,y,s)=>{if(GFX>0)w6Gl(x,y,s*2.6,'80,180,255',.35+.3*p);g.beginPath();g.moveTo(x,y-s*1.3);g.lineTo(x+s*.85,y);g.lineTo(x,y+s*1.3);g.lineTo(x-s*.85,y);g.closePath();g.fillStyle='#2a8cf0';g.fill();g.strokeStyle=gd;g.lineWidth=1.8;g.stroke();g.strokeStyle='#f2c65e';g.lineWidth=.9;g.stroke();g.beginPath();g.moveTo(x,y-s*1.1);g.lineTo(x+s*.6,y-.3);g.lineTo(x,y);g.lineTo(x-s*.6,y-.3);g.closePath();g.fillStyle='rgba(215,242,255,.85)';g.fill()};gem(41,-46,5.4);gem(6,0,3.2);g.restore()},
 fx(t,x,y){g.save();g.globalCompositeOperation='lighter';for(let i=0;i<8;i++){const q=(t/2100+i/8)%1,s=i%2?1:-1;g.fillStyle=`rgba(130,205,255,${Math.sin(q*3.14)*.8})`;g.fillRect(x+s*(24+i*6%34),y-20-q*52,1.5,1.5)}g.restore()}};

/* 3 แสงดารา: hollow light feathers, gold root → cyan → violet, butterfly tails */
WNG.w6c={au:'170,215,255',n:'ปีกแสงดารา',fl:()=>0,draw(t,far){const p=.5+.5*w6S(t);g.save();g.lineJoin='round';g.lineCap='round';
 const lobe=(x,y,r,L,W,b,i)=>{g.save();g.translate(x,y);g.rotate(r+w6S(t,-i*.5)*.03);const pa=()=>{g.beginPath();g.moveTo(0,0);g.bezierCurveTo(-W,-L*.25,-W*.7+b*.5,-L*.78,b,-L);g.bezierCurveTo(W*.5+b*.6,-L*.8,W*.9,-L*.3,0,0)};
  pa();const q=g.createLinearGradient(0,0,b,-L);q.addColorStop(0,'rgba(255,196,80,.92)');q.addColorStop(.3,'rgba(255,226,150,.72)');q.addColorStop(.52,'rgba(110,225,255,.62)');q.addColorStop(.8,'rgba(180,140,255,.6)');q.addColorStop(1,'rgba(255,226,140,.9)');g.fillStyle=q;g.fill();
  const e=g.createLinearGradient(0,0,b,-L);e.addColorStop(0,'#ffe08a');e.addColorStop(.5,'#d8f6ff');e.addColorStop(1,'#ffe69a');g.strokeStyle='rgba(120,90,190,.55)';g.lineWidth=2.1;g.stroke();g.strokeStyle=e;g.lineWidth=1.15;g.stroke();
  g.strokeStyle='rgba(255,255,255,.6)';g.lineWidth=.5;for(const k of[-.32,0,.32]){g.beginPath();g.moveTo(0,-3);g.quadraticCurveTo(W*k*1.7,-L*.5,b*.9,-L*.9);g.stroke()}g.restore()};
 // lower tails first
 [[3,8,2.9,62,12,-20],[5,7,2.6,48,12,17],[7,5,2.3,36,10,11]].forEach((a,i)=>lobe(...a,i+7));
 // upper fan
 for(let i=0;i<8;i++){const u=i/7,q=w6B([[2,2],[10,-12],[22,-22]],u);lobe(q[0],q[1],w6L(1.95,.46,u),w6L(26,68,Math.pow(u,1.1)),w6L(7,11,u),w6L(4,-8,u),i)}
 for(let i=0;i<6;i++){const u=i/5,q=w6B([[2,2],[10,-12],[20,-20]],u);lobe(q[0],q[1],w6L(1.75,.62,u),w6L(13,30,u),6.4,0,i)}
 // swirl at the root
 g.strokeStyle='rgba(150,100,30,.6)';g.lineWidth=2.6;for(const[c,w]of[['rgba(170,120,40,.65)',3],['#ffe9a4',1.6]]){g.strokeStyle=c;g.lineWidth=w;g.beginPath();for(let a=0;a<9;a+=.3){const r=.6+a*.68;g.lineTo(6+Math.cos(a+1)*r,1+Math.sin(a+1)*r)}g.stroke()}
 if(GFX>0){g.globalCompositeOperation='lighter';w6Gl(6,1,16,'255,220,140',.4+.2*p);for(let i=0;i<9;i++){const a=.3+i*.27,r=22+(i*29%44),x=Math.sin(a)*r+4,y=-Math.cos(a)*r,s=1+1.3*Math.max(0,w6S(t,i*1.9));g.fillStyle='rgba(255,255,255,.95)';g.fillRect(x-s,y-.3,s*2,.6);g.fillRect(x-.3,y-s,.6,s*2)}}g.restore()},
 fx(t,x,y){g.save();for(let i=0;i<7;i++){const q=(t/3000+i/7)%1,s=i%2?1:-1,a=Math.sin(q*3.14);g.save();g.translate(x+s*(26+i*9%40)+Math.sin(q*7+i)*7,y-70+q*70);g.rotate(Math.sin(q*6+i));g.globalAlpha=a*.9;g.fillStyle=i%3?'#fff0b0':'#c8f2ff';g.beginPath();g.ellipse(0,0,1.5,4.4,0,0,7);g.fill();g.restore()}g.restore()}};

/* 4 วัลคีรีออบซิเดียน: black blade feathers with running red circuits, small tail wings, blue jets */
WNG.w6d={au:'255,70,60',n:'ปีกวัลคีรีออบซิเดียน',fl:()=>0,draw(t,far){g.save();g.lineJoin='round';
 const blade=(L,W,i)=>{const P=[[-W*.35,0],[-W*.5,-L*.55],[-W*.12,-L*.93],[W*.1,-L],[W*.5,-L*.5],[W*.4,0]];const q=g.createLinearGradient(-W,0,W,0);q.addColorStop(0,'#7b8090');q.addColorStop(.4,'#3c404c');q.addColorStop(.52,'#23262e');q.addColorStop(1,'#14161b');W3.poly(P);g.fillStyle=q;g.fill();g.strokeStyle='#07080b';g.lineWidth=.9;g.stroke();g.strokeStyle='rgba(205,215,235,.6)';g.lineWidth=.5;g.beginPath();g.moveTo(-W*.36,-2);g.lineTo(-W*.48,-L*.55);g.lineTo(-W*.1,-L*.93);g.stroke();
  if(L>20){const a=.35+.65*Math.max(0,w6S(t,-i*.8));g.strokeStyle=`rgba(255,62,48,${a})`;g.lineWidth=.95;g.beginPath();g.moveTo(W*.1,-L*.14);g.lineTo(W*.1,-L*.4);g.lineTo(-W*.12,-L*.48);g.lineTo(-W*.08,-L*.72);g.stroke()}};
 const fan=(P,n,r,L,W,k)=>{for(let i=0;i<n;i++){const u=i/(n-1),q=w6B(P,u);g.save();g.translate(q[0],q[1]);g.rotate(w6L(r[0],r[1],u)+w6S(t,k-u)*.022);blade(w6L(L[0],L[1],Math.pow(u,.85)),W,i+k);g.restore()}};
 // tail wing
 fan([[8,10],[12,14],[18,18]],5,[3.05,2.35],[30,40],7.6,3);fan([[12,14],[15,16],[18,18]],4,[2.9,2.4],[15,20],6,1);
 const U=[[4,0],[18,0],[29,-26]];fan(U,11,[2.15,.62],[28,66],8.4,0);fan(U,9,[1.95,.7],[16,34],7,2);fan(U,7,[1.75,.75],[9,17],6,4);
 // arm + shoulder cap
 for(const[w,c]of[[7,'#07080b'],[5.4,'#33363f'],[1.6,'#767c8b']]){g.strokeStyle=c;g.lineWidth=w;g.lineCap='round';g.beginPath();g.moveTo(...U[0]);g.quadraticCurveTo(...U[1],...U[2]);g.stroke()}
 W3.plate([[24,-34],[33,-41],[37,-28],[33,-18],[25,-20]],'#3a3e49','#07080b',{hiN:2,lw:1});
 for(const[x,y,r]of[[29,-26,4.6],[17,17,4]]){g.fillStyle='#07080b';g.beginPath();g.arc(x,y,r+.8,0,7);g.fill();g.fillStyle='#5b606e';g.beginPath();g.arc(x,y,r,0,7);g.fill();g.fillStyle='#1c1e25';g.beginPath();g.arc(x,y,r*.62,0,7);g.fill();g.fillStyle=`rgba(255,70,55,${.65+.35*w6S(t)})`;g.beginPath();g.arc(x,y,r*.3,0,7);g.fill()}
 // back unit
 W3.thruster(7,14,-.32,20,'rgba(235,250,255,.98)','90,170,255',t,1);W3.plate([[-3,-8],[6,-9],[11,0],[8,11],[2,17],[-3,18]],'#30333c','#07080b',{hiN:2,lw:1});g.fillStyle='#ff4636';g.fillRect(-3,1,4.6,1.4);g.restore()},
 fx(t,x,y){g.save();g.globalCompositeOperation='lighter';for(let i=0;i<9;i++){const q=(t/900+i/9)%1,s=i%2?1:-1;g.fillStyle=i%3?`rgba(120,190,255,${(1-q)*.8})`:`rgba(255,80,60,${(1-q)*.8})`;g.beginPath();g.arc(x+s*(8+q*9)+Math.sin(i*4)*3,y-12+q*40,1.5-q*.9,0,7);g.fill()}g.restore()}};

/* 5 ไอพ่นเงา: stealth fighter panels, orange vents, four burners */
WNG.w6e={au:'255,130,40',n:'ปีกไอพ่นเงา',fl:()=>0,draw(t,far){const p=.5+.5*w6S(t),D='#3b3e45',K='#0a0b0d',f=w6S(t)*.02;g.save();g.lineJoin='round';w6Z(.68,2);
 const vent=(x,y,a,n,w)=>{g.save();g.translate(x,y);g.rotate(a);if(GFX>0)w6Gl(n*1.6,0,11,'255,130,40',.28+.25*p);g.fillStyle='#140c06';g.fillRect(-1.4,-w/2-1.2,n*3.2+1.4,w+2.4);for(let i=0;i<n;i++){g.fillStyle=`rgba(255,${118+50*p|0},36,1)`;g.beginPath();g.moveTo(i*3.2,-w/2);g.lineTo(i*3.2+1.9,-w/2);g.lineTo(i*3.2+.9,w/2);g.lineTo(i*3.2-1,w/2);g.fill()}g.restore()},
 ln=(...a)=>W3.line(...a);
 g.save();g.rotate(f);
 // outer small fin, inner tail fin
 W3.plate([[44,-22],[84,6],[82,14],[50,2],[42,-8]],'#4a4d55',K,{hiN:1});ln(52,-12,76,8,'rgba(0,0,0,.5)',.8);
 W3.plate([[14,14],[22,16],[33,46],[31,54],[21,40]],'#33363d',K,{hiN:1});
 // main down-swept blade
 W3.plate([[30,-26],[50,-20],[60,4],[84,60],[78,70],[44,30],[34,6]],D,K,{hiN:2});W3.plate([[48,-14],[58,6],[78,54],[75,58],[50,18]],'#4c5059',K,{hi:false,lw:.7});ln(40,-8,72,54,'rgba(0,0,0,.45)',.8);ln(44,26,58,22,'rgba(0,0,0,.5)',.8);g.fillStyle='#ff8a2a';g.fillRect(74,55,4,2.4);
 // thruster pod + outer burner
 W3.thruster(35,33,-.2,28,'rgba(255,246,220,.98)','255,125,40',t,2);W3.plate([[27,-6],[40,-6],[44,14],[41,30],[30,30],[27,14]],'#42454d',K,{hiN:2});vent(32,18,1.35,3,7);ln(28,4,42,4,'rgba(0,0,0,.6)',.9);
 // shoulder intake
 W3.plate([[26,-56],[36,-60],[38,-46],[52,-30],[54,-14],[38,-2],[25,-12],[22,-32]],'#474b54',K,{hiN:3});W3.plate([[28,-42],[36,-40],[46,-26],[44,-14],[34,-10],[28,-20]],'#373a42',K,{hi:false,lw:.7});vent(34,-25,.5,4,5.4);g.fillStyle='#ff9a3a';g.beginPath();g.moveTo(33,-56);g.lineTo(35,-57);g.lineTo(36,-46);g.lineTo(34,-46);g.fill();ln(26,-34,38,-46,'rgba(255,255,255,.2)',.7);
 g.restore();
 // link + back unit with inner burner
 W3.plate([[8,-16],[26,-22],[27,-10],[10,-2]],'#2c2f35',K,{hiN:1});W3.thruster(11,20,-.06,26,'rgba(255,246,220,.98)','255,125,40',t,1);W3.plate([[3,-26],[13,-28],[18,-14],[17,12],[14,18],[6,18],[3,8]],'#474b54',K,{hiN:2});vent(8,6,.12,3,6);W3.plate([[-3,-20],[3,-20],[5,-8],[4,14],[-3,20]],'#5a5e68',K,{hiN:1});g.fillStyle='#ff8a2a';g.fillRect(-3,-7,4,1.5);g.restore()},
 fx(t,x,y){g.save();g.globalCompositeOperation='lighter';for(let i=0;i<14;i++){const q=(t/620+i/14)%1,s=i%2?1:-1,b=i%4<2?10:33;g.fillStyle=`rgba(255,${190-q*110|0},80,${(1-q)*.8})`;g.beginPath();g.arc(x+s*(b+q*4)+Math.sin(i*5)*3,y-4+q*46,1.7-q,0,7);g.fill()}g.restore()}};

/* 6 ห้วงลึกพลาสมา: black clawed bone frame, violet plasma skin with golden veins */
WNG.w6f={au:'170,90,255',n:'ปีกห้วงลึกพลาสมา',fl:()=>0,draw(t,far){const p=.5+.5*w6S(t),f=w6S(t),Wr=[25,-34];g.save();w6Z(.72,1);g.lineJoin='round';g.lineCap='round';
 const T=[[74+f*1.2,-66-f*2],[82+f*1.6,-22-f*1.4],[70+f,20],[46,58+f*1.4],[20,30+f]],In=[[62,-38],[62,-2],[50,22],[27,28],[8,14]];
 const skin=()=>{g.beginPath();g.moveTo(...Wr);g.lineTo(...T[0]);for(let i=1;i<5;i++){const c=In[i-1];g.quadraticCurveTo(c[0],c[1],...T[i])}g.quadraticCurveTo(...In[4],3,8);g.quadraticCurveTo(12,-10,...Wr);g.closePath()};
 skin();const q=g.createRadialGradient(Wr[0],Wr[1],2,Wr[0]+8,Wr[1]+10,88);q.addColorStop(0,'rgba(255,226,140,.98)');q.addColorStop(.16,'rgba(236,150,190,.94)');q.addColorStop(.42,'rgba(140,72,214,.9)');q.addColorStop(1,'rgba(66,28,128,.88)');g.fillStyle=q;g.fill();g.strokeStyle='rgba(200,140,255,.9)';g.lineWidth=1;g.stroke();
 g.save();skin();g.clip();if(GFX>0)g.globalCompositeOperation='lighter';
 for(let i=0;i<11;i++){const a=-.55+i*.215,sr=wSR(31+i*17);sr();let x=Wr[0],y=Wr[1],r=0;g.strokeStyle=`rgba(255,${200-i*4},110,${.4+.5*Math.max(0,w6S(t,-i*.7))})`;g.lineWidth=.8;g.beginPath();g.moveTo(x,y);for(let k=0;k<7;k++){r+=11+sr()*4;const b=a+(sr()-.5)*.2;x=Wr[0]+Math.cos(b)*r;y=Wr[1]+Math.sin(b)*r;g.lineTo(x,y)}g.stroke();g.fillStyle='rgba(255,236,170,.9)';g.beginPath();g.arc(x*.6+Wr[0]*.4,y*.6+Wr[1]*.4,.9,0,7);g.fill()}
 g.restore();
 const bone=(P,w)=>{for(let i=0;i<P.length-1;i++){const[a,b]=[P[i],P[i+1]],W=w*(1-i*.2);for(const[z,c]of[[W+1.5,'#050507'],[W,'#30313c'],[W*.32,'#8a8ca0']]){g.strokeStyle=c;g.lineWidth=z;g.beginPath();g.moveTo(...a);g.lineTo(...b);g.stroke()}}
  for(let i=1;i<P.length-1;i++){const r=w*.72;g.fillStyle='#050507';g.beginPath();g.arc(...P[i],r+.8,0,7);g.fill();g.fillStyle='#4c4e5e';g.beginPath();g.arc(...P[i],r,0,7);g.fill();g.fillStyle='#b9bccd';g.beginPath();g.arc(P[i][0]-.6,P[i][1]-.6,r*.35,0,7);g.fill()}
  const e=P[P.length-1],b=P[P.length-2],A=Math.atan2(e[1]-b[1],e[0]-b[0]);g.save();g.translate(...e);g.rotate(A);g.beginPath();g.moveTo(-2,-w*.75);g.quadraticCurveTo(7,-w*.9,14,w*.9+2.4);g.quadraticCurveTo(5,w*.7,-2,w*.75);g.closePath();g.fillStyle='#1c1d25';g.fill();g.strokeStyle='#050507';g.lineWidth=.8;g.stroke();g.strokeStyle='rgba(190,195,220,.7)';g.lineWidth=.6;g.beginPath();g.moveTo(-1,-w*.4);g.quadraticCurveTo(6,-w*.55,12,w*.7+1.4);g.stroke();g.restore()},
 mid=(a,b,u,o)=>[w6L(a[0],b[0],u)+o[0],w6L(a[1],b[1],u)+o[1]];
 bone([Wr,mid(Wr,T[3],.4,[2,-3]),mid(Wr,T[3],.72,[2,-1]),T[3]],3);bone([Wr,mid(Wr,T[2],.5,[4,-3]),T[2]],2.8);bone([Wr,mid(Wr,T[1],.5,[2,-4]),T[1]],2.8);bone([Wr,mid(Wr,T[0],.5,[0,-4]),T[0]],3.4);
 bone([[2,6],[13,-8],Wr],4.4);
 // thumb claw
 g.beginPath();g.moveTo(22,-36);g.quadraticCurveTo(15,-48,20,-58);g.quadraticCurveTo(21,-47,29,-38);g.closePath();g.fillStyle='#24252e';g.fill();g.strokeStyle='#050507';g.lineWidth=.9;g.stroke();
 g.fillStyle='#050507';g.beginPath();g.arc(...Wr,5.6,0,7);g.fill();g.fillStyle='#4c4e5e';g.beginPath();g.arc(...Wr,4.6,0,7);g.fill();g.fillStyle=`rgba(255,215,110,${.7+.3*p})`;g.beginPath();g.arc(...Wr,2.2,0,7);g.fill();if(GFX>0)w6Gl(...Wr,15,'255,205,110',.4+.25*p);
 // spine
 for(let i=0;i<4;i++){const y=-9+i*7,w=9-i*1.7;W3.plate([[-3,y],[w-3,y+1],[w+1,y-3.4],[w-1,y+5],[-3,y+7.4]],'#2b2c36','#050507',{hiN:1,lw:.8})}g.restore()},
 fx(t,x,y){g.save();g.globalCompositeOperation='lighter';for(let i=0;i<10;i++){const q=(t/1900+i/10)%1,s=i%2?1:-1;g.fillStyle=i%3?`rgba(180,110,255,${Math.sin(q*3.14)*.8})`:`rgba(255,215,120,${Math.sin(q*3.14)*.9})`;g.beginPath();g.arc(x+s*(22+i*11%52),y-8-q*62,1.4,0,7);g.fill()}g.restore()}};
for(const[i,k]of[...'abcdef'].entries()){const c='6'+k;WEV[c]='w6'+k;if(!EVS.includes(c))EVS.push(c);WFP['w6'+k]=i<3?[360,560,.1,.055]:[300,620,.07,.04]}
WGC.w6a=[255,226,140];WGC.w6b=[140,200,255];WGC.w6c=[180,215,255];WGC.w6d=[255,80,60];WGC.w6e=[255,140,60];WGC.w6f=[180,100,255];
window.__w6=(x,c,o,X,Y,t,S)=>{const og=g;g=x;x.save();x.translate(X,Y);x.scale(S,S);try{drawPlayer(Object.assign({x:0,y:0},o,{c}),0,0,t,true)}finally{x.restore();g=og}};for(const k of'abcdef')IT['t6'+k]={n:WNG['w6'+k].n,k:'eq',sl:'eye',ic:'pwing',ev:'6'+k,c:'#fff',w:1,s:1,d:''};window.__w6on=k=>{equip(addItem('t'+k,1));me._eb=null};
