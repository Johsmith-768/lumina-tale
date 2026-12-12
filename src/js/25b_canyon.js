/* ===== v0.9.59: Gale Canyon (หุบผาวายุ) Lv56-70, between Ice Castle and Agni Volcano. Earth + wind monsters (one ranged),
   mini-boss, cards, album page. Monsters are appended after every other MT entry so older monster indexes never move. ===== */
function nCragRam(t,ph,s){const run=ph*1.3,bob=Math.abs(Math.sin(run))*1.4,W='#e9e1cf',WD='#c9bea6',ST='#8a8478',SD='#6b665c',MS='#6f9a48';
 const leg=(x,k,c)=>{const l=Math.sin(run+k)*4;cP(x-3.4+l*.3,-15,6.8,14,3);cF(c,x-4,-15,x+4,0);cP(x-4+l*.5,-3.6,8,3.8,1.6);cF('#4a443c',x-4,-4,x+4,0)};
 leg(-13,0,WD);leg(9,Math.PI,WD);g.save();g.translate(0,-bob);
 g.beginPath();g.ellipse(-2,-23,20,12,0,0,7);cF(W,-22,-35,18,-11);
 g.fillStyle='rgba(255,255,255,.55)';for(const[x,y,r]of[[-12,-30,4],[-4,-33,4.6],[5,-31,4],[-16,-22,3.6],[10,-25,3.4]]){g.beginPath();g.arc(x,y,r,0,7);g.fill()}
 // stone saddle armour with moss
 g.beginPath();g.moveTo(-16,-28);g.quadraticCurveTo(-4,-40,10,-29);g.lineTo(8,-21);g.quadraticCurveTo(-4,-27,-15,-20);g.closePath();cF(ST,-16,-40,10,-20);
 g.strokeStyle='rgba(40,36,30,.45)';g.lineWidth=.9;g.beginPath();g.moveTo(-8,-34);g.lineTo(-6,-26);g.moveTo(2,-33);g.lineTo(1,-26);g.stroke();
 g.fillStyle=MS;el(-9,-35,4,1.6);el(3,-35,3.4,1.4);
 g.restore();leg(-7,Math.PI,W);leg(14,0,W);
 g.save();g.translate(18,-31-bob+Math.sin(t/700)*.4);
 g.beginPath();g.ellipse(2,2,8.4,9.4,.25,0,7);cF(W,-6,-8,11,12);g.beginPath();g.ellipse(7,7,5.2,4,.3,0,7);cF('#d9cdb4',2,3,12,11);g.fillStyle='#3a302a';el(10.4,7.4,1,.8);
 nEye(3.6,0,1.5,1.9,'#e0a020',0,t,300);
 // curled stone horn
 g.save();g.translate(-2,-5);g.beginPath();g.moveTo(0,0);g.bezierCurveTo(-12,-10,-16,6,-6,8);g.bezierCurveTo(-1,9,-1,3,-4,2);g.bezierCurveTo(-8,1,-7,-4,0,-3);g.closePath();cF(ST,-16,-10,1,9);
 g.strokeStyle='rgba(40,36,30,.5)';g.lineWidth=.8;for(const a of[-.4,.3,1]){g.beginPath();g.arc(-6,1,5,a,a+.5);g.stroke()}g.restore();
 g.restore()}
function nGaleSprite(t,ph,s){const fl=Math.sin(t/260)*3,Wc='#9fe3d2',Wd='#5fb8b0';g.save();g.translate(0,-30+fl);
 g.globalAlpha=.9;for(let i=0;i<3;i++){g.save();g.rotate(t/(400+i*120)+i*2.1);g.strokeStyle=`rgba(200,255,245,${.55-i*.13})`;g.lineWidth=2.2-i*.5;g.beginPath();g.arc(0,0,17+i*5,0,3.6);g.stroke();g.restore()}g.globalAlpha=1;
 // swirl body
 g.beginPath();g.moveTo(-12,6);g.bezierCurveTo(-16,-10,0,-20,10,-12);g.bezierCurveTo(16,-6,10,6,2,6);g.bezierCurveTo(-4,6,-4,-2,2,-2);g.bezierCurveTo(6,-2,6,2,2,2);g.lineTo(6,14);g.closePath();cF(Wc,-16,-20,16,14);
 g.fillStyle='rgba(255,255,255,.6)';el(-4,-10,5,2.4);
 nEye(-3,-4,1.7,2.2,'#2a7a90',0,t,100);nEye(5,-5,1.5,2,'#2a7a90',0,t,140);
 // orbiting leaf blades (its ranged attack)
 for(let i=0;i<3;i++){const a=t/300+i*2.094,x=Math.cos(a)*22,y=Math.sin(a)*9;g.save();g.translate(x,y);g.rotate(a*2);g.beginPath();g.moveTo(-5,0);g.quadraticCurveTo(0,-4,5,0);g.quadraticCurveTo(0,3,-5,0);cF('#7cc46a',-5,-4,5,3);g.restore()}
 g.restore();g.fillStyle='rgba(0,0,0,.14)';el(0,-1,12,3)}
function nArmadillo(t,ph,s){const run=ph*1.5,bob=Math.abs(Math.sin(run))*1.2,SH='#b07a4a',SD='#8a5a34',SK='#d8b48a';
 const leg=(x,k)=>{const l=Math.sin(run+k)*3;cP(x-3+l*.3,-9,6,8,2.6);cF(SD,x-3,-9,x+3,0);g.fillStyle='#3a2a1e';for(const q of[-2,0,2]){g.beginPath();g.arc(x+l*.4+q,-.6,.9,0,7);g.fill()}};
 leg(-12,0);leg(8,Math.PI);g.save();g.translate(0,-bob);
 g.beginPath();g.moveTo(-24,-8);g.lineTo(-30,-4);g.lineTo(-24,-4);g.closePath();cF(SD,-30,-9,-22,-3);
 g.beginPath();g.ellipse(-2,-16,23,15,0,Math.PI,0);g.lineTo(21,-8);g.lineTo(-25,-8);g.closePath();cF(SH,-25,-31,21,-8);
 g.save();g.beginPath();g.ellipse(-2,-16,23,15,0,Math.PI,0);g.lineTo(21,-8);g.lineTo(-25,-8);g.closePath();g.clip();
 g.strokeStyle='rgba(60,36,20,.55)';g.lineWidth=1.2;for(let i=-3;i<=3;i++){g.beginPath();g.moveTo(-2+i*6.2,-31);g.quadraticCurveTo(-2+i*7.4,-20,-2+i*7.8,-8);g.stroke()}
 g.fillStyle='rgba(255,230,190,.35)';for(let i=-3;i<=3;i++){g.beginPath();g.arc(-2+i*6.6,-24,1.2,0,7);g.fill()}
 g.fillStyle='rgba(255,255,255,.18)';el(-8,-26,10,3);g.restore();
 g.beginPath();g.ellipse(-2,-8,24,3.2,0,0,7);cF(SD,-26,-11,22,-5);
 g.restore();leg(-6,Math.PI);leg(14,0);
 g.save();g.translate(23,-13-bob);g.beginPath();g.moveTo(-4,-6);g.quadraticCurveTo(8,-6,12,2);g.quadraticCurveTo(6,6,-4,5);g.closePath();cF(SK,-4,-7,12,6);
 g.beginPath();g.moveTo(-2,-6);g.lineTo(1,-11);g.lineTo(3,-5);cF(SK,-2,-11,3,-5);g.fillStyle='#3a2420';el(11.4,1.4,1,.8);nEye(3,-1.6,1.3,1.6,null,0,t,220);g.restore()}
function nTempestEagle(t,ph,s){const fl=Math.sin(t/220),B='#4a5a7a',BD='#33405a',BL='#e8ecf4';g.save();g.translate(0,-44+Math.sin(t/400)*3);
 const wing=(dir,k)=>{g.save();g.scale(dir,1);g.rotate(-.25+fl*.35*k);g.beginPath();g.moveTo(0,0);g.quadraticCurveTo(18,-22,46,-18);g.lineTo(40,-10);g.lineTo(46,-6);g.lineTo(36,0);g.lineTo(40,6);g.lineTo(26,4);g.quadraticCurveTo(12,8,0,6);g.closePath();cF(k>0?B:BD,0,-22,46,8);
  g.strokeStyle='rgba(180,230,255,.85)';g.lineWidth=1.4;g.beginPath();g.moveTo(14,-6);g.lineTo(22,-12);g.lineTo(20,-6);g.lineTo(30,-12);g.stroke();g.restore()};
 wing(-1,.6);
 g.beginPath();g.ellipse(0,0,11,15,.15,0,7);cF(B,-11,-15,11,15);g.beginPath();g.ellipse(2,4,6.4,9,.15,0,7);cF(BL,-4,-5,8,13);
 g.beginPath();g.moveTo(-4,12);g.lineTo(-10,26);g.lineTo(-2,22);g.lineTo(0,28);g.lineTo(4,20);g.lineTo(6,13);g.closePath();cF(BD,-10,12,6,28);
 wing(1,1);
 g.save();g.translate(7,-15);g.beginPath();g.arc(0,0,8,0,7);cF(BL,-8,-8,8,8);g.beginPath();g.moveTo(5,-2);g.quadraticCurveTo(14,0,10,6);g.lineTo(6,3);g.closePath();cF('#f2b83a',5,-3,14,6);
 g.beginPath();g.moveTo(-6,-5);g.lineTo(-12,-10);g.lineTo(-4,-8);g.lineTo(-8,-14);g.lineTo(0,-7);cF(B,-12,-14,0,-5);nEye(3,-2,1.6,2,'#ffd23a',0,t,90);g.restore();
 // static sparks
 if(((t/90)|0)%5===0){g.strokeStyle='rgba(200,240,255,.95)';g.lineWidth=1.6;g.beginPath();g.moveTo(-20,-6);g.lineTo(-14,0);g.lineTo(-18,2);g.lineTo(-12,10);g.stroke()}
 g.restore();g.fillStyle='rgba(0,0,0,.12)';el(0,-1,20,4)}
NMOB.cram=nCragRam;NMOB.gsprite=nGaleSprite;NMOB.adillo=nArmadillo;NMOB.teagle=nTempestEagle;
const CY=MT.length;MT.push(...MTJ.canyon);Object.assign(IT,ITJ.canyon);
{const b=MT[CY+2],id=MT.length,card='c_madillo',nm='ราชันตัวนิ่มหินผา';
 MT.push(Object.assign({},b,{cr:10,n:nm,lv:b.lv+5,hp:b.hp*8,atk:Math.round(b.atk*1.5),exp:b.exp*6,jx:b.jx*6,r:Math.round(b.r*1.35),h:Math.round((b.h||40)*1.35),sc:1.35,mini:1,as:1,dr:[[card,.05],['orange',1],...b.dr.filter(e=>IT[e[0]]&&IT[e[0]].k==='eq').map(e=>[e[0],Math.min(.3,e[1]*25)])]}));
 IT[card]={n:(typeof LANG!=='undefined'&&LANG==='en'?nm+' Card':'การ์ด'+nm),k:'card',for:'weapon',ic:'card',c:'#ffb454',r_brute:20,w:1,s:3000,d:`เสียบอาวุธ: ดาเมจกับมอนเผ่า${RCN.brute} +20%`};MINI.canyon={t:id}}
MAPS.canyon={id:'canyon',n:'หุบผาวายุ',ws:2400,theme:'sand',seed:91,decoN:110,bg:'#b47652',mm:'#d7a77b',arrive:{x:200,y:1200},
 bands:[{a:200,b:1700,q:12,t:[[CY,.5],[CY+1,1]]},{a:200,b:1700,q:8,t:[[CY+2,.5],[CY+3,1]]}],
 portals:[{x:80,y:1200,to:'icecastle',ax:2200,ay:620,n:'ปราสาทน้ำแข็ง'},{x:2320,y:1200,to:'volcano',ax:200,ay:620,n:'ภูเขาไฟอัคนี · Lv 70–115'}]};
MAPS.icecastle.portals.push({x:2320,y:620,to:'canyon',ax:200,ay:1200,n:'หุบผาวายุ · Lv 56–70'});
MAPS.volcano.portals.push({x:80,y:620,to:'canyon',ax:2200,ay:1200,n:'หุบผาวายุ · Lv 56–70'});
// map dressing: canyon walls, wind-chime totems, wind streaks, drifting pebbles (drawn on the ground layer)
function cnProps(t){const vw=W/Z/2+200,vh=H/Z/2+200;g.save();
g.strokeStyle='rgba(120,60,30,.28)';g.lineWidth=3;for(let i=0;i<40;i++){const x=(i*613+90)%WS,y=(i*1117+40)%WS;if(Math.abs(x-cam.x)>vw||Math.abs(y-cam.y)>vh)continue;g.beginPath();g.moveTo(x-60,y);g.quadraticCurveTo(x-20,y-8,x+10,y-2);g.quadraticCurveTo(x+40,y+6,x+70,y-4);g.stroke()}
 for(let i=0;i<34;i++){const x=(i*811+260)%(WS-200)+100,y=(i*1291+180)%(WS-200)+100;if(Math.abs(x-cam.x)>vw||Math.abs(y-cam.y)>vh)continue;
  g.save();g.translate(x,y);const w=120+(i%3)*40,h=70+(i%4)*22;
  g.fillStyle='rgba(0,0,0,.14)';el(0,4,w*.55,12);
  g.beginPath();g.moveTo(-w/2,0);g.lineTo(-w/2+10,-h*.55);g.lineTo(-w/2+22,-h*.62);g.lineTo(-w/2+30,-h);g.lineTo(w/2-26,-h);g.lineTo(w/2-16,-h*.7);g.lineTo(w/2-6,-h*.6);g.lineTo(w/2,0);g.closePath();cF('#a86a44',-w/2,-h,w/2,0);
  g.save();g.clip();g.fillStyle='#c98a5a';for(let k=0;k<4;k++)g.fillRect(-w/2,-h+k*h/4,w,h/9);g.fillStyle='rgba(255,230,190,.25)';g.fillRect(-w/2,-h,w,6);g.restore();
  g.fillStyle='#6f9a48';el(-w/2+40,-h,10,3);el(w/2-36,-h,8,2.6);g.restore()}
 // wind-chime totems
 for(let i=0;i<14;i++){const x=(i*977+640)%(WS-300)+150,y=(i*1709+520)%(WS-300)+150;if(Math.abs(x-cam.x)>vw||Math.abs(y-cam.y)>vh)continue;
  g.save();g.translate(x,y);g.fillStyle='rgba(0,0,0,.15)';el(0,2,10,3);cP(-3,-58,6,58,2);cF('#7a5030',-3,-58,3,0);g.beginPath();g.moveTo(-14,-56);g.lineTo(14,-56);g.lineTo(0,-64);g.closePath();cF('#5e3c22',-14,-64,14,-56);
  for(let k=-2;k<=2;k++){const sw=Math.sin(t/300+k)*3;g.strokeStyle='#3a2a1e';g.lineWidth=.8;g.beginPath();g.moveTo(k*5,-56);g.lineTo(k*5+sw,-44+Math.abs(k)*2);g.stroke();cP(k*5+sw-1.4,-44+Math.abs(k)*2,2.8,7,1);cF(['#9fe3d2','#e9e1cf','#ffd27a'][(k+3)%3],k*5+sw-2,-44,k*5+sw+2,-36)}
  g.restore()}
 // wind streaks
 g.strokeStyle='rgba(255,250,235,.55)';g.lineWidth=2;g.lineCap='round';for(let i=0;i<26;i++){const sp=.18,x=((i*397+t*sp)%(WS+400))-200,y=(i*733)%WS;if(Math.abs(x-cam.x)>vw||Math.abs(y-cam.y)>vh)continue;const L=40+(i%4)*18;g.beginPath();g.moveTo(x,y);g.quadraticCurveTo(x+L*.5,y-6,x+L,y-2);g.stroke()}
 // drifting pebbles
 g.fillStyle='#8a6a4a';for(let i=0;i<30;i++){const x=((i*541+t*.09)%WS),y=(i*911)%WS+Math.sin(t/500+i)*6;if(Math.abs(x-cam.x)>vw||Math.abs(y-cam.y)>vh)continue;g.beginPath();g.arc(x,y,1.6+(i%3),0,7);g.fill()}
 g.restore()}
