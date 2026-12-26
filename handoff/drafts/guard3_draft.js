/* the three golden guardians, new look (draft; nothing here is in the game). GD3.draw(k,t) with feet at 0,0, about 125 units high; k = a sun fortress, b golden wing, c morning star */
const GD3=(()=>{
const GA=['#ffe9a0','#eeb040','#a8661c'],GB=['#fff3bd','#f6c654','#b97a24'],GC=['#fff5c8','#f3cf70','#b27f34'],IV=['#ffffff','#ece4d6','#b3a596'],RD=['#f08a5a','#c84a34','#7c2430'],SK=['#cfe9ff','#7fb0e6','#3f64a8'],NT=['#5a64b4','#2f3478','#181a44'],DN=['#ffd9b8','#f49a94','#9a5a9c'],DK=['#4a4460','#262238','#12101f'];
const seam='rgba(104,58,14,.62)';
/* one part: 3 tones, light from the upper left. s = shade width, h = light width, ln = seam colour (0 none) */
function p(d,c,o){o=o||{};const q=new Path2D(d),b=o.b||[-20,-100,20,0],G=g.createLinearGradient(b[0],b[1],b[2],b[3]);G.addColorStop(0,c[0]);G.addColorStop(.42,c[1]);G.addColorStop(1,o.flat?c[1]:c[2]);
 g.save();g.fillStyle=G;g.fill(q);g.clip(q);const s=o.s==null?3:o.s,h=o.h==null?1.6:o.h,cr=(dx,dy,col,a)=>{const w=new Path2D();w.rect(-300,-300,600,600);w.addPath(q,new DOMMatrix().translate(dx,dy));g.globalAlpha=a;g.fillStyle=col;g.fill(w,'evenodd');g.globalAlpha=1};
 if(s)cr(-s,-s*.8,c[2],.62);if(h)cr(h,h*.9,'#fffdf0',o.ha||.75);if(o.in)o.in();g.restore();
 if(o.ln!==0){g.lineWidth=o.lw||.8;g.lineJoin='round';g.strokeStyle=o.ln||seam;g.stroke(q)}}
const l=(d,w,c)=>{g.lineCap='round';g.lineJoin='round';g.lineWidth=w;g.strokeStyle=c;g.stroke(new Path2D(d))},
 f=(d,c)=>{g.fillStyle=c;g.fill(new Path2D(d))},at=(x,y,r,s,fn)=>{g.save();g.translate(x,y);g.rotate(r||0);const q=s==null?1:s;Array.isArray(q)?g.scale(q[0],q[1]):g.scale(q,q);fn();g.restore()},
 dot=(x,y,r,c)=>{g.fillStyle=c;g.beginPath();g.arc(x,y,r,0,7);g.fill()},glow=(x,y,r,c,a)=>{const q=g.createRadialGradient(x,y,0,x,y,r);q.addColorStop(0,`rgba(${c},${a})`);q.addColorStop(1,`rgba(${c},0)`);g.fillStyle=q;g.beginPath();g.arc(x,y,r,0,7);g.fill()},
 st4=(r,k)=>{let d='M';for(let i=0;i<8;i++){const a=i*Math.PI/4-Math.PI/2,q=i%2?r*(k||.3):r;d+=(i?'L':'')+(Math.cos(a)*q).toFixed(2)+','+(Math.sin(a)*q).toFixed(2)}return d+'Z'},
 circ=(x,y,r)=>`M${x-r},${y}a${r},${r} 0 1,0 ${2*r},0a${r},${r} 0 1,0 ${-2*r},0Z`;
/* three lights inside a guarding ring */
const emb=(x,y,r,G)=>at(x,y,0,r/10,()=>{p(circ(0,0,10),G,{b:[-8,-8,8,8],s:1.4,h:1});p(circ(0,0,7.4),NT,{b:[-6,-6,6,6],s:1,h:0,ln:0});for(const[a,s]of[[-1.571,1],[.524,.86],[2.618,.86]])at(Math.cos(a)*3.4,Math.sin(a)*3.4,0,s,()=>{f(st4(3.6,.34),'#fff3b8')});dot(0,0,1,'#fff')});
/* knots of cloth at the belt: one for each person who wore this suit before */
const knots=(x,y,n,C)=>{for(let i=0;i<n;i++)at(x+i*3.6,y+(i%2)*1.2,.12*(i-1),1,()=>{p('M-1.6,1 L-2.4,9 L0,7.4 L2,9.4 L1.6,1Z',C[i%C.length],{b:[-2,0,2,9],s:.8,h:.4,lw:.5});p('M-2,-1 Q0,-2.6 2,-1 Q2.4,1.6 0,2 Q-2.4,1.6 -2,-1Z',C[i%C.length],{b:[-2,-2,2,2],s:.7,h:.4,lw:.5})})};
const shaft=(x,y0,y1,C)=>p(`M${x-1.5},${y0} L${x+1.5},${y0} L${x+1.5},${y1} L${x-1.5},${y1}Z`,C||['#b98a62','#7a4c34','#432620'],{b:[x-2,0,x+2,0],s:.8,h:.5});
const hand=(x,y,G)=>{p(`M${x-5.4},${y-3.4} Q${x-4},${y-6.4} ${x+1},${y-6} Q${x+6},${y-5} ${x+5.6},${y+.6} Q${x+4.6},${y+5.6} ${x-.6},${y+5.4} Q${x-6},${y+4.6} ${x-5.4},${y-3.4}Z`,G,{b:[x-5,y-6,x+5,y+6],s:1.8,h:1});l(`M${x-1.8},${y-1} L${x-1.4},${y+3.6} M${x+1.4},${y-1.2} L${x+1.6},${y+3.4}`,.7,seam)};
const eyes=(pts,c,w)=>{for(const[x,y,a]of pts)at(x,y,a||0,1,()=>{glow(0,0,8,c,.75);g.fillStyle='#fffef0';g.beginPath();g.ellipse(0,0,w||3.4,1.7,0,0,7);g.fill()})};
/* ---------------- a: the sun fortress: wide, low, does not move ---------------- */
function A(t){const br=Math.sin(t/900)*.6;
 p('M-24,-74 C-44,-58 -56,-20 -50,3 C-38,8 -26,1 -14,4 C0,8 16,8 28,4 C38,1 46,6 54,0 C56,-30 44,-60 24,-74Z',IV,{b:[-40,-70,44,6],s:5,h:2});
 for(const d of['M-38,0 C-40,-20 -34,-44 -26,-60','M36,2 C40,-18 36,-42 26,-60','M22,5 C26,-10 24,-30 20,-44'])l(d,1.6,'rgba(150,130,120,.45)');
 l('M-49,0 C-38,5 -26,-2 -14,1 C0,5 16,5 28,1 C38,-2 46,3 53,-3',1.5,'#dfa43a');
 at(45,-4,.045,1,()=>{shaft(0,7,-112);p('M0,-142 C7,-132 8,-122 5,-112 L-5,-112 C-8,-122 -7,-132 0,-142Z',GA,{b:[-6,-140,7,-112],s:2.4,h:1.2});l('M0,-138 L0,-114',1,'rgba(120,70,20,.5)');p('M-9,-112 Q0,-117 9,-112 L7,-107 Q0,-110 -7,-107Z',GA,{b:[-8,-116,8,-106],s:1.4});p('M-3,-107 L3,-107 L2.4,-95 L-2.4,-95Z',RD,{b:[-3,-107,3,-95],s:1});});
 // legs: short pillars
 for(const s of[-1,1])at(s*13,0,0,[1,1],()=>{p('M-9,-36 L9,-36 L9.6,-10 L-9.6,-10Z',GA,{b:[-9,-36,10,-8]});p('M-10.6,-24 Q0,-30 10.6,-24 L10,-15 Q0,-11 -10,-15Z',GB,{b:[-10,-28,10,-12],s:2.4});p('M-10.4,-10 Q0,-14 10.4,-10 L13,0 L-13,0Z',GA,{b:[-12,-12,12,2],s:2.4})});
 at(0,br,0,1,()=>{
 p('M-7,-42 L7,-42 L9,-13 L0,-8 L-9,-13Z',RD,{b:[-8,-40,8,-10],s:2.4});l('M-6.8,-15 L0,-11 L6.8,-15',1.4,'#ffd87a');
 for(const s of[-1,1])at(0,0,0,[s,1],()=>{p('M5,-44 L23,-46 L27,-25 Q16,-19 7,-23Z',GA,{b:s>0?[4,-46,28,-20]:[28,-46,4,-20],s:s>0?3:-3,h:s>0?1.4:-1.4});l('M6.4,-35 Q16,-32 25,-36',.8,seam)});
 p('M-23,-76 Q0,-86 23,-76 Q31,-60 23,-42 Q0,-35 -23,-42 Q-31,-60 -23,-76Z',GA,{b:[-24,-80,26,-38],s:5,h:2});
 l('M-21,-54 Q0,-46 21,-54',.9,seam);l('M-22.6,-47 Q0,-39 22.6,-47',.9,seam);
 p('M-24,-45 Q0,-37 24,-45 L23,-39 Q0,-31 -23,-39Z',['#a87048','#6a3c2a','#3a1e1c'],{b:[-24,-45,24,-35],s:1.6,h:.8});p(circ(0,-38.4,5),GB,{b:[-4,-42,4,-34],s:1.4,h:.9});
 // sun on the chest
 at(0,-63,0,1,()=>{for(let i=0;i<12;i++)at(0,0,i*Math.PI/6,1,()=>p(i%2?'M-1.8,-7 L0,-11 L1.8,-7Z':'M-2,-7 L0,-13.4 L2,-7Z',GB,{b:[-2,-13,2,-6],s:.6,h:.4,lw:.6}));p(circ(0,0,7),GB,{b:[-6,-6,6,6],s:2,h:1.2});dot(-1.6,-1.8,2,'#fffbe4')});
 knots(9,-38,4,[RD,IV,SK,NT]);
 // right arm holds the spear
 p('M25,-70 Q38,-66 41,-52 L31,-46 Q24,-54 23,-62Z',GA,{b:[24,-70,42,-46]});p('M31,-54 L43,-57 Q48,-48 48,-40 L38,-37 Q32,-44 31,-54Z',GB,{b:[30,-56,48,-38],s:2.6});hand(46.5,-36,GA);
 // shoulders: three round layers
 for(const s of[-1,1])at(s*27,-73,s*.12,[s,1],()=>{const B=s>0?[-14,-14,20,14]:[20,-14,-14,14],S=s>0?3:-3,H=s>0?1.6:-1.6;p('M-13,5 Q2,20 21,14 Q24,4 16,-2 L-12,-4Z',GA,{b:B,s:S,h:0});p('M-14,0 Q3,14 21,7 Q23,-3 15,-7 L-12,-8Z',IV,{b:B,s:S,h:0});p('M-15,-3 Q-12,-16 3,-17 Q19,-16 21,1 Q4,9 -15,-3Z',GA,{b:B,s:S*1.3,h:H});p(circ(4,-6,3.6),RD,{b:[1,-9,7,-3],s:1.2,h:.8})});
 // helmet
 at(0,-84,0,1,()=>{
  for(let i=-4;i<=4;i++)at(0,-19,i*.33,1,()=>p(i%2?'M-2.6,-17 L0,-29 L2.6,-17Z':'M-3.4,-17 L0,-37 L3.4,-17Z',i%2?GC:GB,{b:[-3,-36,3,-16],s:1.2,h:.7}));
  p('M-17,2 Q0,9 17,2 L15,7 Q0,13 -15,7Z',GA,{b:[-16,2,16,10],s:1.4});
  p('M-19,-1 C-22,-24 -16,-40 0,-40 C16,-40 22,-24 19,-1 Q10,6 0,6 Q-10,6 -19,-1Z',GA,{b:[-20,-40,20,6],s:4.4,h:2});
  p('M-14,-20 Q0,-26 14,-20 L13.4,-12.6 Q0,-17.4 -13.4,-12.6Z',DK,{b:[-14,-24,14,-12],s:0,h:0});
  eyes([[-6.6,-17,.12],[6.6,-17,-.12]],'255,214,110');
  p('M-20,-23 Q0,-32 20,-23 L19,-18.4 Q0,-26 -19,-18.4Z',GB,{b:[-20,-30,20,-18],s:1.8,h:1});
  p('M-2.4,-22 L2.4,-22 L3,-7 L0,-4 L-3,-7Z',GB,{b:[-3,-22,3,-4],s:1.2,h:.7});
  for(const s of[-1,1])for(let i=0;i<3;i++)l(`M${s*(6+i*3.4)},${-9.4-i*.6} L${s*(5.8+i*3.2)},${-1.8-i*.9}`,1.7,'rgba(70,34,20,.85)');
  p(circ(0,-29,4.4),GB,{b:[-4,-33,4,-25],s:1.4,h:.9})});
 });
 // the great shield stands on the ground
 at(-34,-1,-.05,1,()=>{p('M-21,-66 Q0,-80 21,-66 L22,-14 Q18,0 0,5 Q-18,0 -22,-14Z',GA,{b:[-22,-74,24,4],s:4,h:2});p('M-16.4,-62 Q0,-73 16.4,-62 L17,-16 Q14,-5 0,-.6 Q-14,-5 -17,-16Z',IV,{b:[-18,-70,20,4],s:4,h:1.2});
  p('M-3.4,-69.4 Q0,-70.4 3.4,-69.4 L3.4,-1.6 L0,-.6 L-3.4,-1.6Z',GB,{b:[-4,-60,4,0],s:1.2,h:.8,lw:.6});emb(0,-40,14,GB);for(const[x,y]of[[-18.6,-60],[18.8,-60],[-19.4,-18],[19.6,-18]])p(circ(x,y,1.8),GB,{b:[x-2,y-2,x+2,y+2],s:.7,h:.5,lw:.5});
  l('M8,-20 L12.4,-13 M10.6,-22 L13.6,-17',1,'rgba(120,96,90,.6)');l('M-13,-56 L-8.6,-52',1,'rgba(120,96,90,.55)')});
 hand(-13.6,-47,GA)}
/* ---------------- b: the golden wing: leans into the run, always first ---------------- */
function B(t){const w=Math.sin(t/260),v=Math.sin(t/330+1);
 // cape of long feathers, blown back (to the left)
 for(let i=0;i<6;i++){const a=.16+i*.17+v*.03*(i+1);at(-6,-74,a,1,()=>p('M-4,0 C-13,20 -13,48 -2,'+(74-i*3)+' C8,50 10,22 6,0Z',i%2?IV:GB,{b:[-10,0,8,72],s:2.6,h:1.2}));at(-6,-74,a,1,()=>l('M1,6 C-2,30 -3,48 -2,'+(66-i*3),.9,i%2?'rgba(150,130,120,.5)':seam))}
 at(-3,0,.1,1,()=>{
 // back leg pushes off
 at(-4,-38,.62,1,()=>{p('M-7,-2 L7,-2 L6.4,19 L-6,19Z',GB,{b:[-7,0,7,20]});at(0,18,.5,1,()=>{p('M-6,-2 L6,-2 L4.6,17 L-4.6,17Z',IV,{b:[-6,0,6,18],s:2.2});p('M-7,-4 Q0,-9 7,-4 L5,4 L0,7 L-5,4Z',GB,{b:[-6,-6,6,6],s:1.6});p('M-5.4,15 L5,15 L12,22 L10,25 L-6,24Z',GB,{b:[-6,14,12,25],s:1.8})})});
 // front leg
 at(7,-38,-.42,1,()=>{p('M-7.4,-2 L7.4,-2 L6.8,20 L-6.4,20Z',GB,{b:[-7,0,7,20]});at(.4,19,.44,1,()=>{p('M-6.4,-2 L6.4,-2 L5,20 L-5,20Z',IV,{b:[-6,0,6,20],s:2.4});p('M-7.6,-5 Q0,-11 7.6,-5 L5.6,4 L0,8 L-5.6,4Z',GB,{b:[-7,-8,7,6],s:1.8});p('M-6,17 L5.4,17 L14,22.4 L13,26 L-7,26Z',GB,{b:[-6,16,14,26],s:1.8});for(const y of[-1,1])0})});
 p('M-6,-44 L9,-44 C10,-30 8,-20 2,-9 C-4,-18 -9,-30 -6,-44Z',IV,{b:[-8,-44,10,-10],s:2.6});l('M-5.6,-26 C-3,-19 0,-15 2,-12.6 C5,-17 7,-22 8,-28',1.4,'#e8b040');
 for(const s of[-1,1])at(1,0,0,[s,1],()=>{for(let i=0;i<2;i++)p(i?'M4,-45 L16,-46 L20,-30 L10,-33Z':'M5,-42 L18,-44 L18,-23 L9,-29Z',i?GB:GA,{b:s>0?[4,-46,20,-22]:[20,-46,4,-22],s:s>0?2.2:-2.2,h:s>0?1.2:-1.2})});
 // left arm thrown back with the spear
 p('M-16,-68 Q-28,-62 -31,-50 L-23,-45 Q-15,-52 -12,-58Z',GB,{b:[-30,-68,-12,-46]});
 at(-27,-47,1.12,1,()=>{shaft(0,46,-62);p('M0,-94 C5,-84 6,-74 3.4,-64 L-3.4,-64 C-6,-74 -5,-84 0,-94Z',GB,{b:[-5,-92,5,-64],s:2,h:1});l('M0,-90 L0,-66',.9,'rgba(120,70,20,.5)');for(const s of[-1,1])at(0,-63,0,[s,1],()=>{p('M1,2 C8,0 12,-6 13,-14 C7,-11 3,-7 1,-3Z',IV,{b:[0,-14,12,2],s:1.4,h:.7});p('M1,4 C7,4 11,0 13,-6 C7,-5 3,-3 1,1Z',GB,{b:[0,-6,12,4],s:1.2,h:.6})});p('M-2.4,46 L2.4,46 L0,54Z',GB,{b:[-2,46,2,54],s:.8})});
 p('M-32,-55 L-21,-51 Q-19,-46 -20,-42 L-31,-43 Q-34,-49 -32,-55Z',IV,{b:[-33,-55,-19,-42],s:2.2});hand(-27,-41,GB);
 p('M-16,-74 Q2,-82 18,-73 Q21,-58 14,-43 Q1,-38 -11,-43 Q-20,-58 -16,-74Z',GB,{b:[-17,-78,19,-40],s:4,h:1.8});
 p('M1,-76 C10,-68 10,-54 1,-45 C-7,-54 -7,-68 1,-76Z',IV,{b:[-6,-76,8,-46],s:2.4,h:1});l('M1,-73 L1,-48 M1,-64 L5.6,-68 M1,-58 L5.8,-62 M1,-61 L-3.6,-65 M1,-55 L-3.6,-59',.8,'rgba(160,110,50,.7)');
 p('M-13,-46 Q2,-40 16,-46 L15.4,-41 Q2,-35 -12,-41Z',['#a87048','#6a3c2a','#3a1e1c'],{b:[-13,-46,16,-38],s:1.4,h:.7});knots(-10,-41,5,[SK,IV,RD,NT,DN]);
 // shoulders of feathers
 for(const s of[-1,1])at(1+s*17,-72,0,[s,1],()=>{const S=s>0?1.9:-1.9,H=s>0?1:-1,b=s>0?[-6,-12,22,14]:[22,-12,-6,14];for(let i=3;i>=0;i--)at(0,0,.62-i*.3+(s<0?-.1:0),1,()=>p('M-8,-6 C4,-13 18,-10 '+(27-i*1.6)+',2 C16,7 2,8 -8,5Z',i%2?IV:GB,{b,s:S,h:H}));p(circ(0,-2,5.4),GB,{b:s>0?[-5,-7,5,3]:[5,-7,-5,3],s:S*.8,h:H})});
 // front arm: the shield leads
 at(24,-52,-.16,1,()=>{p('M-14,-19 Q2,-28 17,-17 C19,2 12,17 3,27 C-8,17 -16,0 -14,-19Z',GB,{b:[-14,-24,18,24],s:3.4,h:1.6});p('M-10,-16 Q2,-23 13,-14.6 C14.6,1 9,13 2.6,21 C-6,13 -12,-1 -10,-16Z',IV,{b:[-12,-20,16,22],s:3,h:1});emb(1.6,-3.6,9.4,GB);l('M-5,12 L-1,9.6 M8,-14 L11,-10',.9,'rgba(120,96,90,.6)')});
 // helmet with great wings
 at(5,-79,.1,1,()=>{
  for(const s of[-1,1])at(s*14,-19,s>0?.0:-.12,[s*(s>0?.86:1.05),1],()=>{const S=s>0?1.8:-1.8,H=s>0?1:-1,b=s>0?[0,-40,30,6]:[30,-40,0,6];for(let i=4;i>=0;i--)at(0,2,-.95+i*.34+w*.03,1,()=>p('M-2,-5 C10,-10 24,-9 '+(38-i*4.6)+',-1 C24,4 10,6 -2,4Z',i%2?IV:GB,{b,s:S,h:H}))});
  p('M-13,1 Q0,7 13,1 L11,6 Q0,11 -11,6Z',GB,{b:[-12,1,12,9],s:1.4});
  p('M-16.4,-3 C-19,-24 -14,-37 0,-37 C14,-37 19,-24 16.4,-3 Q9,4 0,8 Q-9,4 -16.4,-3Z',GB,{b:[-17,-37,18,8],s:4,h:1.9});
  p('M-12.6,-20.4 L12.6,-20.4 L11.6,-13.4 L2.7,-12.4 L2.3,2 L0,4 L-2.3,2 L-2.7,-12.4 L-11.6,-13.4Z',DK,{b:[-12,-20,12,4],s:0,h:0,lw:1});eyes([[-6.4,-16.6,.14],[6.4,-16.6,-.14]],'150,220,255',3.2);
  p('M-18,-23.6 Q0,-30 18,-23.6 L17,-19.4 Q0,-25.4 -17,-19.4Z',IV,{b:[-18,-28,18,-19],s:1.4,h:.8});
  p('M-2.6,-25 L-2,-38 Q0,-41 2,-38 L2.6,-25Z',GB,{b:[-3,-40,3,-24],s:1.2,h:.7});for(const s of[-1,1])p(circ(s*15.4,-19,4.2),GB,{b:[s*15.4-4,-23,s*15.4+4,-15],s:1.4,h:.8})});
 })}
/* ---------------- c: the morning star: slim, cut like a gem, shows the way ---------------- */
function C(t){const v=Math.sin(t/800),tw=Math.sin(t/420);
 // cape: night outside, dawn inside
 p('M-14,-76 C-30,-54 -44,-20 '+(-46+v*2)+',2 C-30,-4 -16,6 0,2 C12,-1 24,6 '+(36+v*2)+',0 C34,-26 26,-54 16,-76Z',NT,{b:[-36,-76,34,6],s:4,h:1.4,in(){glow(-18,14,44,'255,150,140',.85);glow(22,14,34,'255,190,140',.7)}});
 for(const[x,y,r]of[[-30,-22,2.6],[-22,-42,1.8],[-36,-8,1.7],[26,-24,2.2],[20,-44,1.5],[-16,-14,1.6]])at(x,y,0,1+tw*.12,()=>f(st4(r,.3),'#fff4cc'));l('M-45,1 C-30,-5 -16,5 0,1 C12,-2 24,5 35,-1',1.3,'#f0cf86');
 at(2,0,-.035,1,()=>{
 for(const[x,r]of[[-9,.1],[9,-.09]])at(x,-40,r,1,()=>{p('M-6.4,-2 L6.4,-2 L5.4,18 L-5.4,18Z',GC,{b:[-6,-2,7,18],s:2.4});p('M-5.6,20 L5.6,20 L4.4,34 L-4.4,34Z',GC,{b:[-6,18,6,36],s:2.4});p('M-6.6,14 L0,9 L6.6,14 L5,23 L0,28 L-5,23Z',NT,{b:[-6,10,6,26],s:1.6,h:1});p('M-5.4,33 L5,33 L11,38 L10,41 L-6,41Z',GC,{b:[-6,32,11,41],s:1.8})});
 p('M-7,-44 L7,-44 L6,-20 L0,-10 L-6,-20Z',NT,{b:[-8,-44,8,-12],s:2,h:1});at(0,-24,0,1,()=>f(st4(4.4,.3),'#fff0c0'));
 for(const s of[-1,1])at(0,0,0,[s,1],()=>p('M4,-46 L16,-47 L22,-27 L14,-24 L7,-31Z',GC,{b:s>0?[4,-47,22,-24]:[22,-47,4,-24],s:s>0?2.4:-2.4,h:s>0?1.2:-1.2}));
 // left arm: spear with the star, held upright and a little forward
 p('M-15,-70 L-27,-60 L-30,-48 L-21,-46 L-12,-57Z',GC,{b:[-30,-70,-12,-46],s:2.4});
 at(-31,-40,-.06,1,()=>{shaft(0,40,-66,['#8a8cd0','#4a4c96','#26265a']);p('M-4,-66 L4,-66 L2.6,-58 L-2.6,-58Z',GC,{b:[-4,-66,4,-58],s:1});at(0,-82,0,1,()=>{p(st4(17,.3),GC,{b:[-12,-14,10,12],s:2,h:1.1});at(0,0,Math.PI/4,1,()=>p(st4(9.4,.34),['#fff','#ffeec0','#e8b85a'],{b:[-6,-6,6,6],s:1,h:.6}));dot(0,0,2.4,'#fff')})});
 p('M-33,-52 L-23,-51 L-24,-39 L-34,-40Z',GC,{b:[-34,-52,-23,-39],s:2});hand(-31,-37,GC);
 // body cut in facets
 p('M-15,-75 L0,-79 L15,-75 L18,-60 L11,-43 L-11,-43 L-18,-60Z',GC,{b:[-17,-78,18,-42],s:3.6,h:1.7});f('M0,-79 L15,-75 L18,-60 L0,-52Z','rgba(150,106,60,.22)');f('M-15,-75 L0,-79 L0,-52 L-18,-60Z','rgba(255,255,255,.25)');l('M-17,-60 L0,-51 L17,-60 M0,-51 L0,-44',.8,'rgba(140,96,50,.7)');
 p('M0,-73 L6.4,-64 L0,-55 L-6.4,-64Z',NT,{b:[-6,-73,6,-55],s:1.8,h:1});at(0,-64,0,1,()=>{glow(0,0,9,'255,240,190',.6);f(st4(5,.3),'#fffbe8')});
 p('M-12,-46 L12,-46 L13,-40.6 L-13,-40.6Z',['#7478c0','#3e418a','#1e2050'],{b:[-12,-46,12,-40],s:1.3,h:.7});p('M0,-48 L4.4,-43.2 L0,-38.4 L-4.4,-43.2Z',GC,{b:[-4,-47,4,-39],s:1.2,h:.8});knots(6,-41,2,[RD,IV]);
 // right arm points to the safe way
 p('M14,-71 L30,-66 L34,-58 L26,-54 L12,-60Z',GC,{b:[12,-71,34,-54],s:2.4});p('M29,-66 L45,-68 L46,-59 L31,-56Z',GC,{b:[29,-68,46,-56],s:2.2});p('M44,-68.6 L49,-69 Q53,-68 53,-65 L63,-67.4 Q65,-65.4 63,-64 L53,-61.4 Q51,-58 45,-58.6Z',GC,{b:[44,-69,62,-58],s:1.6,h:.9});l('M50,-65 L53,-65 M50,-62 L52,-61.6',.7,seam);
 at(37,-61,.02,1,()=>{p('M-8,-11 L4,-13 L12,-3 L8,10 L-5,12 L-13,1Z',GC,{b:[-12,-12,12,12],s:2.4,h:1.3});p('M-5.6,-7.6 L2.8,-9 L8.4,-2 L5.6,7 L-3.4,8.4 L-9,.8Z',NT,{b:[-8,-8,8,8],s:1.4,h:.7,lw:.6});emb(-.2,-.2,5.6,GC)});
 // shoulders: cut plates
 for(const s of[-1,1])at(s*16,-74,0,[s,1],()=>{const S=s>0?2.6:-2.6,H=s>0?1.3:-1.3,b=s>0?[-6,-14,20,12]:[20,-14,-6,12];p('M-5,2 L14,8 L20,3 L14,-6Z',NT,{b,s:S,h:0});p('M-8,-4 L2,-13 L13,-9 L24,-19 L20,-1 L10,4 L-6,3Z',GC,{b,s:S,h:H});f('M2,-13 L13,-9 L10,4Z',s>0?'rgba(150,106,60,.25)':'rgba(255,255,255,.35)')});
 // helmet
 at(.6,-82,.04,1,()=>{
  for(const s of[-1,1])at(0,0,0,[s,1],()=>{const S=s>0?1.8:-1.8,H=s>0?1:-1,b=s>0?[14,-34,34,-6]:[34,-34,14,-6];p('M13,-24 L33,-36 L24,-20 L15,-14Z',GC,{b,s:S,h:H});p('M14,-15 L28,-18 L18,-8Z',NT,{b,s:S,h:H})});
  p('M-10,1 L10,1 L8,7 L-8,7Z',NT,{b:[-10,0,10,7],s:1.2,h:.6});
  p('M-16,-6 L-17.4,-23 L-9,-36 L9,-36 L17.4,-23 L16,-6 L8,3 L0,6 L-8,3Z',GC,{b:[-17,-36,18,6],s:3.8,h:1.8});f('M0,-36 L9,-36 L17.4,-23 L16,-6 L8,3 L0,6Z','rgba(150,106,60,.2)');
  p('M-13.4,-20 L0,-13.4 L13.4,-20 L12,-11.4 L0,-5 L-12,-11.4Z',DK,{b:[-13,-20,13,-5],s:0,h:0,lw:1});for(const s of[-1,1])at(s*6.6,-12.8,0,1,()=>{glow(0,0,8,'190,215,255',.8);f(st4(4.4,.36),'#fbfdff')});
  p('M-18,-25 L0,-17.4 L18,-25 L16.4,-20 L0,-12.6 L-16.4,-20Z',GB,{b:[-18,-24,18,-13],s:1.3,h:.8});p('M0,-40 L6,-29 L0,-18.6 L-6,-29Z',NT,{b:[-5,-40,5,-19],s:1.6,h:1});l('M0,-1 L0,5',.8,'rgba(140,96,50,.7)');
  at(0,-49+tw*.8,0,1,()=>{p(st4(9,.28),['#fff','#fff2c4','#eec266'],{b:[-6,-7,6,7],s:.9,h:.6})})});
 })}
const D={a:A,b:B,c:C};
const draw=(k,t)=>D[k](t||0);
/* light around them: drawn under the outlined body, never outlined */
const aura=(k,t)=>{const u=Math.sin(t/420);if(k==='a')glow(0,-104,60,'255,214,110',.5);if(k==='b')glow(4,-70,72,'190,228,255',.4);if(k==='c'){glow(-38,-121,34+u*2,'255,240,170',.95);glow(0,-131,22,'255,246,200',.9)}};
/* picture through the outline pass of the game: thin black outer line only */
function pic(ks,w,h,s,o){o=o||{};const c=document.createElement('canvas');c.width=w*s;c.height=h*s;const G=g;g=c.getContext('2d');try{for(const[k,x,y,z,f]of ks){g.setTransform(s,0,0,s,0,0);g.fillStyle='rgba(30,16,50,.22)';g.beginPath();g.ellipse(x,y+1,46*z,8*z,0,0,7);g.fill();g.translate(x,y);g.scale((f||1)*z,z);if(k.length===1)aura(k,o.t||300),fOut(()=>draw(k,o.t||300),0,.9);else drawChar(k,Object.assign({f:1,wk:3,mv:false},o.me||{}),1400000)}}finally{g=G}return c.toDataURL()}
/* ---------------- the aura: thin while standing, brighter for a moment when lightning hits (hit 1..0). Everything soft is painted once and reused ---------------- */
const BK={},bake=(id,w,h,fn)=>{let c=BK[id];if(!c){c=BK[id]=document.createElement('canvas');c.width=w*2;c.height=h*2;const G=g;g=c.getContext('2d');g.setTransform(2,0,0,2,w,h);try{fn()}finally{g=G}}return c},put=(c,x,y,r,s,a)=>{if(a<=.01)return;g.save();g.globalAlpha*=Math.min(1,a);g.translate(x,y);g.rotate(r||0);const q=s||1;g.scale(Array.isArray(q)?q[0]:q,Array.isArray(q)?q[1]:q);g.drawImage(c,-c.width/4,-c.height/4,c.width/2,c.height/2);g.restore()};
const COL={a:'255,206,96',b:'176,224,255',c:'255,232,176'};
const soft=k=>bake('s'+k,160,160,()=>glow(0,0,78,COL[k],.8)),sun=()=>bake('sun',130,130,()=>{g.lineCap='round';for(let i=0;i<24;i++)at(0,0,i*Math.PI/12,1,()=>{const L=i%2?50:61,q=g.createLinearGradient(0,-41,0,-L);q.addColorStop(0,'rgba(255,236,160,.95)');q.addColorStop(1,'rgba(255,190,70,0)');g.fillStyle=q;g.beginPath();g.moveTo(-(i%2?1.5:2.6),-41);g.lineTo(0,-L);g.lineTo(i%2?1.5:2.6,-41);g.fill()});for(const[r,w,a]of[[38,2.2,.95],[34.6,.8,.6]]){g.strokeStyle=`rgba(255,232,150,${a})`;g.lineWidth=w;g.beginPath();g.arc(0,0,r,0,7);g.stroke()}}),
 fea=()=>bake('fea',16,34,()=>{glow(0,0,15,'190,230,255',.55);const q=g.createLinearGradient(0,-13,0,13);q.addColorStop(0,'#ffffff');q.addColorStop(1,'rgba(170,216,255,.7)');g.fillStyle=q;g.beginPath();g.moveTo(0,-13);g.quadraticCurveTo(6,-3,0,13);g.quadraticCurveTo(-6,-3,0,-13);g.fill();l('M0,-10 L0,11',.7,'rgba(120,170,220,.8)')}),
 star=()=>bake('star',34,34,()=>{glow(0,0,16,'255,196,70',.9);glow(0,0,9,'255,250,220',.9);f(st4(9,.26),'#fffdf0')}),
 wall=k=>bake('w'+k,120,180,()=>{/* the light the shield throws up: a thin crescent, open to the hunter */const q=g.createRadialGradient(34,0,52,34,0,80);q.addColorStop(0,`rgba(${COL[k]},0)`);q.addColorStop(.72,`rgba(${COL[k]},.35)`);q.addColorStop(.93,'rgba(255,255,245,.95)');q.addColorStop(1,`rgba(${COL[k]},0)`);g.beginPath();g.arc(34,0,80,2.05,4.23);g.arc(62,0,78,4.0,2.28,true);g.closePath();g.fillStyle=q;g.fill()});
/* side: -1 the hunter is on the left, 1 on the right; safe = angle of the way out (c only); lo = low picture setting: only the light behind the body */
function auraBack(k,t,hit,o){o=o||{};hit=hit||0;const br=.5+.5*Math.sin(t/700);g.save();g.globalCompositeOperation='lighter';put(soft(k),0,0,0,[1.05,.3],.34+.3*hit);put(soft(k),0,-62,0,[1.05,1.3],.2+.06*br+.34*hit);g.globalCompositeOperation='source-over';
 if(!o.lo){if(k==='a')put(sun(),0,-104,t/5200,1.12,.62+.12*br+.3*hit);
  if(k==='b'){g.lineCap='round';for(let i=0;i<6;i++){const u=((t/900+i*.37)%1),y=-22-i*19+Math.sin(i*9)*5,x=70-u*150,L=34+i%3*12,q=g.createLinearGradient(x-L,0,x+L,0);q.addColorStop(0,'rgba(200,236,255,0)');q.addColorStop(.5,`rgba(214,240,255,${Math.sin(u*Math.PI).toFixed(2)})`);q.addColorStop(1,'rgba(200,236,255,0)');g.strokeStyle=q;g.lineWidth=3-i%2*1.2;g.beginPath();g.moveTo(x-L,y+7);g.quadraticCurveTo(x,y-7,x+L,y+2);g.stroke()}for(let i=0;i<3;i++){const u=(t/2300+i/3)%1;put(fea(),50-u*120,-104+i*30+Math.sin(u*6+i)*9,1.2+Math.sin(u*7+i)*.5,.8,Math.sin(u*Math.PI)*.95)}}
  if(k==='c'){const a=o.safe==null?0:o.safe;for(let i=0;i<7;i++){const u=(t/1900+i/7)%1,d=34+u*210;put(star(),Math.cos(a)*d,8+Math.sin(a)*d*.8,0,[1.7-u*.5,1-u*.3],Math.sin(u*Math.PI)*.95)}for(let i=0;i<6;i++){const q=i*1.047+t/3400;if(Math.sin(q)<0)put(star(),Math.cos(q)*52,-72+Math.sin(q)*15+Math.sin(t/600+i)*4,0,.62,.85)}}}
 g.restore()}
function auraFront(k,t,hit,o){o=o||{};hit=hit||0;g.save();const s=o.side||-1;g.save();g.scale(s<0?1:-1,1);if(hit>0||!o.lo)put(wall(k),k==='c'?-18:-26,-54,0,[1,.96],.16+.84*hit);g.restore();
 if(!o.lo){if(k==='b'){const u=(t/2100+.45)%1;put(fea(),56-u*120,-34+Math.sin(u*6)*8,1.5+Math.sin(u*6)*.5,.95,Math.sin(u*Math.PI))}if(k==='c')for(let i=0;i<6;i++){const q=i*1.047+t/3400;if(Math.sin(q)>=0)put(star(),Math.cos(q)*52,-72+Math.sin(q)*15+Math.sin(t/600+i)*4,0,.78,.95)}
  if(k==='a')for(let i=0;i<5;i++){const u=(t/2600+i/5)%1;put(star(),-40+i*20+Math.sin(u*5+i)*6,-8-u*110,0,.3,Math.sin(u*Math.PI)*.8)}}
 g.restore()}
/* the hunter's lightning into the shield */
function bolt(x0,y0,x1,y1,sd,w){let q=sd;const rn=()=>((q=q*16807%2147483647)/2147483647-.5),P=[[x0,y0]],n=6;for(let i=1;i<n;i++)P.push([x0+(x1-x0)*(i+rn()*.5)/n,y0+(y1-y0)*i/n+rn()*34]);P.push([x1,y1]);g.save();g.lineJoin='round';g.lineCap='round';for(const[W,c]of[[w*4,'rgba(90,170,255,.35)'],[w*2,'rgba(150,215,255,.85)'],[w*.8,'#ffffff']]){g.lineWidth=W;g.strokeStyle=c;g.beginPath();P.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]));g.stroke()}g.restore()}
return{draw,pic,auraBack,auraFront,bolt}})();window.__gd3=GD3;
