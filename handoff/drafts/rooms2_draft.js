/* rooms, round 2 (owner 1 Jan 17:48 "design again, 3 kinds"): A house cut open, a floor at a time; B room seen from a corner; C cottage with its own garden. Needs rooms_draft.js in the same block */
const at=(x,y,s,f)=>{g.save();g.translate(x,y);g.scale(s,s);try{f()}finally{g.restore()}};
const V=(k,x,y,s,v)=>at(x,y,(s||1)/1.3,()=>arenaKit['v_'+k](v||0));
/* ---- A ---- */
const cell=(x,y,w,h,o)=>{/* x,y = left, floor line; a strip of floor below */const d=20;g.fillStyle=o.wall;g.fillRect(x,y-h,w,h);on(()=>{g.fillStyle=o.w2;for(let i=0;i<w;i+=14)g.fillRect(x+i,y-h,6,h);if(o.low){g.fillStyle=o.low;g.fillRect(x,y-20,w,20);g.fillStyle='rgba(255,255,255,.3)';g.fillRect(x,y-22,w,2)}g.fillStyle='rgba(50,26,30,.22)';g.fillRect(x,y-h,w,6)});const q=g.createLinearGradient(0,y,0,y+d);q.addColorStop(0,o.fl||'#b87c48');q.addColorStop(1,o.fl2||'#d8a468');g.fillStyle=q;g.fillRect(x,y,w,d);on(()=>{g.fillStyle='rgba(70,34,20,.28)';g.fillRect(x,y,w,1.4);g.fillRect(x,y+8,w,1.1);for(let i=12;i<w;i+=34){g.fillRect(x+i,y+1,1.1,7);g.fillRect(x+i+16,y+9,1.1,11)}})};
const inC=(x,y,w,h,f)=>{g.save();g.beginPath();g.rect(x,y-h,w,h+20);g.clip();g.translate(x+w/2,y);try{f()}finally{g.restore()}};
const houseA=()=>{g.fillStyle='rgba(40,60,20,.25)';el(0,10,190,16);
 /* roof behind */two(()=>{box('#a8988c',92,-382,20,60,1);box('#bcaea2',88,-388,28,9,1);nF('#7a4a2e',-166,-214,[-92,-352],[92,-352],[166,-214])});
 two(()=>box('#7a4a2e',-158,-222,316,232,3));
 const c=[[-150,-20,146,86,{wall:'#f6e2c0',w2:'rgba(214,160,100,.16)',low:'#b87c4c'}],[4,-20,146,86,{wall:'#dff0dc',w2:'rgba(110,170,110,.18)',low:'#ecd8ae'}],[-150,-130,146,82,{wall:'#f8d8e0',w2:'rgba(230,140,160,.16)',low:'#f8ecd8'}],[4,-130,146,82,{wall:'#cfdcf4',w2:'rgba(90,120,190,.16)',low:'#a87448'}]];
 for(const q of c)cell(...q);
 /* attic */g.save();nP(-142,-218,[-84,-338],[84,-338],[142,-218]);g.clip();cell(-150,-240,300,110,{wall:'#565090',w2:'rgba(255,255,255,.05)',fl:'#7a4f5a',fl2:'#9a6a64'});g.restore();
 const S=.72;
 inC(...c[0].slice(0,4),()=>{at(-36,6,S,()=>F.fire());at(34,-48,S,()=>A.flag());at(40,8,S,()=>F.sofa('#d8a04a'));rug(4,13,34,6,'#c8563e','#ffe0a0');who('kn',{hair:'#e8c04a'},0,14,.86);glow(-36,-8,60,.35)});
 inC(...c[1].slice(0,4),()=>{at(-34,-52,S,()=>{A.win(50,38);A.cur(50,38,'#f4a0b4')});at(-32,10,S,()=>F.table());at(-58,9,S,()=>F.chair());at(44,5,S,()=>F.ward());at(10,5,S,()=>F.plant());who('ac',{hair:'#8a4232',hs:2},2,15,.86);at(54,15,S,()=>F.basket());at(54,12,.8,()=>pet('bee',0,0,-1))});
 inC(...c[2].slice(0,4),()=>{at(-32,8,S,()=>F.bed('#e88aa0'));at(36,-50,S,()=>{A.win(40,34);A.cur(40,34,'#c8a0f0')});at(58,6,S,()=>F.lamp());at(28,12,S,()=>F.chest());at(-32,-58,S,()=>A.pic(0))});
 inC(...c[3].slice(0,4),()=>{at(-44,6,S,()=>F.shelf());at(-8,6,S,()=>F.trophy());at(44,-54,S,()=>A.sword());at(36,11,S,()=>F.table());at(58,8,S,()=>F.plant())});
 g.save();g.translate(0,-240);at(0,-48,S,()=>A.win(66,50,'n'));at(-62,8,S*.86,()=>F.big('#7a5ab8'));at(34,10,S,()=>F.tele());at(74,8,S,()=>F.lamp());glow(74,-30,60,.4);g.restore();
 /* beams between the rooms, ladder */two(()=>{for(const y of[0,-110,-220])box('#8f5e36',-162,y-1,324,9,2);box('#8f5e36',-5,-216,10,216,1);for(const s of[-1,1])box('#8f5e36',s*156-6,-222,12,230,2)});
 two(()=>{for(const s of[-1,1]){nF('#d9a850',s*180,-206,[s*100,-366],[s*84,-352],[s*152,-206,s*160,-200])}nF('#d9a850',-102,-364,[0,-384,102,-364],[90,-346],[0,-362,-90,-346])});on(()=>{const r=SCART.rnd(8);for(const s of[-1,1])for(let i=0;i<26;i++){const t=r(),x=s*(100+t*72),y=-358+t*146;nL(i%2?'rgba(120,76,24,.35)':'rgba(255,232,160,.6)',1.3,[[x-s*6*r(),y,x+s*3-s*6*r(),y+8]])}});
 two(()=>{box('#8f5e36',-150,8,300,7,2)});bedG(-172,6);bedG(172,6)};
const bedG=(x,y)=>on(()=>{for(let i=0;i<9;i++){g.fillStyle=i%2?'#5aa648':'#7cc458';el(x-14+i*3.6,y-3-(i%3)*3,7,6)}for(let i=0;i<5;i++)ffl(x-12+i*6,y-8-(i%2)*5,2,['#ff9ac0','#fff','#ffd84a'][i%3])});
const lock=(x,y,w,h)=>{g.fillStyle='rgba(36,28,52,.62)';g.fillRect(x,y-h,w,h+20)};
/* ---- B: corner view. floor axes x to the right-down, y to the left-down ---- */
const KX=.9,KY=.46,I=(x,y,z)=>[(x-y)*KX,(x+y)*KY-(z||0)];
const pX=(y0,f)=>{g.save();g.transform(KX,KY,0,1,...I(0,y0));try{f()}finally{g.restore()}},pY=(x0,f)=>{g.save();g.transform(KX,-KY,0,1,...I(x0,0));try{f()}finally{g.restore()}},pF=(z,f)=>{g.save();g.transform(KX,KY,-KX,KY,0,-z);try{f()}finally{g.restore()}};
const mix=(c,t,k)=>{const a=parseInt(c.slice(1),16),h=s=>{const v=a>>s&255;return Math.round(v+(t-v)*k)};return`rgb(${h(16)},${h(8)},${h(0)})`};
const poly=P=>{g.beginPath();P.forEach((p,i)=>i?g.lineTo(...p):g.moveTo(...p));g.closePath()};
const ib=(x,y,z,w,d,h,c)=>{const X=x+w,Y=y+d,Z=z+h;poly([I(x,y,Z),I(X,y,Z),I(X,y,z),I(X,Y,z),I(x,Y,z),I(x,Y,Z)]);g.strokeStyle='#2c2030';g.lineWidth=2.4;g.lineJoin='round';g.stroke();g.fillStyle=c;g.fill();poly([I(x,Y,Z),I(X,Y,Z),I(X,Y,z),I(x,Y,z)]);g.fillStyle=mix(c,255,.05);g.fill();poly([I(X,y,Z),I(X,Y,Z),I(X,Y,z),I(X,y,z)]);g.fillStyle=mix(c,20,.24);g.fill();poly([I(x,y,Z),I(X,y,Z),I(X,Y,Z),I(x,Y,Z)]);g.fillStyle=mix(c,255,.34);g.fill()};
const bb=(x,y,f,s)=>{const[a,b]=I(x,y);at(a,b,s||1,f)};
const roomB=()=>{const N=168,H=118;
 /* base and walls */poly([I(-7,-7,H+4),I(N,-7,H+4),I(N,-7,-12),I(N+7,N+7,-12),I(-7,N,-12),I(-7,N,H+4)]);
 ib(-7,-7,-12,N+14,N+14,12,'#8a5636');
 ib(-7,-7,0,N+7,7,H,'#8a5636');ib(-7,0,0,7,N,H,'#8a5636');
 pX(0,()=>{g.fillStyle='#ffe9cf';g.fillRect(0,-H,N,H);g.fillStyle='rgba(240,180,120,.2)';for(let i=0;i<N;i+=16)g.fillRect(i,-H,7,H);g.fillStyle='#e8b890';g.fillRect(0,-26,N,26);g.fillStyle='#fff6e6';g.fillRect(0,-28,N,3)});
 pY(0,()=>{g.fillStyle='#f4d3b6';g.fillRect(-N,-H,N,H);g.fillStyle='rgba(214,150,100,.2)';for(let i=0;i<N;i+=16)g.fillRect(-N+i,-H,7,H);g.fillStyle='#d8a27c';g.fillRect(-N,-26,N,26);g.fillStyle='#fdeed8';g.fillRect(-N,-28,N,3)});
 pF(0,()=>{g.beginPath();g.rect(0,0,N,N);g.clip();g.fillStyle='#dba56a';g.fillRect(0,0,N,N);const r=SCART.rnd(3);for(let y=0;y<N;y+=14){g.fillStyle='rgba(80,40,20,.25)';g.fillRect(0,y,N,1.4);for(let x=r()*40;x<N;x+=40+r()*30){g.fillRect(x,y,1.4,14);if(r()<.35){g.fillStyle='rgba(255,240,210,.2)';g.fillRect(x,y,36,14);g.fillStyle='rgba(80,40,20,.25)'}}}
  g.fillStyle='rgba(70,30,20,.2)';g.fillRect(0,0,N,5);g.fillRect(0,0,5,N);
  for(const[a,c]of[[40,'#5a3038'],[38,'#5f8fd0'],[32,'#e8f0ff'],[30,'#5f8fd0'],[16,'#ffe7a0'],[14,'#5f8fd0']]){g.fillStyle=c;g.beginPath();g.ellipse(112,112,a,a,0,0,7);g.fill()}});
 /* on the walls */pX(0,()=>{at(36,-76,.86,()=>{A.win(52,42,'r');A.cur(52,42,'#f4a0b4')})});pY(0,()=>{at(-60,-76,.9,()=>A.pic(1,30,24));});
 /* light through the window */g.save();g.globalCompositeOperation='lighter';pF(0,()=>{g.beginPath();g.rect(0,0,N,N);g.clip();g.fillStyle='rgba(255,225,140,.16)';nP(64,20,[92,30],[120,168],[80,168]);g.fill()});g.restore();
 /* bed, its head to the right wall */ib(8,4,0,56,6,44,'#a87040');ib(10,10,0,52,78,9,'#a87040');ib(12,11,9,48,75,9,'#fff8ee');ib(16,14,18,40,16,6,'#ffffff');ib(10,38,8,52,50,13,'#ec8aa4');ib(10,38,20,52,9,2.4,'#fff1f4');on(()=>0);
 /* bedside chest */ib(68,4,0,20,18,20,'#c08a50');bb(78,13,()=>{g.translate(0,-20);g.scale(.62,.62);F.lamp()});
 /* fireplace */ib(108,0,62,34,12,H-62,'#c4b4aa');ib(100,0,0,50,18,56,'#cdbdb2');ib(97,0,56,56,21,6,'#a87040');pX(18,()=>{g.fillStyle='#3a2224';g.beginPath();g.roundRect(110,-40,30,40,[14,14,0,0]);g.fill();at(125,0,.8,()=>{SHM=2;nF('#ff8a2a',-13,-2,[-12,-20,-6,-17],[-4,-30,1,-37],[4,-26,8,-20],[13,-16,13,-2]);nF('#ffe07a',-7,-2,[-5,-14,0,-22],[6,-14,7,-2])});g.strokeStyle='rgba(90,76,70,.35)';g.lineWidth=1.2;for(const[x,y]of[[101,-14],[101,-30],[101,-46],[141,-14],[141,-30],[141,-46],[118,-52]])g.strokeRect(x,y,8,9)});ib(106,6,62,7,7,11,'#5f8fd0');ib(136,6,62,8,8,8,'#e8c05a');
 /* bookshelf at the left wall */ib(0,100,0,16,46,84,'#9a6238');pY(16,()=>{g.fillStyle='#5e3a26';g.fillRect(-143,-80,40,76);const r=SCART.rnd(4),C=['#c8563e','#4f7fd0','#e8b04a','#5aa058','#8a5ab8','#e8dcc4'];for(let k=0;k<3;k++){const y=-6-k*25;g.fillStyle='#b07a48';g.fillRect(-143,y,40,3);for(let i=0;i<(k===1?5:8);i++){const h=13+r()*6;g.fillStyle=C[(i*5+k)%6];g.fillRect(-142+i*4.8,y-h,4.1,h)}}at(-112,-31,.5,()=>{SHM=2;F.plant()})});
 bb(14,160,()=>F.plant());
 /* table and stools on the rug */const[tx,ty]=I(112,112);at(tx,ty,1,()=>{for(const[x,y]of[[-15,2],[15,2],[0,9]])two(()=>box('#8f5e36',x-2.4,y-20,4.8,20,1));two(()=>{g.beginPath();g.ellipse(0,-20,27,13.5,0,0,7);cF('#c88a50',-27,-34,27,-6)});g.fillStyle='#8f5e36';two(()=>{nF('#ffffff',-14,-30,[-5,-30],[-6,-22],[-9.5,-20.4,-13,-22]);nF('#e07a5a',5,-20,[5,-30],[9,-32,13,-30],[13,-20],[9,-18,5,-20])});ffl(9,-36,3,'#ff9ac0')});
 for(const[x,y,c]of[[76,112,'#8fc46a'],[142,140,'#f4a04a']])bb(x,y,()=>{shd(13,5);two(()=>{nF(c,-13,-12,[-14,2,0,3],[14,2,13,-12]);g.beginPath();g.ellipse(0,-12,13,6.4,0,0,7);cF(mix(c,255,.3).replace('rgb','rgb'),-13,-19,13,-5)})});
 glow(...(()=>{const[a,b]=I(125,20);return[a,b-14]})(),70,.35);bb(146,76,()=>{who('ac',{hair:'#8a4232',hs:2,f:-1},0,0,1)});bb(56,148,()=>{F.basket();pet('wolf',0,-6,1)});};
/* ---- C: cottage without a roof, and a garden ---- */
const gardC=()=>{const W=340,T=-190,B=190;g.save();g.beginPath();g.roundRect(-W/2-14,T-30,W+28,B-T+60,22);g.clip();g.fillStyle='#7ac450';g.fillRect(-260,-260,520,560);const r=SCART.rnd(9);for(let i=0;i<70;i++){g.fillStyle=i%2?'rgba(176,228,104,.3)':'rgba(50,130,60,.14)';el((r()-.5)*380,(r()-.5)*460,16+r()*30,8+r()*12)}for(let i=0;i<90;i++){const x=(r()-.5)*370,y=(r()-.5)*440;nL(['#4f9e40','#8fd860'][i%2],1.5,[[x,y,x-2,y-6],[x+2,y,x+3.6,y-7]])}
 const way=(k,c,q)=>{g.fillStyle=c;const z=SCART.rnd(5);for(let y=14;y<230;y+=5)el(Math.sin(y/46)*12+(z()-.5)*3,y,17+k,9+k*.5);for(let x=0;x<104;x+=5)el(x,128+Math.sin(x/20)*3,10+k,11+k)};way(3,'#b88d54');way(0,'#dcb47c');way(-5,'#e8c690');
 /* pond */two(()=>{nF('#c9b89a',-150,116,[-156,76,-112,74],[-62,72,-62,112],[-60,150,-108,150],[-148,150,-150,116])});nF('#5cb4e4',-142,114,[-146,84,-110,82],[-70,82,-70,112],[-70,142,-108,142],[-140,142,-142,114]);on(()=>{g.fillStyle='rgba(255,255,255,.6)';g.fillRect(-124,100,16,1.8);g.fillRect(-100,124,20,1.8);g.fillStyle='#5aa648';el(-122,122,8,4);el(-90,96,7,3.6);ffl(-120,119,3,'#ff9ac0')});
 g.restore();
 /* fence */[-120,-40,40,120].forEach((x,i)=>V('fh',x,T-8,1,i%3));
 /* the cottage: thatch on three sides, open to us */at(-4,-60,1,()=>{const W2=250,H=96,D=78;g.fillStyle='rgba(40,60,20,.28)';el(0,D+14,W2/2+24,14);two(()=>{nF('#d9a850',-W2/2-24,-H+10,[-W2/2-4,-H-36],[W2/2+4,-H-36],[W2/2+24,-H+10])});on(()=>{const q=SCART.rnd(3);for(let i=0;i<80;i++){const x=(q()-.5)*(W2+20),y=-H-30+q()*32;nL(i%2?'rgba(120,76,24,.35)':'rgba(255,232,160,.6)',1.3,[[x,y,x+1,y+8]])}nL('rgba(140,90,34,.55)',3.4,[[-W2/2-2,-H-33,W2/2+2,-H-33]])});
  shell(W2,H,D,{wall:'#f6e6c8',wall2:'rgba(214,170,110,.18)',low:'#b87c4c',fl:['#b87a46','#d4a068']});hang('win',-26,-62,46,34);hang('cur',-26,-62,46,34,'#8fc46a');hang('pic',100,-68,0,22,18);rug(18,48,46,16,'#8fc46a','#fff4d8');put([['bed',-82,26,'#8fae7a'],['fire',50,7],['plant',104,14],['table',22,50],['chair',-10,48],fn(62,()=>who('kn',{hair:'#e8c04a'},62,62))]);glow(50,-14,64,.32);
  /* door in the front beam */two(()=>{box('#dcb47c',-17,D-1,34,16,0);box('#b8a88c',-22,D+10,44,7,3)})});
 /* garden things, far first */V('line',132,70,.8);V('well',-142,62,.84);
 const veg=(x,y,c)=>at(x,y,1,()=>{two(()=>box('#8f5e36',-31,-10,62,26,4));g.fillStyle='#7a4a2c';g.fillRect(-28,-7,56,20);on(()=>{for(let j=0;j<2;j++)for(let i=0;i<5;i++){g.fillStyle='#3f8f3a';el(-22+i*11,-1+j*10,5.4,4);g.fillStyle='#8fd066';el(-22.6+i*11,-2.4+j*10,3.8,2.8);g.fillStyle=c;el(-20+i*11,-1+j*10,2.2,2.2)}})});
 veg(68,90,'#e0453c');veg(136,92,'#f08a2c');V('table',112,166,.9);V('bench',62,170,.9);for(const[x,y]of[[-34,60],[34,62],[-40,170],[-74,200]])bedG(x,y);
 at(-34,206,1,()=>{two(()=>{box('#8f5e36',-2.4,-30,4.8,31,1);nF('#e0503e',-11,-28,[-11,-44],[0,-50,11,-44],[11,-28]);box('#ffd86a',8,-46,8,3.6,1)})});
 who('ac',{hair:'#8a4232',hs:2},6,146,1);pet('sfox',48,186,-1);V('hen',150,136,.9,0);V('hen',-150,176,.9,1);
 for(const s of[-1,1]){V('fh',s*138,216,.9,s>0?1:2);V('fh',s*70,216,.86,0)}};
window.__ra=(K,l)=>pic(390,420,K,195,398,()=>{houseA();if(l){lock(4,-130,146,82);g.save();nP(-142,-218,[-84,-338],[84,-338],[142,-218]);g.clip();lock(-150,-240,300,110);g.restore();two(()=>{for(const y of[-110,-220])box('#8f5e36',-162,y-1,324,9,2)})}});
window.__rb=K=>pic(350,310,K,175,130,roomB);window.__rc=K=>pic(390,462,K,195,236,gardC);
