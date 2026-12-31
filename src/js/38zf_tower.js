/* ===== v0.9.983 trial tower (owner picked idea A+B): four levels with their own map, monsters, keeper and chest, and one of three blessings after each floor.
   TWT[k] = level k+1, map id .id (each level is its own room). MAP.tt = level. Blessings live in TB only (this run, this player) and reach the stats through eqBonus → twBon. ===== */
/* the three new keepers have their own art (no monster shares art): gate that learned to walk / furnace general from the sea floor / sovereign of the starlit top */
{const{O,P,F,L,G,E,f,S,at,leaf,flower,flame,emb,dots,tube}=MK;
function gate(t,ph){const b=Math.sin(ph)*1.1,s=Math.sin(ph),pu=.5+.5*Math.sin(ph*2),A='#ffe6b8',M='#d8a068',B='#6a3e34',st=(p,x0,y0,x1,y1)=>{P(p);F(A,B,x0,y0,x1,y1,M)};
 /* legs = the two pillars */for(const x of[-19,19]){st([[x-13,-34],[x+13,-34],[x+12,-4],[x+15,1],[x-15,1],[x-12,-4]],x-10,-34,x+10,2);P([[x-11,-20],[x+11,-20]],0);L(1.3,'rgba(70,34,30,.45)');P([[x-9,-31],[x-9,-23]],0);L(1.8,'rgba(255,250,226,.75)')}
 g.save();g.translate(0,-b);
 /* far arm holds a lantern pole */tube([[25,-66],[38,-60],[40,-48]],9,M);tube([[41,-14],[41,-92]],3.6,'#7a4a30');P([[41,-92],[52,-97,56,-88]],0);L(4.6,O);P([[41,-92],[52,-97,56,-88]],0);L(2.6,'#a8683c');at(56,-80,s*.12,1,1,()=>{G(0,0,20,'255,190,90',.55+.25*pu);P([[-6,-6],[6,-6],[7,7],[-7,7]]);F('#fff4b8','#f09a2a',0,-6,0,7,'#ffd050');P([[-8,-6],[0,-12],[8,-6]]);F('#b8764a','#4a2820',0,-12,0,-6);P([[-8,7],[8,7],[6,10],[-6,10]]);F('#b8764a','#4a2820',0,7,0,10)});E(41,-48,6.4,5.8);F(A,B,37,-53,45,-43,M);
 /* the arch */st([[-35,-30],[-36,-70],[-30,-104,0,-106],[30,-104,36,-70],[35,-30],[17,-30],[17,-62],[15,-78,0,-79],[-15,-78,-17,-62],[-17,-30]],-28,-104,28,-30);
 for(let i=0;i<7;i++){const a=-2.95+i*.46,x=Math.cos(a),y=Math.sin(a);P([[x*18,-62+y*18],[x*34,-66+y*38]],0);L(1.3,'rgba(80,38,32,.5)')}for(const y of[-44,-56])for(const x of[-35,17]){P([[x,y],[x+18,y]],0);L(1.3,'rgba(80,38,32,.45)')}P([[-30,-68],[-26,-94,-6,-100]],0);L(2.6,'rgba(255,252,232,.8)');
 /* keystone with a moon */P([[-8,-108],[8,-108],[6,-88],[-6,-88]]);F('#fff3c8','#a8683a',0,-108,0,-88,'#f0c878');E(0,-99,4,4);f('#5a3a7a');E(1.8,-100,3.3,3.3);f('#f6d48c');
 /* inside: dark, two eyes, portcullis teeth */P([[-17,-30],[-17,-62],[-15,-79,0,-79],[15,-79,17,-62],[17,-30]]);F('#2c1a3a','#120a20',0,-79,0,-30);for(const x of[-5,8]){G(x,-61,10,'255,190,80',.9);P([[x-4,-63],[x+4,-61.6],[x+3,-57.6],[x-3,-58.4]]);f('#ffe9a0')}for(let i=0;i<4;i++){const x=-12+i*8;tube([[x,-49],[x,-37]],2,'#8a90a8');P([[x-2.6,-38],[x+2.6,-38],[x,-31]]);F('#e8ecf8','#5a6080',x-2,-38,x+2,-31)}tube([[-16,-46],[16,-46]],2,'#8a90a8');
 /* top: battlements, moss, a desert flower */for(const x of[-24,-10,10,24]){const y=-104+Math.abs(x)*.42;st([[x-5,y+2],[x-5,y-8],[x+5,y-8],[x+5,y+2]],x-4,y-8,x+4,y+2)}for(const[x,y,r]of[[-30,-84,-.7],[-27,-90,-.2],[-23,-94,.4]])leaf(x,y,r,11,'#c8e87a','#4a7a3a');flower(-26,-97,6.4,'#ff8ab0');
 /* near arm carries the door ring */tube([[-28,-72],[-42,-64],[-41,-48]],10.4,M,'rgba(255,248,220,.5)');E(-41,-46,7.4,6.6);F(A,B,-46,-52,-36,-40,M);E(-41,-30+s,12,12);L(7,O);E(-41,-30+s,12,12);L(4.6,'#e0a83a');P([[-50,-36+s],[-46,-41+s,-41,-41.6+s]],0);L(1.6,'#fff4c0');
 g.restore();dots(ph,4,34,-6,40,'255,210,140')}
function furn(t,ph){const b=Math.sin(ph)*1.3,s=Math.sin(ph),pu=.5+.5*Math.sin(ph*2),R0='#ffb49a',RM='#c83a34',R1='#4a1024',G0='#ffe9a0',GM='#e09a34',G1='#6a3014',rd=(p,x0,y0,x1,y1)=>{P(p);F(R0,R1,x0,y0,x1,y1,RM)},gd=(p,x0,y0,x1,y1)=>{P(p);F(G0,G1,x0,y0,x1,y1,GM)};
 /* cape of embers */P([[-16,-78-b],[-40,-60,-46+s*3,-20],[-50+s*3,-8],[-40,-14],[-36,0],[-28,-10],[-20,2],[-12,-8],[14,-60-b]]);F('#ff9a4a','#5a0e26',-30,-78,-34,0,'#d83a30');P([[-22,-66],[-36,-44,-38+s*2,-18]],0);L(1.6,'rgba(255,220,130,.6)');
 for(const x of[-11,12]){rd([[x-8,-36],[x+8,-36],[x+7,-16],[x-7,-16]],x-6,-36,x+6,-16);gd([[x-9,-18],[x+9,-18],[x+9,-12],[x-9,-12]],0,-18,0,-12);rd([[x-7,-12],[x+7,-12],[x+9,-4],[x+14,1.6],[x-9,1.6]],x-6,-12,x+6,2)}
 g.save();g.translate(0,-b);
 /* anchor hammer, far hand */tube([[16,-70],[31,-62],[34,-54]],9,'#a82c30');at(38,-54,.2+s*.04,1,1,()=>{tube([[0,34],[0,-52]],4.4,'#6a4a5a','rgba(255,255,255,.35)');G(0,-56,30,'255,140,50',.4+.25*pu);P([[-24,-46],[-27,-62,-14,-72],[-16,-61,-6,-57],[6,-57],[16,-61,14,-72],[27,-62,24,-46],[14,-42,0,-42],[-14,-42,-24,-46]]);F('#f0d8d0','#4a3044',-20,-70,20,-42,'#a07a86');for(const x of[-14,0,14]){P([[x-3,-51],[x+3,-51],[x,-46]]);f('#ffc24a')}E(0,-66,6,6);L(6,O);E(0,-66,6,6);L(3.4,'#d8b0a8')});E(35,-53,6,5.6);F(G0,G1,31,-58,39,-48,GM);
 /* belly = furnace with a grate */rd([[-20,-78],[0,-86,20,-78],[24,-58,18,-36],[0,-30,-18,-36],[-24,-58,-20,-78]],-16,-82,16,-34);E(1,-55,13.4,13.4);F(G0,G1,-8,-68,10,-42,GM);E(1,-55,10.4,10.4);f('#3a0a14');G(1,-53,17,'255,150,50',.75+.2*pu);flame(1,-47,7,17+pu*2,s*1.6,'#fff0a0','#ff5a1a','#fff6c8');for(const x of[-5,1,7]){P([[x,-65],[x,-45]],0);L(2,'#5a2a1a')}P([[-17,-72],[-8,-80,2,-80]],0);L(2.4,'rgba(255,240,220,.85)');gd([[-19,-38],[19,-38],[20,-32],[-20,-32]],0,-38,0,-32);for(const x of[-12,0,12]){E(x,-35,2,2);f('#fff')}
 /* coral shoulders */for(const q of[-1,1]){const x=q*22;for(const[a,h]of[[-.5,15],[.1,20],[.6,14]])at(x,-78,a*1+q*.35,1,1,()=>{tube([[0,2],[0,-h]],4.2,'#ff7a6a','rgba(255,230,210,.6)');tube([[0,-h*.55],[4.6,-h*.86]],2.8,'#ff7a6a');E(0,-h-1,2.6,2.6);f('#ffd0b8')});rd([[x-10,-68],[x-9,-80,x,-82],[x+9,-80,x+10,-68],[x,-62]],x-8,-82,x+8,-64)}
 /* helmet: brass diving bell with a fire inside */at(0,-94,s*.03,1,1,()=>{gd([[-17,10],[-19,-8,-14,-18],[0,-26,14,-18],[19,-8,17,10],[0,16]],-12,-22,12,12);E(3,-3,11.4,10.4);F('#fff0b8','#7a3a14',-4,-13,10,7,'#c87a2a');E(3,-3,8.6,7.8);f('#2a0812');for(const x of[-1,7]){G(x,-3,9,'255,170,70',.95);P([[x-3.2,-5.6],[x+3.2,-4.2],[x+2.4,-.6],[x-2.6,-1]]);f('#fff0a8')}for(const[x,y]of[[-13,5],[-14.6,-5],[-8,-17],[4,-20],[14,-13],[15.6,2]]){E(x,y,1.5,1.5);f('#fff4c8')}P([[-13,-8],[-11,-17,-4,-20]],0);L(2,'rgba(255,255,240,.85)');rd([[-3,-22],[-6,-36+s,-18,-40],[-12,-32,-9,-20]],-14,-40,-4,-20);flame(4,-22,7,20+pu*3,-3+s*2,'#fff0a0','#ff4a1a','#fff2b8')});
 /* near fist: molten gauntlet */tube([[-20,-72],[-33,-60],[-28,-46]],10,'#c83a34','rgba(255,220,200,.5)');gd([[-36,-54],[-23,-52],[-24,-46],[-36,-47]],0,-54,0,-46);E(-29,-40,8,7.4);F(R0,R1,-35,-47,-23,-33,RM);for(const x of[-33,-29,-25]){P([[x,-37],[x+.6,-33.6]],0);L(1.5,'#ffc24a')}G(-29,-38,12,'255,130,50',.35+.3*pu);
 g.restore();emb(ph,7,30,-20,70,'255,160,60')}
function sover(t,ph){const b=Math.sin(ph)*2.2,s=Math.sin(ph),pu=.5+.5*Math.sin(ph*2),V0='#cdb8ff',VM='#5a3ab8',V1='#1c1050',G0='#fff6c8',GM='#ecc04a',G1='#8a5418',vi=(p,x0,y0,x1,y1)=>{P(p);F(V0,V1,x0,y0,x1,y1,VM)},gd=(p,x0,y0,x1,y1)=>{P(p);F(G0,G1,x0,y0,x1,y1,GM)};
 G(0,-60,62,'150,110,255',.22+.08*pu);E(0,0,26,6);f('rgba(20,8,50,.28)');
 g.save();g.translate(0,-9-b);
 /* halo with small moons */E(0,-96,33,33);L(4.4,O);E(0,-96,33,33);L(2.2,'#f0c85a');for(let i=0;i<8;i++){const a=ph/8+i*.7854,x=Math.cos(a)*33,y=-96+Math.sin(a)*33;if(i%2)S(x,y,6,'#fff2b0',a);else{E(x,y,3.8,3.8);F('#ffffff','#9a80e0',x-2,y-3,x+2,y+4,'#e4d8ff')}}
 /* night-sky mantle */P([[-14,-84],[-38,-66,-42+s*2,-26],[-48+s*3,-2],[-34,-10,-26,3],[-14,-8,-4,5],[8,-8,18,3],[28,-10,42-s*2,-3],[40-s*2,-28],[36,-66,14,-84]]);F('#7a5ae0','#120838',0,-84,0,4,'#34208a');for(const[x,y,r]of[[-30,-34,3.4],[-23,-54,2.4],[-34,-16,2.6],[29,-38,3],[24,-58,2.2],[33,-18,2.8],[-18,-12,2.4],[14,-10,2.6]])S(x+s,y,r,'#fff4c0',ph*.12);P([[-34,-16],[-30,-34],[-23,-54]],0);L(.8,'rgba(255,244,200,.6)');P([[33,-18],[29,-38],[24,-58]],0);L(.8,'rgba(255,244,200,.6)');P([[-46+s*3,-4],[-34,-12,-26,1],[-14,-10,-4,3],[8,-10,18,1],[28,-12,41-s*2,-5]],0);L(2,'#f0c85a');
 /* robe */vi([[-13,-80],[13,-80],[17,-44],[25,-10],[12,-4,0,-6],[-12,-4,-25,-10],[-17,-44]],-12,-80,14,-8);gd([[-4.6,-78],[4.6,-78],[6.6,-8],[-6.6,-8]],-4,-78,4,-8);for(const y of[-62,-46,-30,-16]){E(0,y,3,3);f('#5a3ab8');E(-.8,y-.8,1,1);f('#fff')}gd([[-16,-50],[16,-50],[17,-44],[-17,-44]],0,-50,0,-44);
 /* sleeves; the far hand lifts a little orrery */P([[12,-78],[30,-72,38,-84],[45,-72],[34,-56,16,-58]]);F(V0,V1,14,-84,36,-56,VM);P([[38,-84],[45,-72]],0);L(3,'#f0c85a');E(41,-80,4.8,4.8);F('#efe6ff','#7a62c0',38,-84,44,-76);at(46,-102,0,1,1,()=>{G(0,0,24,'255,230,150',.45+.25*pu);E(0,0,7,7);F('#fffbe0','#f0a82a',-3,-6,4,7,'#ffdc6a');for(const[a,r]of[[.5,15],[-.6,19]]){E(0,0,r,r*.34,a);L(1.5,'#f0d890');const q=ph*(a>0?1:-1),x=Math.cos(q)*r,y=Math.sin(q)*r*.34;const X=x*Math.cos(a)-y*Math.sin(a),Y=x*Math.sin(a)+y*Math.cos(a);E(X,Y,2.8,2.8);F('#ffffff','#7a9ae8',X-2,Y-2,X+2,Y+2)}});
 P([[-12,-78],[-29,-70,-31,-50],[-34,-36],[-19,-37],[-15,-54]]);F(V0,V1,-28,-76,-18,-38,VM);P([[-34,-36],[-19,-37]],0);L(3,'#f0c85a');E(-26,-33,4.8,4.6);F('#efe6ff','#7a62c0',-29,-37,-23,-29);
 /* collar */gd([[-19,-76],[-24,-92],[-11,-85],[0,-80],[11,-85],[24,-92],[19,-76],[0,-70]],0,-92,0,-70);
 /* hooded head: only stars inside */at(0,-94,s*.025,1,1,()=>{vi([[-15,12],[-18,-8,-10,-18],[0,-24,10,-18],[18,-8,15,12],[0,18]],-10,-22,12,14);P([[-10,9],[-12,-6,-5,-11],[2,-14,8,-10],[13,-4,11,9],[1,15]]);F('#1c1048','#05021a',0,-12,0,14);for(const x of[-4,6]){G(x,1,10,'255,236,150',.95);S(x,1,5.4,'#fff8d0',.0)}for(const[x,y]of[[-7,8],[2,10],[9,7],[1,-7]]){E(x,y,.8,.8);f('#cdb8ff')}
  /* crown = five towers */gd([[-15,-13],[-17,-24],[-11,-19],[-9,-33],[-4,-22],[0,-42],[4,-22],[9,-33],[11,-19],[17,-24],[15,-13],[0,-9]],-10,-40,12,-10);for(const[x,y]of[[-9,-34],[0,-43.4],[9,-34]])S(x,y,x?4:6,'#fffbe0',ph*.2);for(const[x,c]of[[-8,'#ff7a9a'],[0,'#7ae0ff'],[8,'#ff7a9a']]){E(x,-15.4+Math.abs(x)*.14,2.5,2.8);F(c,'#3a1a6a',x,-18,x,-12)}});
 g.restore();dots(ph,8,42,0,110,'220,190,255')}
Object.assign(NMOB,{twgate:(t,ph)=>at(0,0,0,.84,.84,()=>gate(t,ph)),twfurn:(t,ph)=>at(0,0,0,.84,.84,()=>furn(t,ph)),twstar:(t,ph)=>at(0,0,0,.86,.86,()=>sover(t,ph))});for(const k of['twgate','twfurn','twstar']){GHK.add(k);XHAT[k]=null}}
/* ---------- v0.99632 the three new keepers have moves of their own (until then all four used the knight's) ----------
   gate: two walls of stone with a safe lane between them · sand under the feet · the ring that is safe close to it, from the third phase followed by a stomp
   furnace: the anchor hammer leaves a burning lane · pulls everybody towards its fire, then blows · fire in front, from the third phase behind too
   sovereign: a cross of light, then the cross between · stars in a row after a player · moon phases: ring, middle, ring */
Object.assign(BZK,{gwall:{s:'l',m:1.7,c:'235,170,90'},anchor:{s:'l',m:2,c:'255,120,50'}});
const TKP={},BFX2={};/* phase starts and looks of blows added later (38zzk) */
const TKX={twgate:['ประตูหมุน! ยืนชิดตัวจึงรอด','โกรธแล้ว! หมุนเสร็จกระทืบต่อ'],twfurn:['เตาเดือด! พื้นลุกเป็นวง หาช่องว่าง','โกรธแล้ว! พ่นไฟหน้าและหลัง'],twstar:['จันทร์เปลี่ยนดวง! สลับเข้าออกให้ทัน','โกรธแล้ว! ดาวไล่ล่าสองคน']};
const TKA={
 twgate(m,t,k,ph,v,pick){
  if(t>m.bc.a){m.bc.a=t+7500*k;const a=bAng(m,v),o=78;bTxtAt(m.id,'🚪 กำแพงคู่! ยืนตรงกลาง','#ffd9a0');for(const s of[-1,1])bossEvent('gwall',m.x-Math.sin(a)*o*s,m.y+Math.cos(a)*o*s*.42,46,1500,m.t,a,520,m.id)}
  if(t>m.bc.c){m.bc.c=t+10000*k;for(let i=0;i<3;i++){const w=pick();bossEvent('sand',cl(w.x+(i?(R()-.5)*260:0),60,WS-60),cl(w.y+(i?(R()-.5)*110:0),60,WS-60),80,1400+i*200,m.t,0,0,m.id)}}
  if(ph>=2&&t>m.bc.b){m.bc.b=t+12000*k;m.bc.a=Math.max(m.bc.a,t+(ph>=3?4200:2600));bossEvent('quake',m.x,m.y,95,1600,m.t,0,320,m.id);if(ph>=3)bLater(m,1700,()=>{bossEvent('stomp',m.x,m.y,150,1300,m.t,0,0,m.id);bLater(m,1350,()=>bStag(m,2200))})}},
 twfurn(m,t,k,ph,v,pick){
  if(t>m.bc.a){m.bc.a=t+7000*k;const a=bAng(m,v),L=cl(Math.hypot(v.x-m.x,(v.y-m.y)/.42)+90,260,520);bTxtAt(m.id,'⚓ ค้อนสมอ! พื้นตามรอยจะลุก','#ffb070');bossEvent('anchor',m.x,m.y,50,1300,m.t,a,L,m.id);for(let i=1;i<=3;i++)bossEvent('lava',cl(m.x+Math.cos(a)*L*i/3.2,60,WS-60),cl(m.y+Math.sin(a)*L*i/3.2*.42,60,WS-60),62,1900+i*130,m.t,0,0,m.id);
   if(ph>=3)bLater(m,2700,()=>{const b=bAng(m,pick());for(const o of[0,Math.PI])bossEvent('fcone',m.x,m.y,30,1300,m.t,b+o,330,m.id)})}
  if(t>m.bc.c){m.bc.c=t+15000*k;m.bc.a=Math.max(m.bc.a,t+4600);bossEvent('pull',m.x,m.y,0,2600,m.t,0,0,m.id);bossEvent('slam',m.x,m.y,165,2700,m.t,0,0,m.id);bLater(m,2750,()=>bStag(m,1800))}
  if(ph>=2&&t>m.bc.b){m.bc.b=t+13000*k;const g0=R()*8|0;for(let i=0;i<8;i++){if(i===g0||i===(g0+1)%8)continue;const a=i/8*6.283;bossEvent('lava',cl(m.x+Math.cos(a)*225,60,WS-60),cl(m.y+Math.sin(a)*225*.42,60,WS-60),88,1500+i*60,m.t,0,0,m.id)}}},
 twstar(m,t,k,ph,v,pick){
  if(t>m.bc.a){m.bc.a=t+8500*k;const a=bAng(m,v);bTxtAt(m.id,'✨ กางเขนแสง! ก้าวเข้าช่องว่าง','#ffe9b0');const X=q=>{for(let i=0;i<4;i++)bossEvent('beam',m.x,m.y,42,1300,m.t,a+i*1.5708+q*.7854,560,m.id)};X(0);bLater(m,1350,()=>X(1))}
  if(t>m.bc.c){m.bc.c=t+10000*k;const go=w0=>{for(let i=0;i<5;i++)bLater(m,i*420,()=>{const w=pick2(w0,pick);bossEvent('star',cl(w.x,60,WS-60),cl(w.y,60,WS-60),78,1150,m.t,0,0,m.id)})};go(v.p);if(ph>=3)go(pick().p)}
  if(ph>=2&&t>m.bc.b){m.bc.b=t+15000*k;m.bc.a=Math.max(m.bc.a,t+5200);bossEvent('waver',m.x,m.y,130,1500,m.t,0,360,m.id);bLater(m,1300,()=>bossEvent('star',m.x,m.y,170,1400,m.t,0,0,m.id));bLater(m,2700,()=>bossEvent('waver',m.x,m.y,130,1300,m.t,0,360,m.id));bLater(m,4100,()=>bStag(m,1800))}}};
/* where that player is now (or anybody near, when he has left) */
const pick2=(p,pick)=>livePos2().find(a=>a.p===p)||pick();
const livePos2=()=>{const L=[];if(me&&!me.dead)L.push({x:me.x,y:me.y,p:my6()});for(const[k,o]of others)if(!o.p.dead)L.push({x:+o.p.x,y:+o.p.y,p:k.slice(0,6)});return L};
const twK=(o)=>{MT.push(Object.assign({},MT[TWB],o));return MT.length-1};
const TWB1=twK({n:'ผู้เฝ้าประตูหอคอย',lv:40,hp:20000,atk:145,exp:14000,jx:11000,el:'e',dv:'twgate',bk:'twgate',h:104,bx:22,rc:'formless',sa:null,dr:[['blue',1],['scape',.15],['fboots',.1],['smithc',.4],['c_twgate',.04]],mvp:[['blue',1],['frostblade',.08],['lbow',.08]]}),
 TWB3=twK({n:'แม่ทัพหอคอยเพลิง',lv:95,hp:240000,atk:560,exp:150000,jx:120000,el:'f',dv:'twfurn',bk:'twfurn',h:112,bx:26,rc:'formless',dr:[['blue',1],['darmor',.08],['dboots',.08],['fcape',.1],['smithc',.7],['c_twfurn',.04]],mvp:[['blue',1],['dring',.08],['dhelm',.08],['dsword',.06],['istaff',.06],['dbow',.06]]}),
 TWB4=twK({n:'จอมราชันหอคอยดารา',lv:125,hp:650000,atk:850,exp:420000,jx:330000,el:'h',dv:'twstar',bk:'twstar',h:130,bx:26,rc:'formless',dr:[['blue',1],['starmor',.06],['stcape',.07],['stboots',.07],['smithc',1],['c_twstar',.04]],mvp:[['blue',1],['stamulet',.07],['stsword',.05],['ststaff',.05],['stbow',.05],['stcrown',.03]]});
ALBC=null;cardMob=null; /* the album and the card pictures look the new keepers up again */
const TWT=[
{id:'tower',lv:30,n:'ทรายและสุสาน',c:'#c8923a',b:TWB1,F:[['ทรายเดือด',[[8,3],[10,3]]],['สุสานหลอน',[[11,3],[12,4]]],['ฝูงวิญญาณ',[[13,4],[48,2]]],['สวนเห็ดราตรี',[[158,3],[159,2],[160,2]]],['ผู้เฝ้าประตู',[[TWB1,1],[13,2]]]],
 z:[3000,80],ex:8,it:[['orange',10],['blue',5],['gbox',1]],eq:['frostblade','lbow','astaff','hmace','fplate','scape','srobe','fboots','larmor','bring','bshield'],sh:'เกราะ อาวุธ Lv 30–48'},
{id:'tower2',lv:60,n:'ปราการเหมันต์',c:'#4a8ac8',b:TWB,F:[['ลมหนาว',[[17,4],[15,3]]],['กองทัพศพ',[[50,4],[51,3]]],['ผาวายุ',[[153,4],[154,3]]],['โถงอัศวิน',[[18,3],[16,2],[52,2]]],['ผู้คุมหอคอย',[[TWB,1],[52,2]]]],
 z:[7000,90],ex:9,it:[['orange',12],['blue',8],['gbox',1],['pshard',1]],eq:['qring','ftiara','tsword','sarmor','ccrown','tmace','bstaff','fbow','skatar','shdag','cg_armor','cg_cape','cg_boots','cg_sword','cg_staff','cg_bow'],sh:'เกราะ อาวุธ Lv 50–65'},
{id:'tower3',lv:90,n:'เปลวไฟใต้สมุทร',c:'#d8503a',b:TWB3,F:[['ไอร้อน',[[21,4],[155,3]]],['ทัพเงือกเพลิง',[[22,4],[56,3]]],['ใต้คลื่น',[[57,3],[58,3]]],['เพลงไซเรน',[[23,3],[59,2],[58,2]]],['แม่ทัพหอคอยเพลิง',[[TWB3,1],[22,2]]]],
 z:[11000,100],ex:10,it:[['orange',15],['blue',12],['gbox',2],['pshard',3]],eq:['darmor','fcape','dboots','dsword','istaff','dbow','lmace','ddag','dkatar','wsabre','wstaff','wbow','carmor','finboots','pring','dring'],sh:'เกราะ อาวุธ Lv 75–92'},
{id:'tower4',lv:110,n:'บัลลังก์ดารา',c:'#7a4ad0',b:TWB4,F:[['แสงแรก',[[28,4],[30,4]]],['องครักษ์ดารา',[[29,3],[34,3]]],['อุกกาบาต',[[31,3],[35,2]]],['จักรกลปิดล้อม',[[36,3],[37,1],[34,2]]],['จอมราชันหอคอยดารา',[[TWB4,1],[34,2]]]],
 z:[16000,120],ex:10,it:[['orange',20],['blue',15],['gbox',2],['pshard',5],['tcoin',3]],eq:['stsword','ststaff','stbow','stmace','stdag','stkatar','stham','starmor','stcape','stboots','stshield','stamulet'],sh:'เซตดารา Lv 105'}];
for(const[i,o]of[[1,{bg:'#101a2a',mm:'#7f9cb8',seed:92}],[2,{bg:'#2a100c',mm:'#8a4030',seed:94}],[3,{bg:'#140c2c',mm:'#5a48a0',seed:95}]])MAPS[TWT[i].id]=Object.assign({},MAPS.tower,o,{id:TWT[i].id,n:`หอคอยบททดสอบ ขั้น ${i+1}`,tt:i+1,portals:[{x:700,y:1320,to:'field',ax:1776,ay:1450,n:'กลับเมือง'}]});
MAPS.tower.tt=1;MAPS.tower.portals[0].ax=1776;MAPS.tower.portals[0].ay=1450;for(const T of TWT)if(!SONGS[T.id])SONGS[T.id]=SONGS.tower;
const twT=()=>TWT[(MAP&&MAP.tt||1)-1]||TWT[0],twFl=T=>T.F.map((f,i)=>({n:`ชั้น ${i+1} · ${f[0]}`,w:f[1]})),twTierFor=lv=>{let k=0;TWT.forEach((T,i)=>{if(lv>=T.lv)k=i});return k};
/* blessings */
const TBL={
 might:{i:'⚔️',n:'คมดาบแสง',d:'พลังโจมตีและเวท +15%',b:{atkP:15,matkP:15}},
 vital:{i:'❤️',n:'หัวใจยักษ์',d:'HP สูงสุด +25%',b:{hpP:25}},
 guard:{i:'🛡️',n:'เกราะศิลา',d:'DEF +25 MDEF +25',b:{def:25,mdef:25}},
 leech:{i:'🩸',n:'ดูดเลือด',d:'ตีแล้วได้ HP คืน 3% ของดาเมจ',b:{ls:3}},
 crit:{i:'🎯',n:'ตาเหยี่ยว',d:'คริติคอล +15 แม่นยำ +20',b:{crit:15,hit:20}},
 haste:{i:'💨',n:'มือไว',d:'ตีเร็วขึ้น 15%',b:{twas:15}},
 mana:{i:'💧',n:'สายธารมนตร์',d:'SP สูงสุด +200 ตีแล้วได้ SP คืน',b:{sp:200,sdr:2}},
 cast:{i:'✨',n:'คำร่ายลัด',d:'ร่ายเร็วขึ้น 25%',b:{cst:25}},
 rest:{i:'🍃',n:'สายลมพัก',d:'ผ่านชั้นแล้ว HP SP เต็ม',u:1},
 rise:{i:'🔥',n:'ปีกเพลิง',d:'หมดสติครั้งแรก ลุกได้เอง HP 50%',u:1},
 hunt:{i:'👑',n:'ล่าผู้คุม',d:'ดาเมจใส่บอสหอคอย +25%'},
 gold:{i:'💰',n:'โชคลาภ',d:'เงินจากหีบ +50%',u:1}};
let TB={r:'',l:[],o:null,q:0,used:0};
const tbN=k=>TB.l.filter(x=>x===k).length;
function twBon(b){for(const k of TB.l)for(const[a,v]of Object.entries(TBL[k].b||{}))b[a]=(b[a]||0)+v}
const tbSet=()=>{me._eb=null;fixHp();renderBar()};
function tbReset(r){const h=TB.l.length;TB={r:r||'',l:[],o:null,q:0,used:0};if(h&&me)tbSet();tbDraw()}
function tbRoll(){const P=Object.keys(TBL).filter(k=>!(TBL[k].u&&tbN(k))&&!(k==='cast'&&!isCaster()&&me.c!=='pr'&&me.c!=='ab')),o=[];while(o.length<3&&P.length)o.push(P.splice(R()*P.length|0,1)[0]);return o}
function tbOffer(){TB.q++;if(!TB.o)TB.o=tbRoll();tbDraw(1)}
function tbPick(k){if(!TB.o||!TB.o.includes(k)||!me)return;const D0=der(me).mhp;TB.l.push(k);TB.q--;TB.o=TB.q>0?tbRoll():null;tbSet();const D=der(me);if(D.mhp>D0&&!me.dead)me.hp=Math.min(D.mhp,me.hp+D.mhp-D0);if(k==='rest'&&!me.dead){me.hp=D.mhp;me.sp=D.msp}
 sfx('buff');addFx('txt',me.x,me.y-110,0,0,1800,{s:`${TBL[k].i} ${TBL[k].n}`,c:'#ffe9a0'});addFx('ring',me.x,me.y-10,0,0,600,{r:44,c:'#ffe9a0'});tbDraw(TB.o?1:0)}
/* the offer sits above the hotbar; it can be folded and stays until a blessing is taken */
let tbFold=0;
function tbDraw(open){let e=document.getElementById('twB');if(!TB.o){if(e)e.remove();return}if(open!=null)tbFold=0;if(!e){e=document.createElement('div');e.id='twB';document.getElementById('hud').appendChild(e)}
 e.className=tbFold?'fd':'';setH(e,tbFold?`<button data-tbf="1">🎁 เลือกพร${TB.q>1?` x${TB.q}`:''}</button>`:`<div class="th"><b>🎁 เลือกพร 1 อย่าง</b><small>ใช้ได้จนจบรอบนี้</small><button data-tbf="1" aria-label="ย่อ">▾</button></div><div class="tr">${TB.o.map(k=>{const B=TBL[k],n=tbN(k);return`<button data-tbk="${k}"><i>${B.i}</i><b>${B.n}${n?` +${n}`:''}</b><small>${B.d}</small></button>`}).join('')}</div>`)}
document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('#twB button');if(!b||!me)return;e.stopPropagation();if(b.dataset.tbf){tbFold=tbFold?0:1;sfx('ui',.5);tbDraw()}else if(b.dataset.tbk)tbPick(b.dataset.tbk)});
setInterval(()=>{if((TB.r||TB.o)&&(!me||!MAP||!MAP.tower||MAP.endless||TB.r!==TW.r))tbReset()},400);
const twHud=()=>TB.l.length?'<br>'+[...new Set(TB.l)].map(k=>TBL[k].i+(tbN(k)>1?tbN(k):'')).join(' '):'';
{const U=uHitMod;uHitMod=(m,d)=>{d=U(m,d);const n=d>0&&MAP&&MAP.tt?tbN('hunt'):0;return n&&MT[m.t]&&MT[m.t].boss?Math.round(d*(1+.25*n)):d};
 const S=lnSave;lnSave=D=>{if(MAP&&MAP.tt&&tbN('rise')&&!TB.used){TB.used=1;me.hp=Math.max(1,D.mhp>>1);me.lfInv=Math.max(me.lfInv||0,now()+3000);sfx('lvl');num(me.x,me.y-70,'ปีกเพลิง!','#ffb45a',1.2);addFx('ring',me.x,me.y-10,0,0,800,{r:80,c:'#ff9a3a'});return true}return S(D)}}
/* the run as one player sees it */
{const W0=twWatch;twWatch=()=>{if(!MAP||!MAP.tower||!me||MAP.endless){W0();return}const key=TW.r+':'+TW.f+':'+TW.s;if(key===twLast)return;twLast=key;const T=twT(),F=TWF[TW.f-1];
 if(TW.s===1)sys(`🗼 ${MAP.n} (${T.n}) ชั้น 1 จะเริ่มในอีกไม่กี่วินาที รวมพลให้พร้อม!`);
 else if(TW.s===2&&F){if(TB.r!==TW.r){tbReset(TW.r)}me.twr=TW.r;addFx('txt',me.x,me.y-120,0,0,2200,{s:F.n,c:'#ffd54a'});sys(`หอคอย: ${F.n}`);sfx('buff')}
 else if(TW.s===3){if(me.twr===TW.r&&!me.dead){if(tbN('rest')){const D=der(me);me.hp=D.mhp;me.sp=D.msp}if(TB.r===TW.r)tbOffer()}sys(`ผ่านชั้น ${TW.f} แล้ว! เลือกพรก่อนขึ้นชั้นต่อไป`)}
 else if(TW.s===4&&me.twr===TW.r&&twGot!==TW.r){twGot=TW.r;if(me.dead)toast('หมดสติอยู่ เลยไม่ได้รางวัลหอคอยรอบนี้');else twReward()}}}
const twDone=k=>((me.cn&&me.cn.twc)|0)>>k&1;
twReward=()=>{const t=Date.now(),k=(MAP.tt||1)-1,T=TWT[k],first=!twDone(k),got=[];
 if(first){me.cn=me.cn||{};me.cn.twc=((me.cn.twc)|0)|1<<k;const q=5*(k+1);addItem('tcoin',q);addItem('gbox',1);got.push([['tcoin',q],['gbox',1]])}
 if(t<(me.twT||0)){if(first)twWin(T,k,got[0],0,1);else toast(`พิชิตหอคอยแล้ว! รับหีบรางวัลได้อีกครั้งใน ${Math.ceil((me.twT-t)/60000)} นาที`);save(true);return}
 me.twT=t+TWCD;cnt('tw');gpAdd(20);gwAdd('f',5);const z=Math.round((T.z[0]+me.lv*T.z[1])*(tbN('gold')?1.5:1)),L=[];me.z+=z;for(const[id,q]of T.it){addItem(id,q);L.push([id,q])}
 const E=T.eq.filter(id=>IT[id]);if(R()<.4){const id=E[R()*E.length|0];addItem(id,1);L.push([id,1])}const C=Object.keys(IT).filter(id=>IT[id].k==='card'&&!IT[id].nd);if(R()<.12){const id=C[R()*C.length|0];addItem(id,1);L.push([id,1])}
 const low=TWT[k+1]&&me.lv>=TWT[k+1].lv?.4:1,p=T.ex/100*low;gainExp(Math.max(1,Math.floor(need(me.lv)*p)),Math.max(1,Math.floor(jneed(me.c,me.jlv)*p)));
 sfx('mvp');shake=6;addFx('txt',me.x,me.y-130,0,0,2600,{s:'พิชิตหอคอย!',c:'#ffd54a'});const all=[];for(const[i,q]of[...(got[0]||[]),...L]){const o=all.find(e=>e[0]===i);if(o)o[1]+=q;else all.push([i,q])}logAdd(`<span class="j">หีบรางวัลหอคอย ขั้น ${k+1}: ${esc([`${z.toLocaleString()} z`,...all.map(([i,q])=>IT[i].n+(q>1?' x'+q:''))].join(', '))}</span>`);twWin(T,k,all,z,first);save(true)};
function twWin(T,k,L,z,first){winShow({t:'พิชิตหอคอย!',s:`ขั้น ${k+1} · ${T.n}`,r:first?'<span class="spb">🏅 พิชิตขั้นนี้ครั้งแรก</span>':'',h:`<div class="twr">${z?`<div class="twz">💰 <b>${z.toLocaleString()}</b> z</div>`:''}<div class="twg">${L.map(([id,q])=>`<div>${ico({id,q,r:0,c:[]})}<small>${esc(IT[id].n)}</small></div>`).join('')}</div>${TB.l.length?`<p class="kft">พรรอบนี้: ${TB.l.map(x=>TBL[x].i+' '+TBL[x].n).join(' · ')}</p>`:''}</div>`,f:'<button class="kgo" data-kclose="1">รับแล้ว</button>'},'twwin','w')}
/* window at the tower keeper */
let twSel=-1;
towerUI=n=>{n=n||NPC.find(x=>x.k==='tower');if(twMode==='e'&&me.lv>=90){etUI(n);return}if(twSel<0)twSel=twTierFor(me.lv);const cd=Math.max(0,(me.twT||0)-Date.now()),T=TWT[twSel],a=me.lv>=T.lv,low=TWT[twSel+1]&&me.lv>=TWT[twSel+1].lv;
 winShow({n,s:`Lv ${T.lv}+`,b:'"ผ่านแต่ละชั้นแล้วเลือกพรให้ดี มันอยู่กับเจ้าแค่รอบเดียว"',h:twTabs()+`<div class="twt">${TWT.map((q,i)=>`<button data-twsel="${i}" class="${i===twSel?'on':''}${me.lv<q.lv?' lk':''}" style="--c:${q.c}"><b>ขั้น ${i+1}</b><small>${me.lv<q.lv?'🔒 ':twDone(i)?'🏅 ':''}Lv ${q.lv}</small></button>`).join('')}</div>
 <div class="nwtw" style="background:linear-gradient(160deg,color-mix(in srgb,${T.c} 62%,#1c1a3a),#1f2348)"><div class="fl"><i class="bs">👑 ${esc(T.F[4][0])}</i>${[3,2,1,0].map(i=>`<i>${i+1} · ${esc(T.F[i][0])}</i>`).join('')}</div><div class="nf"><b>หีบรางวัล</b> <span class="pill${cd?' no':''}">${cd?`อีก ${Math.ceil(cd/60000)} นาที`:'พร้อมรับ'}</span><div class="rw">${T.it.map(([id,q])=>`<img src="${iconURL(id)}" alt="${esc(IT[id].n)}">`).join('')}</div><small>💰 ${(T.z[0]+me.lv*T.z[1]).toLocaleString()} z<br>ลุ้น ${T.sh} และการ์ด${twDone(twSel)?'':`<br>🏅 ครั้งแรก: เหรียญหอคอย x${5*(twSel+1)}`}</small></div></div>
 <div class="nwck">${a?'':wChk(0,`Base Level ${T.lv} ขึ้นไป`,`ตอนนี้ ${me.lv}`)}<span>🎁 ผ่านชั้น 1–4 เลือกพรได้ชั้นละ 1 จาก 3 ใช้ได้จนจบรอบ</span><span>👥 ทุกคนในขั้นเดียวกันสู้ด้วยกัน คนเยอะมอนเยอะ</span><span>⏱️ อยู่จนล้มผู้คุมได้ ถึงได้หีบ · รับได้ทุก 15 นาที รวมทุกขั้น</span>${low?'<span>📉 เลเวลสูงกว่าขั้นนี้แล้ว EXP จากหีบจะน้อยลง</span>':''}</div>`,f:`<button class="kgo" data-twgo="${twSel+1}" ${a?'':'disabled'}>⚔ เข้าหอคอย ขั้น ${twSel+1}</button>`},'tower','t')};
$('#dB').addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('button');if(!b||!me)return;if(b.dataset.twsel!=null){twSel=+b.dataset.twsel;sfx('ui',.5);towerUI(dlgNpc)}});
