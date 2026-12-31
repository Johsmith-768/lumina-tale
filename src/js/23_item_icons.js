/* ---------- item icons (drawn once, reused on the ground and in windows) ---------- */
/* ---------- item icons v2: shaded, outlined, per-item shapes ---------- */
const hx3=c=>{c=String(c||'#ccc');if(c.startsWith('rgb')){const q=c.match(/[\d.]+/g)||[];return[0,1,2].map(i=>Math.round(+q[i])||0)}c=c.replace('#','');if(c.length===3)c=c.split('').map(x=>x+x).join('');return[0,2,4].map(i=>parseInt(c.substr(i,2),16)||0)};
const shd=(c,k)=>{const a=hx3(c);return`rgb(${a.map(v=>Math.round(k>0?v+(255-v)*k:v*(1+k))).join(',')})`};
const OL='rgba(38,26,40,.92)';
/* fill the current path with a lit-from-top-left gradient, then outline it */
let RIMON=0;let SHM=0;function shade(col,x0,y0,x1,y1,lw){if(SHM===1){g.fillStyle=OL;g.fill();g.lineWidth=2.6;g.strokeStyle=OL;g.stroke();return}if(SHM===2)lw=0;const gr=g.createLinearGradient(x0,y0,x1,y1);gr.addColorStop(0,shd(col,.5));gr.addColorStop(.45,col);gr.addColorStop(1,shd(col,-.38));g.fillStyle=gr;g.fill();if(RIMON){const xa=Math.min(x0,x1),xb=Math.max(x0,x1),ya=Math.min(y0,y1),yb=Math.max(y0,y1),rg=g.createLinearGradient(xb+1,ya-1,xa-1,yb+1);rg.addColorStop(0,'rgba(255,250,228,.8)');rg.addColorStop(.32,'rgba(255,250,228,0)');rg.addColorStop(.7,'rgba(40,25,80,0)');rg.addColorStop(1,'rgba(40,25,80,.32)');g.save();g.clip();g.strokeStyle=rg;g.lineWidth=3.4;g.stroke();g.restore()}if(lw!==0){g.lineWidth=lw||1.3;g.strokeStyle=OL;g.stroke()}}
function orb(x,y,r,col){const gr=g.createRadialGradient(x-r*.35,y-r*.4,r*.1,x,y,r);gr.addColorStop(0,'#fff');gr.addColorStop(.3,shd(col,.35));gr.addColorStop(1,shd(col,-.35));g.fillStyle=gr;g.beginPath();g.arc(x,y,r,0,7);g.fill();g.lineWidth=1.2;g.strokeStyle=OL;g.stroke();g.fillStyle='rgba(255,255,255,.85)';el(x-r*.38,y-r*.42,r*.28,r*.2)}
function gold(x,y,w,h,r){g.beginPath();if(g.roundRect)g.roundRect(x,y,w,h,r);else g.rect(x,y,w,h);shade('#e8c45a',x,y,x+w,y+h,1.1)}
function rrp(x,y,w,h,r){g.beginPath();if(g.roundRect)g.roundRect(x,y,w,h,r);else g.rect(x,y,w,h)}
function holes(pts){for(const[x,y]of pts){g.fillStyle='#3a2a1a';g.beginPath();g.arc(x,y,1.5,0,7);g.fill();g.fillStyle='rgba(255,240,200,.7)';g.beginPath();g.arc(x+.4,y+.5,.6,0,7);g.fill()}}
function spark(x,y,r,c){g.fillStyle=c||'#fff';g.beginPath();for(let i=0;i<8;i++){const a=i*Math.PI/4,q=i%2?r*.3:r;g.lineTo(x+Math.cos(a)*q,y+Math.sin(a)*q)}g.closePath();g.fill()}
function stroke2(w,col,path){g.lineCap='round';g.lineJoin='round';g.strokeStyle=OL;g.lineWidth=w+2.2;g.beginPath();path();g.stroke();g.strokeStyle=col;g.lineWidth=w;g.beginPath();path();g.stroke();g.strokeStyle='rgba(255,255,255,.45)';g.lineWidth=Math.max(.8,w*.3);g.beginPath();path();g.stroke()}
const WOOD='#8a5a32',CRAFT='#d9bf7a';
/* per-item shape parameters; anything not listed falls back to its icon family */
const ICV={
 dagger:{L:17,W:6,b:'str',gd:'bar'},kris:{L:19,W:6,b:'wave',gd:'round',gem:'#7ee0f0'},gladius:{L:20,W:8,b:'leaf',gd:'bar',gem:'#e5484d'},ddag:{L:20,W:7,b:'ser',gd:'dragon',gem:'#ff3a2a'},w4dag:{L:18,W:7,b:'str',gd:'bar',hl:1},
 sword:{L:25,W:6,b:'str',gd:'bar'},blade:{L:29,W:6,b:'str',gd:'wing',gem:'#3d8bff'},saber:{L:27,W:6,b:'cur',gd:'round'},flame:{L:27,W:7,b:'flame',gd:'wing',gem:'#ff5a1a'},frostblade:{L:28,W:7,b:'ice',gd:'wing',gem:'#bfe8ff'},
 tsword:{L:30,W:10,b:'wide',gd:'bar',gem:'#9aa3ad'},dsword:{L:29,W:8,b:'ser',gd:'dragon',gem:'#ff3a2a'},w4swd:{L:27,W:8,b:'str',gd:'bar',hl:1},
 rod:{h:'orb'},wand:{h:'moon'},gstaff:{h:'crys'},astaff:{h:'aurora'},istaff:{h:'fire'},w4stf:{h:'orb',hl:1},
 bow:{v:'simple'},cbow:{v:'recurve'},gbow:{v:'hunter'},lbow:{v:'ice'},dbow:{v:'dragon'},w4bow:{v:'recurve',hl:1},
 mace:{h:'ball'},chain:{h:'flail'},smace:{h:'holy'},hmace:{h:'moon'},lmace:{h:'hammer'},w4mac:{h:'ball',hl:1},
 jur:{n:3},dkatar:{b:'ser'},ikatar:{b:'ice'},w4kat:{hl:1},
 cotton:{v:'shirt'},adv:{v:'vest'},chainm:{v:'chain'},mantle:{v:'robe'},srobe:{v:'robe'},fplate:{v:'plate'},darmor:{v:'scale'},frostplate:{v:'shard'},
 cap:{v:'cap'},helm:{v:'helm'},dhelm:{v:'horn'},qhat:{v:'hat'},tiara:{v:'tiara',gem:'#8fd3ff'},ftiara:{v:'tiara',gem:'#bfe8ff',m:'#dff3ff'},dcrown:{v:'crown'},skull:{v:'skull'},kbone:{v:'bone'},
 guard:{v:'wood'},bshield:{v:'kite'},dshield:{v:'dragon'},
 hood:{v:'hood'},muffler:{v:'scarf'},cmantle:{v:'cloak'},scape:{v:'fur'},fcape:{v:'flame'},pelt:{v:'pelt'},
 sandal:{v:'sandal'},boots:{v:'boot'},fboots:{v:'ice'},dboots:{v:'dragon'},
 clip:{v:'clip'},ring:{v:'ring'},rosary:{v:'rosary'},bracelet:{v:'bangle'},qring:{v:'diamond'},dring:{v:'fire'},
 bfly:{v:'bfly'},fly:{v:'fly'},bwing:{v:'bat'},impwing:{v:'imp'},
 core:{v:'hex'},lure:{v:'heart'},pfood:{v:'jelly'},dheart:{v:'heart'},dust:{v:'dust'},ecto:{v:'wisp'},escale:{v:'scale'},scale:{v:'scale'},icecore:{v:'cube'},jel:{v:'jelly'},lavarock:{v:'rock'},qtear:{v:'tear'},smithc:{v:'octa'},snowdust:{v:'flake'},spore:{v:'spore'},wcry:{v:'swirl'},
 bone:{v:'bone'},dfang:{v:'big'},fang:{v:'fang'},icefang:{v:'fang'},sting:{v:'sting'},tail:{v:'tail'},wood:{v:'twig'}};
let cardMob=null;
function iconBlade(I,V,col){const L=V.L||24,W=V.W||6,w=W/2;g.translate(-3,4);g.rotate(-.78);
 g.beginPath();
 if(V.b==='cur'){g.moveTo(-w,0);g.quadraticCurveTo(-w-3,-L*.6,w,-L);g.quadraticCurveTo(w+1,-L*.5,w,0)}
 else if(V.b==='wave'){g.moveTo(-w,0);for(let i=1;i<=6;i++){const y=-L*.85*i/6;g.lineTo(-w+Math.sin(i*1.6)*1.6*(1-i/7),y)}g.lineTo(0,-L);for(let i=6;i>=1;i--){const y=-L*.85*i/6;g.lineTo(w+Math.sin(i*1.6)*1.6*(1-i/7),y)}g.lineTo(w,0)}
 else if(V.b==='leaf'){g.moveTo(-w*.8,0);g.quadraticCurveTo(-w*1.25,-L*.6,0,-L);g.quadraticCurveTo(w*1.25,-L*.6,w*.8,0)}
 else if(V.b==='ser'){g.moveTo(-w,0);g.lineTo(-w,-L+W);g.lineTo(0,-L);g.lineTo(w,-L+W);for(let y=-L+W+3,i=0;y<-2;y+=3.2,i++)g.lineTo(i%2?w:w+2.4,y);g.lineTo(w,0)}
 else if(V.b==='flame'){g.moveTo(-w,0);g.lineTo(-w,-L*.4);g.quadraticCurveTo(-w-2,-L*.7,0,-L);g.quadraticCurveTo(w+3,-L*.75,w,-L*.5);g.quadraticCurveTo(w+2.5,-L*.3,w,0)}
 else if(V.b==='ice'){g.moveTo(-w,0);g.lineTo(-w-1,-L*.55);g.lineTo(-w+1,-L*.6);g.lineTo(0,-L);g.lineTo(w+1.5,-L*.7);g.lineTo(w,-L*.66);g.lineTo(w+1,-L*.3);g.lineTo(w,0)}
 else if(V.b==='wide'){g.moveTo(-w,0);g.lineTo(-w,-L+w*1.4);g.lineTo(0,-L);g.lineTo(w,-L+w*1.4);g.lineTo(w,0)}
 else{g.moveTo(-w,0);g.lineTo(-w,-L+W*.9);g.lineTo(0,-L);g.lineTo(w,-L+W*.9);g.lineTo(w,0)}
 g.closePath();{const gr=g.createLinearGradient(-w-1,0,w+1,0);gr.addColorStop(0,shd(col,.65));gr.addColorStop(.5,col);gr.addColorStop(.51,shd(col,-.18));gr.addColorStop(1,shd(col,-.4));g.fillStyle=gr;g.fill();g.lineWidth=1.2;g.strokeStyle=OL;g.stroke()}
 g.strokeStyle='rgba(255,255,255,.75)';g.lineWidth=.9;g.beginPath();g.moveTo(-w*.35,-2);g.lineTo(-w*.35,-L*.72);g.stroke();
 if(V.b==='flame'){g.fillStyle='rgba(255,220,90,.85)';g.beginPath();g.moveTo(w,-L*.45);g.quadraticCurveTo(w+5,-L*.6,w+1,-L*.8);g.quadraticCurveTo(w+2,-L*.6,w-1,-L*.5);g.fill()}
 if(V.b==='ice'){g.fillStyle='rgba(255,255,255,.8)';spark(w*.2,-L*.75,2.4)}
 if(V.hl)holes([[0,-L*.25],[0,-L*.42],[0,-L*.59],[0,-L*.76]]);
 const gs=V.gd||'bar',gc=V.b==='ser'||gs==='dragon'?'#7a1a14':null;
 if(gs==='wing'){g.beginPath();g.moveTo(-3,3);g.quadraticCurveTo(-9,2,-11,-4);g.quadraticCurveTo(-6,-1,0,-.5);g.quadraticCurveTo(6,-1,11,-4);g.quadraticCurveTo(9,2,3,3);g.closePath();shade('#e8c45a',-11,-4,11,3)}
 else if(gs==='round'){g.beginPath();g.ellipse(0,1.5,7,3,0,0,7);shade('#e8c45a',-7,-1,7,4)}
 else if(gs==='dragon'){g.beginPath();g.moveTo(-3,3.5);g.lineTo(-10,1);g.lineTo(-12,-5);g.lineTo(-7,-1);g.lineTo(0,-1);g.lineTo(7,-1);g.lineTo(12,-5);g.lineTo(10,1);g.lineTo(3,3.5);g.closePath();shade(gc,-12,-5,12,4)}
 else{gold(-8,-.5,16,4,2)}
 rrp(-2.3,3.5,4.6,V.L>=25?11:9,2);shade('#6b4423',-2,3,2,15);g.strokeStyle='rgba(0,0,0,.35)';g.lineWidth=.8;for(let y=6;y<(V.L>=25?14:12);y+=2.4){g.beginPath();g.moveTo(-2.2,y);g.lineTo(2.2,y+1.2);g.stroke()}
 orb(0,V.L>=25?16:14,V.gem?2.6:2.2,V.gem||'#e8c45a')}
function iconStaff(I,V,col){g.translate(-1,2);g.rotate(.55);const sc=V.hl?CRAFT:V.h==='crys'||V.h==='aurora'?'#d7d2e8':WOOD;rrp(-2,-10,4,30,2);shade(sc,-2,0,2,0);
 if(V.hl)holes([[0,-2],[0,3],[0,8],[0,13]]);
 if(V.h==='moon'){g.beginPath();g.arc(0,-16,8,.6*Math.PI,2.4*Math.PI);g.arc(2.5,-17.5,6,2.4*Math.PI,.6*Math.PI,true);g.closePath();shade('#e8c45a',-8,-24,8,-8);orb(0,-15,3.4,col)}
 else if(V.h==='crys'){for(const[dx,h,a]of[[-4,10,-.35],[4,9,.35],[0,14,0]]){g.save();g.translate(dx*.6,-10);g.rotate(a);g.beginPath();g.moveTo(-2.8,0);g.lineTo(-2.8,-h+3);g.lineTo(0,-h);g.lineTo(2.8,-h+3);g.lineTo(2.8,0);g.closePath();shade(col,-3,-h,3,0,1);g.restore()}gold(-4,-12,8,4,1.5)}
 else if(V.h==='aurora'){g.strokeStyle=OL;g.lineWidth=3.6;g.beginPath();g.arc(0,-17,8,0,7);g.stroke();g.strokeStyle='#e8c45a';g.lineWidth=2;g.beginPath();g.arc(0,-17,8,0,7);g.stroke();orb(0,-17,4.6,col);spark(-8,-25,2.4,'#fff');spark(8,-10,1.8,'#fff')}
 else if(V.h==='fire'){g.fillStyle='rgba(255,150,40,.85)';for(const[a,l]of[[-.6,13],[0,16],[.6,13]]){g.beginPath();g.moveTo(-3,-14);g.quadraticCurveTo(Math.sin(a)*l-3,-14-Math.cos(a)*l,Math.sin(a)*l,-14-Math.cos(a)*l);g.quadraticCurveTo(Math.sin(a)*l*.5+3,-16,3,-14);g.fill()}gold(-5,-12,10,4,1.5);orb(0,-16,5.4,col)}
 else{gold(-4.5,-12.5,9,4,1.5);orb(0,-16,V.hl?5:5.6,col)}}
function iconBow(I,V,col){g.translate(2,0);const lc=col,P=()=>{if(V.v==='recurve'||V.v==='dragon'){g.moveTo(3,-19);g.quadraticCurveTo(-2,-17,-6,-10);g.quadraticCurveTo(-11,0,-6,10);g.quadraticCurveTo(-2,17,3,19)}else{g.moveTo(2,-19);g.quadraticCurveTo(-16,0,2,19)}};
 g.strokeStyle='rgba(240,240,240,.95)';g.lineWidth=1;g.beginPath();g.moveTo(2.5,-18.5);g.lineTo(2.5,18.5);g.stroke();
 stroke2(V.v==='simple'?3.2:3.8,lc,P);
 if(V.v==='hunter'){g.fillStyle='#4f8a3a';for(const y of[-10,10]){g.beginPath();g.ellipse(-7.5,y,2.2,4,y<0?.5:-.5,0,7);g.fill()}}
 if(V.v==='ice'){g.fillStyle='rgba(255,255,255,.95)';spark(2,-19,3.2);spark(2,19,3.2);spark(-7,0,2)}
 if(V.v==='dragon'){for(const s of[-1,1]){g.beginPath();g.moveTo(3,-19*s);g.lineTo(8,-21*s);g.lineTo(4,-15*s);g.closePath();shade('#f1e6c8',3,-21*s,8,-15*s,1)}}
 rrp(-10,-4,5,8,1.5);shade(V.v==='hunter'?'#3a2a1a':'#5a3a1b',-10,-4,-5,4,1);
 if(V.hl)holes([[-7.5,-9],[-9,-5.5],[-9,6],[-7.5,9.5]])}
function iconMace(I,V,col){g.translate(2,3);g.rotate(-.62);rrp(-2,-4,4,21,2);shade(V.hl?CRAFT:WOOD,-2,0,2,0);gold(-3,14,6,4,1.5);
 if(V.h==='flail'){g.strokeStyle=OL;g.lineWidth=1.2;stroke2(1.4,'#b8c0cc',()=>{for(let i=0;i<5;i++){g.moveTo(1+i*2.1,-6-i*2.4);g.ellipse(1+i*2.1,-6-i*2.4,1.3,1.9,.7,0,7)}});const cx=11,cy=-17;g.fillStyle=OL;for(let i=0;i<8;i++){const a=i*Math.PI/4;g.beginPath();g.moveTo(cx+Math.cos(a)*5,cy+Math.sin(a)*5);g.lineTo(cx+Math.cos(a+.2)*8.5,cy+Math.sin(a+.2)*8.5);g.lineTo(cx+Math.cos(a+.4)*5,cy+Math.sin(a+.4)*5);g.fill()}orb(cx,cy,5.8,col)}
 else if(V.h==='holy'){for(const s of[-1,1]){g.beginPath();g.moveTo(0,-10);g.quadraticCurveTo(10*s,-16,12*s,-8);g.quadraticCurveTo(7*s,-9,0,-6);g.closePath();shade('#fff7d6',0,-16,12*s,-6)}gold(-2,-21,4,14,1.2);gold(-6,-17,12,3.5,1.2);orb(0,-12,2.6,'#fff2a0')}
 else if(V.h==='moon'){g.beginPath();g.arc(0,-13,9,.62*Math.PI,2.38*Math.PI);g.arc(0,-16.5,6.6,2.38*Math.PI,.62*Math.PI,true);g.closePath();shade(col,-9,-22,9,-4);orb(0,-8,2.6,'#bfe8ff')}
 else if(V.h==='hammer'){rrp(-10,-17,20,11,2.5);shade('#4a2a20',-10,-17,10,-6);g.strokeStyle=col;g.lineWidth=1.5;g.beginPath();g.moveTo(-7,-15);g.lineTo(-3,-11);g.lineTo(-5,-8);g.moveTo(4,-16);g.lineTo(2,-12);g.lineTo(6,-9);g.stroke();g.fillStyle='rgba(255,200,90,.9)';el(-3,-11,1.2,1.2);el(2,-12,1,1)}
 else{g.fillStyle=OL;for(let i=0;i<6;i++){const a=i*Math.PI/3+.2;g.beginPath();g.moveTo(Math.cos(a)*6.5,-11+Math.sin(a)*6.5);g.lineTo(Math.cos(a+.25)*10,-11+Math.sin(a+.25)*10);g.lineTo(Math.cos(a+.5)*6.5,-11+Math.sin(a+.5)*6.5);g.fill()}orb(0,-11,7.6,col);orb(0,-11,2.2,'#e8c45a')}
 if(V.hl)holes([[0,0],[0,4],[0,8],[0,12]])}
function iconKatar(I,V,col){g.translate(0,3);g.rotate(-.45);const n=V.n||2,xs=n===3?[-7,0,7]:[-5,5];
 for(const dx of xs){const L=dx===0&&n===3?22:19;g.beginPath();if(V.b==='ser'){g.moveTo(dx-3,3);g.lineTo(dx-3,-L+5);g.lineTo(dx,-L);g.lineTo(dx+3,-L+5);for(let y=-L+8,i=0;y<1;y+=3,i++)g.lineTo(i%2?dx+3:dx+4.6,y);g.lineTo(dx+3,3)}else if(V.b==='ice'){g.moveTo(dx-3,3);g.lineTo(dx-3.6,-L*.5);g.lineTo(dx,-L);g.lineTo(dx+4,-L*.6);g.lineTo(dx+3,3)}else{g.moveTo(dx-3,3);g.lineTo(dx,-L);g.lineTo(dx+3,3)}g.closePath();const gr=g.createLinearGradient(dx-3,0,dx+3,0);gr.addColorStop(0,shd(col,.6));gr.addColorStop(.5,col);gr.addColorStop(.51,shd(col,-.2));gr.addColorStop(1,shd(col,-.42));g.fillStyle=gr;g.fill();g.lineWidth=1.1;g.strokeStyle=OL;g.stroke()}
 rrp(-11,2,22,6,2);shade(V.hl?CRAFT:'#4a3a2a',-11,2,11,8);for(const dx of[-6,6]){rrp(dx-2,8,4,8,1);shade('#6b4423',dx-2,8,dx+2,16)}rrp(-6,13,12,3,1);shade('#6b4423',-6,13,6,16);
 if(V.hl)holes([[-7.5,5],[-2.5,5],[2.5,5],[7.5,5]]);if(V.b==='ice')spark(5,-14,2.4,'#fff')}
function iconArmor(I,V,col){const v=V.v||'shirt';
 if(v==='shard'){g.beginPath();g.moveTo(-12,-8);g.lineTo(6,-13);g.lineTo(13,-2);g.lineTo(8,12);g.lineTo(-6,9);g.lineTo(-13,3);g.closePath();shade(col,-13,-13,13,12);g.strokeStyle='rgba(255,255,255,.7)';g.lineWidth=1;g.beginPath();g.moveTo(-8,-5);g.lineTo(4,-9);g.stroke();return}
 const robe=v==='robe';g.beginPath();g.moveTo(-7,-14);g.quadraticCurveTo(0,-10,7,-14);g.lineTo(14,-10);g.lineTo(16,-1);g.lineTo(10,0);g.lineTo(10,robe?16:13);g.lineTo(-10,robe?16:13);g.lineTo(-10,0);g.lineTo(-16,-1);g.lineTo(-14,-10);g.closePath();shade(col,-16,-14,16,16);
 if(v==='vest'){g.fillStyle=shd(col,-.35);g.beginPath();g.moveTo(-3,-12);g.lineTo(0,2);g.lineTo(3,-12);g.fill();rrp(-10,4,20,3.4,1);shade('#6b4423',-10,4,10,7.4,1);gold(-2,3.6,4,4,1)}
 else if(v==='chain'){g.strokeStyle='rgba(40,40,50,.45)';g.lineWidth=.8;for(let y=-8;y<12;y+=3)for(let x=-8+(y%2?1.5:0);x<9;x+=3){g.beginPath();g.arc(x,y,1.2,0,7);g.stroke()}}
 else if(v==='robe'){g.strokeStyle='#e8c45a';g.lineWidth=1.6;g.beginPath();g.moveTo(0,-11);g.lineTo(0,15.5);g.moveTo(-10,15);g.lineTo(10,15);g.stroke();orb(0,-7,1.8,'#e8c45a')}
 else if(v==='plate'||v==='scale'){for(const s of[-1,1]){g.beginPath();g.ellipse(12*s,-9,6,4.5,.3*s,0,7);shade(shd(col,.15),12*s-6,-13,12*s+6,-5)}
  if(v==='scale'){g.fillStyle=shd(col,-.3);for(let y=-6;y<12;y+=4)for(let x=-8+(y%8?2:0);x<9;x+=4){g.beginPath();g.arc(x,y,2,0,Math.PI);g.fill()}}
  else{g.strokeStyle='rgba(255,255,255,.55)';g.lineWidth=1.2;g.beginPath();g.moveTo(-6,-8);g.quadraticCurveTo(0,-4,6,-8);g.moveTo(-6,0);g.quadraticCurveTo(0,4,6,0);g.stroke()}
  orb(0,-3,2.2,v==='scale'?'#ffd54a':'#bfe8ff')}
 else{g.fillStyle='rgba(0,0,0,.12)';g.fillRect(-10,5,20,2.5)}}
function iconHead(I,V,col){const v=V.v||I.ic;
 if(v==='cap'){g.beginPath();g.arc(0,4,12,Math.PI,0);g.closePath();shade(col,-12,-8,12,4);g.beginPath();g.ellipse(9,4.5,9,3,0,0,7);shade(shd(col,-.15),0,2,18,7);orb(0,-8,1.8,shd(col,.3))}
 else if(v==='helm'||v==='horn'){g.beginPath();g.moveTo(-12,8);g.lineTo(-12,-2);g.quadraticCurveTo(-12,-14,0,-14);g.quadraticCurveTo(12,-14,12,-2);g.lineTo(12,8);g.lineTo(5,8);g.lineTo(5,0);g.lineTo(-5,0);g.lineTo(-5,8);g.closePath();shade(col,-12,-14,12,8);g.fillStyle='rgba(0,0,0,.55)';g.fillRect(-5,1,10,2);gold(-1.5,-14,3,12,1);
  if(v==='horn')for(const s of[-1,1]){g.beginPath();g.moveTo(9*s,-8);g.quadraticCurveTo(19*s,-10,17*s,-20);g.quadraticCurveTo(14*s,-12,8*s,-12);g.closePath();shade('#f1e6c8',8*s,-20,18*s,-8)}}
 else if(v==='hat'){g.beginPath();g.ellipse(0,5,17,4.5,0,0,7);shade(shd(col,-.1),-17,1,17,9);g.beginPath();g.moveTo(-9,4);g.quadraticCurveTo(-9,-12,0,-12);g.quadraticCurveTo(9,-12,9,4);g.closePath();shade(col,-9,-12,9,4);g.fillStyle='#c8343a';g.fillRect(-9,0,18,3);g.beginPath();g.moveTo(6,-1);g.quadraticCurveTo(16,-16,14,-6);g.closePath();shade('#f6f2e8',6,-16,16,-1,1)}
 else if(v==='tiara'){const m=V.m||'#cfd6e0';g.beginPath();g.moveTo(-14,6);g.quadraticCurveTo(0,-2,14,6);g.lineTo(12,9);g.quadraticCurveTo(0,2,-12,9);g.closePath();shade(m,-14,-2,14,9);g.beginPath();g.moveTo(-5,3);g.lineTo(0,-10);g.lineTo(5,3);g.closePath();shade(m,-5,-10,5,3);orb(0,-1,3,V.gem||col);orb(-9,4,1.6,V.gem||col);orb(9,4,1.6,V.gem||col)}
 else if(v==='crown'){g.beginPath();g.moveTo(-14,9);g.lineTo(-14,-6);g.lineTo(-7,1);g.lineTo(0,-13);g.lineTo(7,1);g.lineTo(14,-6);g.lineTo(14,9);g.closePath();shade('#f2c33a',-14,-13,14,9);g.fillStyle='#b8341f';g.fillRect(-14,5,28,4);g.strokeStyle=OL;g.lineWidth=1.1;g.strokeRect(-14,5,28,4);orb(0,-1,3,'#e2352f');orb(-9,1,2,'#3d8bff');orb(9,1,2,'#3d8bff');for(const[x,y]of[[-14,-6],[0,-13],[14,-6]])orb(x,y,1.8,'#fff3b0')}
 else if(v==='skull'){g.beginPath();g.moveTo(-11,4);g.quadraticCurveTo(-13,-14,0,-14);g.quadraticCurveTo(13,-14,11,4);g.lineTo(6,6);g.lineTo(6,10);g.lineTo(-6,10);g.lineTo(-6,6);g.closePath();shade(col,-13,-14,13,10);g.fillStyle='#2a1a20';el(-5,-2,3.4,3.8);el(5,-2,3.4,3.8);g.beginPath();g.moveTo(0,2);g.lineTo(-1.6,5);g.lineTo(1.6,5);g.fill();g.fillStyle='#ff5a3a';el(-5,-2,1,1);el(5,-2,1,1)}
 else if(v==='bone'){for(const[x,a]of[[-10,-.4],[-4,-.15],[4,.15],[10,.4]]){g.save();g.translate(x,4);g.rotate(a);rrp(-2,-14,4,14,2);shade('#efe9da',-2,-14,2,0,1);g.restore()}g.beginPath();g.ellipse(0,6,14,4,0,0,7);shade('#d8d0bc',-14,2,14,10)}
 else if(v==='ribbon'){for(const s of[-1,1]){g.beginPath();g.moveTo(0,0);g.quadraticCurveTo(10*s,-14,15*s,-7);g.quadraticCurveTo(12*s,0,15*s,8);g.quadraticCurveTo(8*s,10,0,0);g.closePath();shade(col,0,-12,15*s,8)}orb(0,0,4,col)}
 else if(v==='bandana'){rrp(-15,-6,30,11,5);shade(col,-15,-6,15,5);g.beginPath();g.moveTo(10,2);g.lineTo(17,13);g.lineTo(13,13);g.lineTo(8,5);g.closePath();shade(col,8,2,17,13);g.fillStyle='rgba(255,255,255,.85)';for(const[x,y]of[[-8,-1],[-1,1],[6,-2]])el(x,y,1.4,1.4)}}
function iconShield(I,V,col){const v=V.v||'wood';
 if(v==='wood'){g.beginPath();g.arc(0,0,15,0,7);shade('#a8743c',-15,-15,15,15);g.strokeStyle='rgba(60,30,10,.5)';g.lineWidth=1;for(const x of[-5,5]){g.beginPath();g.moveTo(x,-14);g.lineTo(x,14);g.stroke()}g.strokeStyle=OL;g.lineWidth=2.6;g.beginPath();g.arc(0,0,13.5,0,7);g.stroke();g.strokeStyle='#9aa3ad';g.lineWidth=1.4;g.stroke();orb(0,0,4,'#c9d1dd');return}
 g.beginPath();g.moveTo(-13,-14);g.quadraticCurveTo(0,-17,13,-14);g.lineTo(12,2);g.quadraticCurveTo(8,12,0,17);g.quadraticCurveTo(-8,12,-12,2);g.closePath();shade(v==='dragon'?col:'#9aa3ad',-13,-17,13,17);
 if(v==='dragon'){g.fillStyle=shd(col,-.3);for(let y=-10;y<10;y+=4.4)for(let x=-8+(y%8?2:0);x<9;x+=4.2){g.beginPath();g.arc(x,y,2.1,0,Math.PI);g.fill()}g.beginPath();g.moveTo(0,-9);g.lineTo(5,0);g.lineTo(0,9);g.lineTo(-5,0);g.closePath();shade('#ffd54a',-5,-9,5,9,1)}
 else{g.strokeStyle='rgba(255,255,255,.55)';g.lineWidth=1.2;g.beginPath();g.moveTo(-9,-11);g.lineTo(-9,2);g.stroke();g.fillStyle='#5a6270';for(const[x,y]of[[-9,-11],[9,-11],[-8,4],[8,4],[0,12]])el(x,y,1.2,1.2);gold(-2,-12,4,24,1);gold(-10,-3,20,4,1)}}
function iconCape(I,V,col){const v=V.v||'hood';
 if(v==='scarf'){g.beginPath();g.ellipse(0,-6,14,6,0,0,7);shade(col,-14,-12,14,0);g.fillStyle='rgba(255,255,255,.2)';g.fillRect(-14,-7,28,2);rrp(3,-2,7,17,2);shade(shd(col,-.1),3,-2,10,15);g.fillStyle='rgba(255,255,255,.8)';for(const x of[4,6,8])g.fillRect(x,14,1,3);return}
 if(v==='pelt'){g.beginPath();g.moveTo(-14,-8);g.quadraticCurveTo(-4,-14,4,-10);g.quadraticCurveTo(14,-12,14,-2);g.lineTo(11,4);g.lineTo(13,12);g.lineTo(4,9);g.lineTo(-2,14);g.lineTo(-6,8);g.lineTo(-14,10);g.lineTo(-11,1);g.closePath();shade(col,-14,-14,14,14);return}
 g.beginPath();g.moveTo(-6,-12);g.quadraticCurveTo(0,-15,6,-12);g.quadraticCurveTo(11,0,15,13);
 if(v==='flame'){for(let i=0;i<5;i++){const x=15-i*7.5;g.quadraticCurveTo(x-2,9,x-3.75,15);g.quadraticCurveTo(x-5.5,10,x-7.5,13)}}else g.quadraticCurveTo(0,16,-15,13);
 g.quadraticCurveTo(-11,0,-6,-12);g.closePath();shade(col,-15,-15,15,16);
 if(v==='hood'){g.beginPath();g.ellipse(0,-11,7,5,0,Math.PI,0);g.closePath();shade(shd(col,-.2),-7,-16,7,-11,1)}
 if(v==='fur'){g.fillStyle='#fff';for(let x=-7;x<=7;x+=3.5)el(x,-11,3,2.6);g.strokeStyle=OL;g.lineWidth=.8;g.beginPath();g.moveTo(-9,-11);g.quadraticCurveTo(0,-8,9,-11);g.stroke();spark(5,4,2.2,'#fff');spark(-6,8,1.6,'#fff')}
 if(v==='cloak'){g.strokeStyle='rgba(120,70,20,.55)';g.lineWidth=1.4;g.beginPath();g.moveTo(-12,8);g.lineTo(12,8);g.moveTo(-10,4);g.lineTo(10,4);g.stroke()}
 if(v==='flame'){g.fillStyle='rgba(255,230,120,.8)';el(-4,4,2,3);el(5,6,1.6,2.6)}
 orb(0,-11,2.4,'#e8c45a')}
function iconShoes(I,V,col){const v=V.v||'boot';
 if(v==='sandal'){g.beginPath();g.ellipse(0,8,15,4.5,0,0,7);shade('#c8a070',-15,4,15,12);g.strokeStyle=OL;g.lineWidth=3.2;g.beginPath();g.moveTo(-8,7);g.quadraticCurveTo(-4,-4,0,7);g.moveTo(1,7);g.quadraticCurveTo(6,-3,10,7);g.stroke();g.strokeStyle=col;g.lineWidth=1.8;g.stroke();return}
 g.beginPath();g.moveTo(-10,-14);g.lineTo(-1,-14);g.lineTo(-1,1);g.quadraticCurveTo(10,1,14,6);g.quadraticCurveTo(15,12,10,12);g.lineTo(-10,12);g.closePath();shade(col,-10,-14,15,12);
 rrp(-11,10,26,3.6,1.5);shade('#3a2a1a',-11,10,15,14,1);gold(-11,-15,11,3.2,1);
 if(v==='ice'){g.fillStyle='rgba(255,255,255,.9)';spark(-5,-5,2.6);spark(8,5,2);g.beginPath();g.moveTo(-1,-14);g.lineTo(3,-19);g.lineTo(2,-12);g.closePath();shade('#dff3ff',-1,-19,3,-12,1)}
 else if(v==='dragon'){g.fillStyle=shd(col,-.35);for(let y=-10;y<2;y+=4)for(const x of[-7,-3])el(x,y,1.6,1.2);for(const x of[11,14]){g.beginPath();g.moveTo(x-2,11);g.lineTo(x+2,14);g.lineTo(x,9);g.closePath();shade('#f1e6c8',x-2,9,x+2,14,.8)}}
 else{g.strokeStyle='rgba(0,0,0,.3)';g.lineWidth=.9;for(let y=-9;y<0;y+=3){g.beginPath();g.moveTo(-9,y);g.lineTo(-2,y);g.stroke()}}}
function iconSig(I,id){SGI=1;try{if(id==='lg_bow'){g.rotate(.5);g.translate(-8,0);g.scale(1.3,1.3);AST.bow(0,{})}else if(WSB[id]){g.rotate(.5);g.translate(-6,0);g.scale(1.45,1.45);sgBow(0,{},...WSB[id])}else{const wt=I.wt,k=wt==='staff'?[.86,20]:wt==='dagger'?[1.3,10]:wt==='katar'?[1.22,14]:wt==='mace'?[1.15,14]:[1,14];g.rotate(Math.PI/4);g.scale(k[0],k[0]);g.translate(0,k[1]);WSX[id](0)}}finally{SGI=0}}
function iconAcc(I,V,col){const v=V.v||'ring';
 if(v==='clip'){g.rotate(-.5);rrp(-14,-1.6,26,3.2,1.6);shade('#e8c45a',-14,-2,12,2,1);g.beginPath();for(let i=0;i<5;i++){const a=i*Math.PI*2/5-Math.PI/2;g.lineTo(9+Math.cos(a)*6,Math.sin(a)*6);g.lineTo(9+Math.cos(a+.63)*2.6,Math.sin(a+.63)*2.6)}g.closePath();shade(col,3,-6,15,6);orb(9,0,1.6,'#fff');return}
 if(v==='rosary'){g.fillStyle=col;for(let i=0;i<12;i++){const a=i/12*Math.PI*2;orb(Math.cos(a)*10,-3+Math.sin(a)*8,1.7,'#f6f2e8')}gold(-1.4,5,2.8,11,.8);gold(-4,8,8,2.6,.8);return}
 if(v==='bangle'){g.strokeStyle=OL;g.lineWidth=6;g.beginPath();g.ellipse(0,2,13,8,0,0,7);g.stroke();const gr=g.createLinearGradient(-13,-6,13,10);gr.addColorStop(0,shd(col,.6));gr.addColorStop(.5,col);gr.addColorStop(1,shd(col,-.4));g.strokeStyle=gr;g.lineWidth=4;g.stroke();g.strokeStyle='rgba(255,255,255,.7)';g.lineWidth=1;g.beginPath();g.ellipse(0,2,13,8,0,3.6,5.2);g.stroke();for(const x of[-7,0,7])orb(x,9.4,1.8,'#fff');return}
 const band=v==='diamond'?'#dfe6ef':'#e8c45a';g.strokeStyle=OL;g.lineWidth=5.6;g.beginPath();g.ellipse(0,5,10,8,0,0,7);g.stroke();const gr=g.createLinearGradient(-10,-3,10,13);gr.addColorStop(0,shd(band,.6));gr.addColorStop(.5,band);gr.addColorStop(1,shd(band,-.4));g.strokeStyle=gr;g.lineWidth=3.4;g.stroke();
 if(v==='diamond'){g.beginPath();g.moveTo(-6,-6);g.lineTo(-3,-11);g.lineTo(3,-11);g.lineTo(6,-6);g.lineTo(0,1);g.closePath();shade(col,-6,-11,6,1);g.strokeStyle='rgba(255,255,255,.8)';g.lineWidth=.8;g.beginPath();g.moveTo(-6,-6);g.lineTo(6,-6);g.moveTo(-1,-11);g.lineTo(-2,-6);g.lineTo(0,1);g.stroke();spark(5,-12,2.4,'#fff')}
 else{gold(-5,-6,10,4,1.5);orb(0,-7,4.6,col);if(v==='fire'){g.fillStyle='rgba(255,170,50,.85)';g.beginPath();g.moveTo(-3,-10);g.quadraticCurveTo(-1,-19,2,-14);g.quadraticCurveTo(4,-18,3,-10);g.fill()}}}
function iconWing(I,V,col){const v=V.v||'fly';g.translate(-2,0);
 if(v==='bat'||v==='imp'){g.beginPath();g.moveTo(-12,-12);g.lineTo(14,-14);g.lineTo(10,-4);g.quadraticCurveTo(7,-1,5,-4);g.lineTo(4,4);g.quadraticCurveTo(0,6,-2,2);g.lineTo(-4,10);g.quadraticCurveTo(-8,8,-10,6);g.closePath();shade(col,-12,-14,14,10);g.strokeStyle='rgba(255,255,255,.3)';g.lineWidth=.9;g.beginPath();g.moveTo(-12,-12);g.lineTo(10,-4);g.moveTo(-12,-12);g.lineTo(4,4);g.moveTo(-12,-12);g.lineTo(-4,10);g.stroke();if(v==='imp')spark(-12,-12,2.6,'#ffb454');return}
 g.beginPath();g.moveTo(-13,11);g.quadraticCurveTo(-12,-16,15,-14);g.quadraticCurveTo(7,-2,11,2);g.quadraticCurveTo(1,5,4,9);g.quadraticCurveTo(-6,9,-13,11);g.closePath();
 if(v==='fly'){g.fillStyle='rgba(220,235,255,.7)';g.fill();g.lineWidth=1.2;g.strokeStyle=OL;g.stroke();g.strokeStyle='rgba(90,100,120,.6)';g.lineWidth=.8;g.beginPath();g.moveTo(-12,10);g.lineTo(12,-12);g.moveTo(-8,4);g.lineTo(9,0);g.moveTo(-2,-6);g.lineTo(3,7);g.stroke();g.fillStyle='rgba(255,255,255,.7)';el(2,-8,4,2)}
 else{shade(col,-13,-14,15,11);g.fillStyle='rgba(40,20,60,.55)';el(4,-8,4,3);el(-4,4,3,2.4);g.fillStyle='rgba(255,255,255,.85)';el(4,-8,1.6,1.2);el(-4,4,1.2,1);g.strokeStyle='rgba(40,20,60,.45)';g.lineWidth=.8;g.beginPath();g.moveTo(-12,10);g.lineTo(12,-12);g.stroke()}}
function iconEtc(I,V,col){const v=V.v||I.ic;
 switch(v){
 case'hex':g.beginPath();for(let i=0;i<6;i++){const a=i*Math.PI/3+Math.PI/6;g.lineTo(Math.cos(a)*13,Math.sin(a)*13)}g.closePath();shade('#5a5f6a',-13,-13,13,13);orb(0,0,6,col);g.fillStyle=`rgba(${hx3(col)},.35)`;el(0,0,10,10);break;
 case'heart':g.beginPath();g.moveTo(0,13);g.bezierCurveTo(-16,2,-12,-14,0,-6);g.bezierCurveTo(12,-14,16,2,0,13);g.closePath();shade(col,-14,-14,14,13);g.fillStyle='rgba(255,255,255,.75)';el(-6,-5,3,2);g.fillStyle='rgba(255,200,80,.7)';el(2,2,2.4,2.4);break;
 case'dust':g.beginPath();g.moveTo(-10,-4);g.quadraticCurveTo(-14,13,0,13);g.quadraticCurveTo(14,13,10,-4);g.closePath();shade('#c8a878',-14,-4,14,13);g.beginPath();g.ellipse(0,-4,10,4,0,0,7);shade(col,-10,-8,10,0);for(const[x,y]of[[-6,-11],[2,-13],[7,-9]])spark(x,y,2,col);break;
 case'wisp':{const gr=g.createRadialGradient(0,0,2,0,0,14);gr.addColorStop(0,'rgba(255,255,255,.95)');gr.addColorStop(.5,`rgba(${hx3(col)},.6)`);gr.addColorStop(1,`rgba(${hx3(col)},0)`);g.fillStyle=gr;el(0,0,14,14);orb(0,2,6,col);g.fillStyle='#4a4a7a';el(-2,1,1,1.6);el(2.5,1,1,1.6);break}
 case'scale':g.beginPath();g.moveTo(0,-13);g.quadraticCurveTo(13,-8,10,4);g.quadraticCurveTo(6,12,0,13);g.quadraticCurveTo(-6,12,-10,4);g.quadraticCurveTo(-13,-8,0,-13);g.closePath();shade(col,-13,-13,13,13);g.strokeStyle='rgba(255,255,255,.5)';g.lineWidth=1;g.beginPath();g.moveTo(0,-10);g.lineTo(0,10);g.moveTo(-6,-4);g.quadraticCurveTo(0,0,6,-4);g.stroke();break;
 case'cube':g.beginPath();g.moveTo(0,-13);g.lineTo(12,-6);g.lineTo(0,1);g.lineTo(-12,-6);g.closePath();shade(shd(col,.4),-12,-13,12,1);g.beginPath();g.moveTo(-12,-6);g.lineTo(0,1);g.lineTo(0,14);g.lineTo(-12,7);g.closePath();shade(col,-12,-6,0,14);g.beginPath();g.moveTo(12,-6);g.lineTo(0,1);g.lineTo(0,14);g.lineTo(12,7);g.closePath();shade(shd(col,-.3),0,-6,12,14);spark(-5,-7,2,'#fff');break;
 case'jelly':g.beginPath();g.moveTo(-13,9);g.bezierCurveTo(-15,-8,-6,-12,0,-12);g.bezierCurveTo(6,-12,15,-8,13,9);g.quadraticCurveTo(0,13,-13,9);g.closePath();shade(col,-13,-12,13,12);g.fillStyle='rgba(255,255,255,.6)';el(-5,-5,3.4,2.2);break;
 case'rock':g.beginPath();g.moveTo(-13,6);g.lineTo(-10,-7);g.lineTo(-2,-12);g.lineTo(9,-9);g.lineTo(14,1);g.lineTo(9,11);g.lineTo(-6,12);g.closePath();shade('#4a2a20',-13,-12,14,12);g.strokeStyle=col;g.lineWidth=1.6;g.beginPath();g.moveTo(-8,-4);g.lineTo(-2,0);g.lineTo(-4,6);g.moveTo(5,-7);g.lineTo(3,-1);g.lineTo(9,3);g.stroke();g.fillStyle='rgba(255,220,120,.9)';el(-2,0,1.2,1.2);break;
 case'tear':g.beginPath();g.moveTo(0,-14);g.quadraticCurveTo(11,2,9,6);g.arc(0,5,9,0,Math.PI);g.quadraticCurveTo(-11,2,0,-14);g.closePath();shade(col,-10,-14,10,14);g.fillStyle='rgba(255,255,255,.85)';el(-3,2,2.4,3.6);spark(7,-9,2.6,'#fff');break;
 case'octa':g.beginPath();g.moveTo(0,-15);g.lineTo(11,0);g.lineTo(0,15);g.lineTo(-11,0);g.closePath();shade(col,-11,-15,11,15);g.strokeStyle='rgba(255,255,255,.7)';g.lineWidth=.9;g.beginPath();g.moveTo(-11,0);g.lineTo(11,0);g.moveTo(0,-15);g.lineTo(-3,0);g.lineTo(0,15);g.stroke();spark(8,-10,2.8,'#fff');spark(-9,9,1.8,'#fff');break;
 case'flake':g.strokeStyle=OL;g.lineWidth=3.6;const fl=()=>{g.beginPath();for(let i=0;i<6;i++){const a=i*Math.PI/3;g.moveTo(0,0);g.lineTo(Math.cos(a)*13,Math.sin(a)*13);g.moveTo(Math.cos(a)*7,Math.sin(a)*7);g.lineTo(Math.cos(a+.5)*10,Math.sin(a+.5)*10);g.moveTo(Math.cos(a)*7,Math.sin(a)*7);g.lineTo(Math.cos(a-.5)*10,Math.sin(a-.5)*10)}g.stroke()};g.lineCap='round';fl();g.strokeStyle='#eaf6ff';g.lineWidth=1.8;fl();break;
 case'spore':for(const[x,y,r]of[[-5,3,6],[5,4,5],[0,-5,6.4],[-8,-6,3],[9,-5,3]])orb(x,y,r,col);g.fillStyle='rgba(255,240,230,.9)';for(const[x,y]of[[-5,3],[0,-5],[5,4]])el(x+1,y+1,1.2,1.2);break;
 case'swirl':g.beginPath();g.moveTo(0,-14);g.lineTo(9,-3);g.lineTo(5,13);g.lineTo(-5,13);g.lineTo(-9,-3);g.closePath();shade(col,-9,-14,9,13);g.strokeStyle='rgba(255,255,255,.85)';g.lineWidth=1.2;g.beginPath();g.arc(0,2,5,0,Math.PI*1.5);g.arc(1,1,2.4,Math.PI*1.5,Math.PI*3);g.stroke();break;
 case'bone':g.rotate(-.7);rrp(-2.6,-10,5.2,20,2);shade(col,-3,0,3,0);for(const y of[-11,11])for(const x of[-2.6,2.6]){g.beginPath();g.arc(x,y,3.4,0,7);shade(col,x-3,y-3,x+3,y+3)}break;
 case'big':case'fang':{const s=v==='big'?1.15:1;g.scale(s,s);g.beginPath();g.moveTo(-9,-12);g.quadraticCurveTo(10,-12,7,14);g.quadraticCurveTo(-1,0,-9,-5);g.closePath();shade(col,-9,-12,10,14);g.beginPath();g.ellipse(-9,-8.5,2.6,4,0,0,7);shade(shd(col,-.25),-12,-12,-6,-4,1);g.strokeStyle='rgba(255,255,255,.7)';g.lineWidth=1;g.beginPath();g.moveTo(-3,-9);g.quadraticCurveTo(6,-7,5,7);g.stroke();if(I.c==='#cfefff')spark(6,-8,2.4,'#fff');break}
 case'sting':g.rotate(.7);g.beginPath();g.moveTo(0,-15);g.quadraticCurveTo(5,0,4,10);g.lineTo(-4,10);g.quadraticCurveTo(-5,0,0,-15);g.closePath();shade(col,-5,-15,5,10);g.fillStyle='#2a2117';for(const y of[2,6])g.fillRect(-4.4,y,8.8,2);break;
 case'tail':for(let i=0;i<4;i++){g.beginPath();g.ellipse(-9+i*5,8-i*4.6,4.4-i*.4,3.6,-.7,0,7);shade(col,-14+i*5,4-i*4.6,-4+i*5,12-i*4.6)}g.beginPath();g.moveTo(9,-9);g.quadraticCurveTo(15,-13,13,-4);g.quadraticCurveTo(12,-8,8,-6);g.closePath();shade('#2a2117',8,-13,15,-4,1);break;
 case'twig':stroke2(2.8,'#8a5a32',()=>{g.moveTo(-12,12);g.quadraticCurveTo(-2,2,10,-12);g.moveTo(-3,3);g.lineTo(-10,-4)});for(const[x,y,a]of[[10,-12,.4],[-10,-4,-.6],[3,-3,.9]]){g.save();g.translate(x,y);g.rotate(a);g.beginPath();g.ellipse(0,-3,2.6,4.6,0,0,7);shade('#4fae4a',-3,-8,3,2,1);g.restore()}break;
 default:g.beginPath();g.moveTo(0,-14);g.lineTo(12,-3);g.lineTo(0,14);g.lineTo(-12,-3);g.closePath();shade(col,-12,-14,12,14);g.fillStyle='rgba(255,255,255,.5)';g.beginPath();g.moveTo(0,-14);g.lineTo(5,-3);g.lineTo(-5,-3);g.fill()}}
/* CDV: cards whose picture differs from their monster (two cards of one monster) */
const CDV={c_mmoth:'f8mana',pc_c_mmoth:'f8mana'};function cardDM(id,ti){const T=MT[ti],o=T.dv,k=CDV[id];if(k)T.dv=k;try{drawMob({t:ti,rx:0,ry:0,fl:-1e9,atkA:-1e9,f:1,ph:0,hp:1,st:0},0,true)}finally{if(k)T.dv=o}}
function iconCard(I,id,col){if(!cardMob)iconCardMob();
 const tr=cardTier(id),mi=tr==='b'||tr==='w'||tr==='e',fr=(CTR[tr]||CTR.c)[1];
 rrp(-13,-17,26,34,3);shade(mi?'#fff0c8':'#f6efd9',-13,-17,13,17,1.4);rrp(-12,-16,24,32,2.6);g.lineWidth=1.8;g.strokeStyle=fr;g.stroke();rrp(-10.5,-14.5,21,22,2);{const gr=g.createLinearGradient(0,-14,0,8);gr.addColorStop(0,shd(col,.65));gr.addColorStop(1,shd(col,.2));g.fillStyle=gr;g.fill();g.lineWidth=1;g.strokeStyle=fr;g.stroke()}
 const ti=cardMob[id];let ok=false;if(ti!==undefined&&typeof drawMob==='function'){try{const T=MT[ti],oc=rcv(260,260);const sg=g;g=oc.getContext('2d');g.translate(130,190);
   try{cardDM(id,ti)}finally{g=sg}
   const D=oc.getContext('2d').getImageData(0,0,260,260).data;let x0=260,y0=260,x1=0,y1=0;for(let y=0;y<260;y+=2)for(let x=0;x<260;x+=2)if(D[(y*260+x)*4+3]>60){if(x<x0)x0=x;if(x>x1)x1=x;if(y<y0)y0=y;if(y>y1)y1=y}
   if(x1>x0&&y1>y0){const bw=x1-x0+2,bh=y1-y0+2,k=Math.min(19/bw,19/bh,1.2);g.save();rrp(-10.5,-14.5,21,22,2);g.clip();g.drawImage(oc,x0,y0,bw,bh,-bw*k/2,-3.5-bh*k/2,bw*k,bh*k);g.restore();ok=true}}catch(e){}}
 if(!ok){orb(0,-4,6,col)}
 g.fillStyle=fr;g.fillRect(-9,10,18,1.6);g.fillRect(-7,13,14,1.2);if(tr!=='c'){spark(10,-14,3,'#fff6c8')}if(tr==='e'){g.fillStyle='#e5484d';g.font='700 8px sans-serif';g.textAlign='center';g.fillText('★',-8.4,-9.6)}}
const GA={};/* own art of armour pieces: 25t */
/* outer line made from the solid parts of what is on the canvas (alpha^8, so glows get no line); goes under the picture. w = width in drawing units (v0.9.9922) */
function edgeUnder(src,w,col){const m=g.getTransform(),r=Math.max(.9,w*Math.hypot(m.a,m.b)),n=Math.max(10,Math.ceil(r*5)),c=document.createElement('canvas');c.width=src.width;c.height=src.height;const x=c.getContext('2d');x.drawImage(src,0,0);x.globalCompositeOperation='destination-in';for(let i=0;i<7;i++)x.drawImage(src,0,0);
 const b=document.createElement('canvas');b.width=c.width;b.height=c.height;const y=b.getContext('2d');y.drawImage(c,0,0);y.globalCompositeOperation='source-in';y.fillStyle=col||'#0a0c1a';y.fillRect(0,0,b.width,b.height);
 /* see-through parts (glass, feathers) must not turn dark: the line is a ring, its inside is cut out, one pixel in from the edge */
 const nc=()=>{const q=document.createElement('canvas');q.width=src.width;q.height=src.height;return q},R=nc(),z=R.getContext('2d'),H1=nc(),h1=H1.getContext('2d'),H2=nc(),h2=H2.getContext('2d');for(let i=0;i<n;i++){const a=i/n*6.2832;z.drawImage(b,Math.cos(a)*r,Math.sin(a)*r)}
 h1.drawImage(src,0,0);h1.globalCompositeOperation='destination-in';h1.drawImage(src,0,0);for(let i=0;i<4;i++)h2.drawImage(H1,0,0);h1.globalCompositeOperation='copy';h1.drawImage(H2,0,0);h1.globalCompositeOperation='destination-in';for(const[u,v]of[[1,0],[-1,0],[0,1],[0,-1]])h1.drawImage(H2,u,v);
 z.globalCompositeOperation='destination-out';z.drawImage(H1,0,0);
 return{solid:c,put(){g.save();g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.globalCompositeOperation='destination-over';g.drawImage(R,0,0);g.restore()}}}
/* icons: solid parts first, then the drawing again with every dark outline at 30% (thin lone lines stay), then the outer line */
function icOut(fn){const G=g,M=G.getTransform(),a=document.createElement('canvas');a.width=G.canvas.width;a.height=G.canvas.height;const x=a.getContext('2d');x.setTransform(M);x.lineCap=x.lineJoin='round';g=x;try{fn()}finally{g=G}
 const E=edgeUnder(a,.8),Q=CanvasRenderingContext2D.prototype;G.save();G.setTransform(1,0,0,1,0,0);G.drawImage(E.solid,0,0);G.restore();let fl=0;G.beginPath=function(){fl=0;Q.beginPath.call(this)};G.fill=function(...q){fl=1;Q.fill.apply(this,q)};G.stroke=function(...q){if(!fDk(this.strokeStyle)||(!fl&&this.lineWidth<=2.2))return Q.stroke.apply(this,q);const o=this.globalAlpha,l=this.lineWidth;this.globalAlpha=o*.3;this.lineWidth=l*.7;Q.stroke.apply(this,q);this.globalAlpha=o;this.lineWidth=l};
 G.save();try{fn()}finally{delete G.stroke;delete G.fill;delete G.beginPath;G.restore()}G.setTransform(M);E.put()}
const ICRAW={card:1,skin:1};
function drawIcon(I,id,S){S=S||2;const c=document.createElement('canvas');c.width=c.height=48*S;const old=g;g=c.getContext('2d',{willReadFrequently:true})/* v0.9.9958: every icon is read back twice (mark, PNG); on a phone each reading waited for the graphics chip */;g.scale(S,S);g.translate(24,24);const col=I.c||'#ccc',V=ICV[id]||{};g.lineCap='round';g.lineJoin='round';
 const BD=()=>{g.save();const M0=g.getTransform();try{if(isSig(id)&&!WSP[id]){iconSig(I,id);throw 0}if(MATI[id]){MATI[id]();throw 0}if(GA[id]){g.scale(1.08,1.08);GA[id](0);throw 0}switch(I.ic){
 case'xm':{g.translate(-24,-24);xmIcon(I.xi,0);break}
 case'pot':{g.beginPath();g.moveTo(-4,-9);g.lineTo(-4,-4);g.bezierCurveTo(-14,-1,-14,14,0,14);g.bezierCurveTo(14,14,14,-1,4,-4);g.lineTo(4,-9);g.closePath();g.fillStyle='rgba(235,245,255,.55)';g.fill();g.lineWidth=1.3;g.strokeStyle=OL;g.stroke();g.save();g.clip();g.beginPath();g.rect(-14,0,28,16);shade(col,-10,0,10,14,0);g.restore();g.fillStyle='rgba(255,255,255,.6)';el(-5,4,2,4);el(-1,-6,1,2);rrp(-5.5,-14,11,6,2);shade('#a8743c',-5,-14,5,-8,1.1);break}
 case'wing':iconWing(I,V,col);break;
 case'gem':case'fang':iconEtc(I,V,col);break;
 case'thread':{for(const[w,k]of[[4.6,'#3a4a78'],[2.8,'#dfe8ff'],[1,'#fff']]){g.beginPath();g.moveTo(-14,9);g.bezierCurveTo(-6,16,4,12,3,3);g.bezierCurveTo(2,-7,-11,-5,-8,3);g.bezierCurveTo(-5,11,10,5,14,-11);g.lineWidth=w;g.strokeStyle=k;g.stroke()}g.fillStyle='#fff';for(const[x,y,r]of[[8,-13,4.4],[-12,-7,3]]){g.beginPath();g.moveTo(x,y-r);g.quadraticCurveTo(x,y,x+r,y);g.quadraticCurveTo(x,y,x,y+r);g.quadraticCurveTo(x,y,x-r,y);g.quadraticCurveTo(x,y,x,y-r);g.fill()}break}
 case'dagger':case'sword':iconBlade(I,Object.assign({L:I.ic==='dagger'?17:25,W:6},V),I.c||'#e6ecf4');break;
 case'staff':iconStaff(I,V,I.c||'#ff8a3d');break;
 case'bow':iconBow(I,Object.assign({v:'simple'},V),I.c||'#8a5a2b');break;
 case'mace':iconMace(I,V,I.c||'#a9b2bf');break;
 case'katar':iconKatar(I,V,I.c||'#dfe4ec');break;
 case'armor':iconArmor(I,V,col);break;
 case'mpot':{g.save();g.translate(0,3);g.scale(.62,.62);try{mpB(I.mp,2200)}catch(e){}g.restore();break}
 case'skin':{g.save();g.translate(0,19);g.scale(.5,.5);try{drawChar0('sw',{skn:I.skn,f:1,wk:0,mv:0,sit:0,dead:0,hair:HAIR[0],hs:0,wt:'none',ax:[]},1500)}catch(e){}g.restore();break}
 case'ribbon':case'bandana':case'cap':case'crown':if(I.hv&&HMZ[I.hv]){g.scale(.92,.92);g.translate(-2,50);g.beginPath();g.arc(0,-42,11,0,7);g.fillStyle='#ffe2cc';g.fill();HMZ[I.hv](0)}else if(I.hv&&(HY[I.hv]||HVS.includes(I.hv))){g.scale(1.05,1.05);g.translate(-2,46);g.beginPath();g.arc(0,-42,11,0,7);g.fillStyle='#ffe2cc';g.fill();g.lineWidth=1.2;g.strokeStyle=OL;g.stroke();drawHeadNew(I.hv,0)}else iconHead(I,Object.assign({v:I.ic==='crown'?'tiara':I.ic},V),col);break;
 case'shield':if(SHV[id]){g.scale(1.55,1.55);shBody(SHV[id],0)}else iconShield(I,V,col);break;
 case'cape':iconCape(I,V,col);break;
 case'shoes':iconShoes(I,V,col);break;
 case'ring':if(AXV[id])iconAccX(id,col);else iconAcc(I,V,col);break;
 case'glass':case'patch':case'shades':case'rose':case'candy':case'fmask':case'hglass':case'mask':case'mustache':case'bubble':case'cat':case'flower':iconFace(I,col);break;
 case'box':rrp(-13,-5,26,19,2);shade(col,-13,-5,13,14);rrp(-15,-11,30,7,2);shade(shd(col,-.15),-15,-11,15,-4);gold(-2.5,-11,5,25,1);for(const s of[-1,1]){g.beginPath();g.ellipse(5*s,-14,6,3.6,.5*s,0,7);shade('#ffd84a',5*s-6,-18,5*s+6,-10,1)}break;
 case'pwing':{const W=WNG[WEV[I.ev]];if(W){g.save();g.translate(0,10);g.scale(.27,.27);for(const sd of[-1,1]){g.save();g.translate(sd*3,-30);g.scale(sd,1);g.rotate(-.12);W.draw(400,false);g.restore()}g.restore()}break}
 case'pshard':case'uprism':case'ucloak':case'uglass':case'uegg':case'acoin':case'tcoin':g.save();g.translate(-24,-24);g.scale(.6,.6);UIC[I.ic](g);g.restore();break;
 case'card':iconCard(I,id,col);if(I.prism){g.save();g.setTransform(2,0,0,2,48,48);g.beginPath();g.roundRect?g.roundRect(-14,-18,28,36,4):g.rect(-14,-18,28,36);const gr=g.createLinearGradient(-14,-18,14,18);RBC.forEach((c,i)=>gr.addColorStop(i/5,c));g.strokeStyle=gr;g.lineWidth=2.6;g.stroke();g.restore()}break;
 case'branch':iconBranch(I,id);break;
 default:iconEtc(I,V,col)}}catch(e){if(e!==0){g.setTransform(S,0,0,S,24*S,24*S);g.fillStyle=col;el(0,0,10,10)}}g.setTransform(M0);g.restore()};if(ICRAW[I.ic])BD();else icOut(BD);
 g.setTransform(S,0,0,S,0,0);g.lineCap='round';
 if(I.k==='eq'){const el2=I.el,EC={f:'255,120,40',w:'120,200,255',a:'230,240,255',e:'170,130,70',h:'255,240,160',u:'170,110,220'}[el2];if(EC){const gr=g.createRadialGradient(24,24,6,24,24,25);gr.addColorStop(0,`rgba(${EC},0)`);gr.addColorStop(.65,`rgba(${EC},0)`);gr.addColorStop(1,`rgba(${EC},.6)`);g.globalCompositeOperation='destination-over';g.fillStyle=gr;g.fillRect(0,0,48,48);g.globalCompositeOperation='source-over';
   if(el2==='f'){for(const[x,y,s]of[[7,40,1],[41,38,.8],[38,10,.7]]){g.fillStyle='rgba(255,140,40,.95)';g.beginPath();g.moveTo(x-2.4*s,y);g.quadraticCurveTo(x-2*s,y-6*s,x,y-8*s);g.quadraticCurveTo(x+2.6*s,y-4*s,x+2.4*s,y);g.fill();g.fillStyle='rgba(255,230,120,.95)';el(x,y-1.5*s,1.1*s,1.8*s)}}
   else if(el2==='w'){for(const[x,y,r]of[[7,39,3],[41,36,2.4],[40,9,2],[9,10,1.6]])spark(x,y,r,'#eaf7ff')}
   else if(el2==='h'){g.strokeStyle='rgba(255,240,160,.85)';g.lineWidth=1.2;for(const[x,y]of[[7,40],[41,37],[39,9]]){g.beginPath();g.moveTo(x-3,y);g.lineTo(x+3,y);g.moveTo(x,y-3);g.lineTo(x,y+3);g.stroke()}}
   else{for(let i=0;i<4;i++){g.fillStyle=`rgba(${EC},.95)`;el(8+i*11,40-((i*7)%13),1.6,1.6)}}}
  if((I.lv||0)>=45)spark(39,9,5.2,'#fff6c8')}
 g=old;return c}
function iconFace(I,col){const v=I.ic;g.lineCap='round';g.lineJoin='round';
 if(v==='hglass'){const hp=(x)=>{g.beginPath();g.moveTo(x,6);g.bezierCurveTo(x-11,-1,x-8,-11,x,-5);g.bezierCurveTo(x+8,-11,x+11,-1,x,6);g.closePath()};for(const x of[-8,8]){hp(x);g.fillStyle='rgba(255,120,170,.6)';g.fill();g.lineWidth=3.6;g.strokeStyle=OL;g.stroke();g.lineWidth=2;g.strokeStyle=col;g.stroke()}g.fillStyle='rgba(255,255,255,.8)';g.beginPath();g.ellipse(-10,-3,1.8,1.1,-.5,0,7);g.ellipse(6,-3,1.8,1.1,-.5,0,7);g.fill();return}
 if(v==='mask'){g.beginPath();g.moveTo(-18,-4);g.quadraticCurveTo(-10,-12,0,-6);g.quadraticCurveTo(10,-12,18,-4);g.quadraticCurveTo(14,8,4,4);g.quadraticCurveTo(0,1,-4,4);g.quadraticCurveTo(-14,8,-18,-4);g.closePath();shade(col,-18,-12,18,8,2);g.fillStyle='#1a1418';for(const x of[-8,8]){g.beginPath();g.ellipse(x,-1.5,4,2.6,x<0?.2:-.2,0,7);g.fill()}g.strokeStyle='#ffd84a';g.lineWidth=1.4;g.beginPath();g.moveTo(-16,-4);g.quadraticCurveTo(-10,-10,0,-5);g.quadraticCurveTo(10,-10,16,-4);g.stroke();g.beginPath();g.moveTo(14,-8);g.quadraticCurveTo(20,-18,13,-20);g.lineWidth=2;g.strokeStyle='#e5484d';g.stroke();return}
 if(v==='mustache'){g.beginPath();g.moveTo(0,-2);g.bezierCurveTo(-6,-8,-14,-6,-17,2);g.bezierCurveTo(-14,-1,-9,4,0,2);g.bezierCurveTo(9,4,14,-1,17,2);g.bezierCurveTo(14,-6,6,-8,0,-2);g.closePath();shade(col,-17,-8,17,4,2);return}
 if(v==='bubble'){g.beginPath();g.arc(2,-2,13,0,7);g.fillStyle='rgba(255,150,210,.75)';g.fill();g.lineWidth=2.6;g.strokeStyle=OL;g.stroke();g.lineWidth=1.4;g.strokeStyle=col;g.stroke();g.fillStyle='rgba(255,255,255,.85)';g.beginPath();g.ellipse(-3,-8,3.5,2,-.6,0,7);g.fill();return}
 if(v==='cat'){g.beginPath();g.arc(0,8,15,Math.PI*1.08,Math.PI*1.92);g.lineWidth=4.4;g.strokeStyle=OL;g.stroke();g.lineWidth=2.6;g.strokeStyle='#8a8a9a';g.stroke();for(const sx of[-1,1]){g.beginPath();g.moveTo(sx*13,0);g.lineTo(sx*9,-17);g.lineTo(sx*2,-5);g.closePath();shade(col,sx*2,-17,sx*13,0,2);g.beginPath();g.moveTo(sx*10.5,-2);g.lineTo(sx*8.6,-11);g.lineTo(sx*5,-4);g.closePath();g.fillStyle='#ff9ab8';g.fill()}return}
 if(v==='flower'){g.beginPath();g.ellipse(0,4,16,7,0,Math.PI,0);g.lineWidth=3.4;g.strokeStyle=OL;g.stroke();g.lineWidth=2;g.strokeStyle='#4cb04c';g.stroke();const C=['#ff8ab8','#ffd84a','#fff','#b88aff','#ff8ab8'];for(let i=0;i<5;i++){const a=Math.PI+i/4*Math.PI,x=Math.cos(a)*16,y=4+Math.sin(a)*7;g.fillStyle=C[i];for(let k=0;k<5;k++){g.beginPath();g.arc(x+Math.cos(k*1.257)*2.6,y+Math.sin(k*1.257)*2.6,2.2,0,7);g.fill()}g.fillStyle='#ffb020';g.beginPath();g.arc(x,y,1.5,0,7);g.fill()}return}

 if(v==='glass'){g.lineWidth=2.4;g.strokeStyle=OL;for(const x of[-8,8]){g.beginPath();g.arc(x,0,7,0,7);g.fillStyle=I.ev==='ig'?'rgba(150,220,255,.75)':'rgba(190,225,255,.55)';g.fill();g.lineWidth=4.2;g.strokeStyle=OL;g.stroke();g.lineWidth=2.2;g.strokeStyle=col;g.stroke()}
  g.beginPath();g.moveTo(-1.5,-1);g.quadraticCurveTo(0,-3,1.5,-1);g.lineWidth=3.6;g.strokeStyle=OL;g.stroke();g.lineWidth=1.8;g.strokeStyle=col;g.stroke();g.fillStyle='rgba(255,255,255,.85)';for(const x of[-10,6]){g.beginPath();g.ellipse(x,-3,2.2,1.3,-.5,0,7);g.fill()}
  if(I.ev==='ig'){g.fillStyle='#fff';for(const[x,y]of[[13,-9],[-14,8]]){g.beginPath();g.moveTo(x,y-3);g.lineTo(x+1,y);g.lineTo(x,y+3);g.lineTo(x-1,y);g.closePath();g.fill()}}return}
 if(v==='shades'){for(const x of[-8.5,8.5]){g.beginPath();g.roundRect(x-7,-5,14,10,4);shade(col,x-7,-5,x+7,5,2)}g.beginPath();g.moveTo(-1.5,-2);g.lineTo(1.5,-2);g.lineWidth=2.6;g.strokeStyle=OL;g.stroke();g.strokeStyle='rgba(255,255,255,.6)';g.lineWidth=1.4;for(const x of[-11,6]){g.beginPath();g.moveTo(x,-2);g.lineTo(x+3,-3.4);g.stroke()}return}
 if(v==='patch'){g.beginPath();g.moveTo(-18,-12);g.lineTo(18,10);g.lineWidth=4;g.strokeStyle=OL;g.stroke();g.lineWidth=2.2;g.strokeStyle='#4a3a3a';g.stroke();g.beginPath();g.ellipse(4,2,8,9.5,0,0,7);shade(col,-4,-8,12,12,2);g.fillStyle='#e8e0d0';g.beginPath();g.arc(4,1,2.2,0,7);g.fill();g.fillRect(2.6,3,2.8,2.2);return}
 if(v==='rose'){g.beginPath();g.moveTo(-15,13);g.quadraticCurveTo(-4,6,4,-3);g.lineWidth=3.6;g.strokeStyle=OL;g.stroke();g.lineWidth=2;g.strokeStyle='#3f9a3f';g.stroke();g.beginPath();g.ellipse(-6,6,5,2.6,-.8,0,7);shade('#4cb04c',-11,3,-1,9,1.4);
  g.beginPath();g.arc(7,-6,8.5,0,7);shade(col,-1,-14,15,2,2);g.strokeStyle=shd(col,-.45);g.lineWidth=1.4;g.beginPath();g.arc(7,-6,4.5,.4,5.2);g.stroke();g.beginPath();g.arc(7.5,-6.5,1.8,0,7);g.stroke();return}
 if(v==='candy'){g.beginPath();g.moveTo(-14,15);g.lineTo(2,-1);g.lineWidth=4.6;g.strokeStyle=OL;g.stroke();g.lineWidth=2.8;g.strokeStyle='#f4efe6';g.stroke();g.beginPath();g.arc(6,-6,10,0,7);shade(col,-4,-16,16,4,2);g.strokeStyle='rgba(255,255,255,.9)';g.lineWidth=2.2;g.beginPath();for(let a=0;a<12;a+=.25){const r=a*.75;g.lineTo(6+Math.cos(a)*r,-6+Math.sin(a)*r)}g.stroke();return}
 if(v==='fmask'){g.beginPath();g.moveTo(-17,-6);g.quadraticCurveTo(0,-1,17,-6);g.quadraticCurveTo(16,12,0,13);g.quadraticCurveTo(-16,12,-17,-6);g.closePath();shade(col,-17,-6,17,13,2);
  if(I.mv==='dm'){g.fillStyle='#fff3d0';for(const x of[-6,6]){g.beginPath();g.moveTo(x-2.4,3);g.lineTo(x,9);g.lineTo(x+2.4,3);g.closePath();g.fill()}g.strokeStyle='#ffd84a';g.lineWidth=1.4;g.beginPath();g.moveTo(-13,-2);g.quadraticCurveTo(0,1.5,13,-2);g.stroke()}
  else{g.strokeStyle='rgba(255,255,255,.25)';g.lineWidth=1.4;g.beginPath();g.moveTo(-10,3);g.quadraticCurveTo(0,6,10,3);g.stroke();g.beginPath();g.moveTo(15,-3);g.lineTo(21,-9);g.lineTo(19,-1);g.closePath();shade(col,15,-9,21,-1,1.4)}}}
