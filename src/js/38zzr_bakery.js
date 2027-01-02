/* ===== v0.99657 the bread shop beside the storage (owner 1 Jan 2027, picture 1 with a wide window). A man who sells bread works in the window, his daughter stands before the brick oven. The menu: 38zzs.
   The shop is one prop (v_bake); what he does (kneads, leans on the dough, a tray for the oven, wipes his brow) is the window painted four times (v_bwin) and laid over it. He is an NPC without a body of his own (bkd).
   It stands where the Christmas tree was, so the tree and Santa moved to the square of the statue (38zzo). ===== */
/* 0 kneads, 3 leans on it, 1 a tray, 2 wipes his brow; 1 also for his portrait (open eyes) */
let BKP=1,BKHE=0,BKDAD=null;/* BKHE 1 = her board is empty (38zzs lays the bread on it) */
{const{two,on,box,sh,door,thatch}=VLK;
const bun=(x,y,s)=>{g.save();g.translate(x,y);g.scale(s,s);nF('#e09440',-5.4,1,[-6,-6,0,-6.4],[6,-6,5.4,1],[0,3.2,-5.4,1]);on(()=>{nF('#ffcf4a',-4,-3.2,[-2,-7,1,-6],[4.8,-5.4,4,-2],[2.8,.8,1.6,-1.6],[0,2,-1.2,-1.4],[-3.2,.6,-4,-3.2]);g.fillStyle='rgba(255,255,255,.85)';el(-1.4,-4.4,1.1,.7)});g.restore()},
 loaf=(x,y,s)=>{g.save();g.translate(x,y);g.scale(s,s);nF('#c97a34',-9.4,1,[-11,-8,0,-9.6],[11,-8,9.4,1],[0,4,-9.4,1]);on(()=>{nF('#e8a85c',-7.4,-2.4,[-7,-7.6,0,-8],[7,-7.6,7.4,-2.4],[0,-5,-7.4,-2.4]);for(const a of[-4,0,4])nL('#fff0c8',1.2,[[a-1.6,-3,a+1.2,-7.4]]);g.fillStyle='rgba(255,255,255,.5)';el(-3,-6.8,2,.7)});g.restore()},
 pretz=(x,y,s,c)=>{g.save();g.translate(x,y);g.scale(s,s);for(const[w,k]of[[5,'#5a3018'],[2.9,c||'#dd9440']]){g.strokeStyle=k;g.lineWidth=w;g.lineCap='round';g.beginPath();g.moveTo(-5,5);g.bezierCurveTo(4,2,9,-3,5,-7);g.bezierCurveTo(1,-10,0,-5,0,-4);g.bezierCurveTo(0,-5,-1,-10,-5,-7);g.bezierCurveTo(-9,-3,-4,2,5,5);g.stroke()}g.fillStyle='#fff';for(const[a,b]of[[-5,-5],[5,-5],[0,1.6]])el(a,b,.7,.7);g.restore()},
 steam=(x,y)=>on(()=>{for(const q of[-4,3])nL('rgba(255,255,255,.75)',1.5,[[x+q,y,x+q+3,y-4,x+q,y-8],[x+q,y-8,x+q-3,y-12,x+q,y-16]])}),
 awn=(x0,x1,y,h,a,b)=>{const n=Math.round((x1-x0)/14),w=(x1-x0)/n;for(let i=0;i<n;i++){const x=x0+i*w;nF(i%2?b:a,x+2,y,[x+w+(i===n-1?-2:0),y],[x+w,y+h],[x+w,y+h+6,x+w/2,y+h+6],[x,y+h+6,x,y+h])}};
SKN.n_bkg={ir:'#b8741e',p:{b:'#fff6e4',b2:'#b8742a',tr:'#ffc84a',lg:'#8a5a34',bt:'#7a4a2c',sl:'#fff6e4'},back(t){const s=nSw(t);nF('#d8902e',-6.6,-20,[-12,-14,-12+s,-6],[0,-2,12+s,-6],[12,-14,6.6,-20])},
 torso(t){const s=nSw(t);nSkirt('#e8a23a',11.6,s,'#fff2cc');nBody('#fff6e4',7.2,-18);for(const k of[-1,1])nF('#e8a23a',k*7.4,-32.2,[k*4.4,-32.8],[k*3.2,-25,k*4,-18],[k*7.4,-18],[k*7.8,-26,k*7.4,-32.2]);
  /* apron with a honeycomb pocket */nF('#ffffff',-4.6,-28.4,[0,-27,4.6,-28.4],[5.4,-19],[8.4+s,-7.4],[0,-4.6,-8.4+s,-7.4],[-5.4,-19]);for(const[x,y]of[[-1.7,-13],[1.7,-13],[0,-10.1]]){g.beginPath();for(let i=0;i<6;i++)g.lineTo(x+Math.cos(i*1.0472+.5236)*1.8,y+Math.sin(i*1.0472+.5236)*1.8);g.closePath();cF('#ffd052',x-2,y-2,x+2,y+2)}
  nBelt('#c8742a',7.6,-19.6);nF('#ffd052',-3.4,-33.4,[0,-31.4,3.4,-33.4],[2.6,-29.4],[0,-27.8,-2.6,-29.4]);nArm('#fff6e4','#e8a23a',1)},
 head(t){nF('#fff8ea',-12.6,-46.4,[-14.6,-60.6,1,-61.4],[14.6,-61,13.6,-47.6],[8,-55,0,-54.8],[-8,-54.6,-12.6,-46.4]);nL('#ffc84a',.9,[[-11.4,-50,-6,-57,1,-56.8],[1,-56.8,8.6,-57,12.6,-51]]);nF('#fff8ea',-12.4,-47,[-19,-50,-19,-44.4],[-15,-43.6,-12.4,-47]);nF('#fff8ea',-12.6,-46.6,[-17.6,-42,-14.6,-38],[-12,-41,-12.6,-46.6]);
  for(let i=0;i<4;i++)nF('#e8b04a',-9.6-i*.3,-35+i*4.6,[-13.4-i*.2,-33+i*4.6,-10-i*.2,-29.4+i*4.6],[-6.4,-32+i*4.6,-9.6-i*.3,-35+i*4.6]);nC('#e07a4a',-10.6,-16.4,1.7);nF('#e8b04a',-12.2,-15.6,[-12.6,-11,-10.6,-9.6],[-8.6,-11,-9.2,-15.6]);
  g.fillStyle='rgba(255,255,255,.95)';el(8.6,-35.6,1.1,.6);nP(.8,-34.6,[2.6,-33.4,4.6,-34.6],[2.7,-31.4,.8,-34.6]);g.fillStyle='#c0505a';g.fill();g.fillStyle='rgba(240,120,110,.35)';el(-4.2,-37.2,2,1.1);
  /* a board of honey buns */g.save();g.translate(7,-22);nF('#a8703e',-9,0,[12,-3],[13,0],[-8,3.4]);if(!BKHE)for(const[x,y]of[[-4.4,-1],[2,-2],[8.2,-3],[5,-7]])bun(x,y,.7);g.restore()}};
SKN.n_bkd={ir:'#6a4a2a',p:{b:'#f6ead2',b2:'#7a5236',tr:'#e8c05a',lg:'#6a5240',bt:'#4a3226',sl:'#f6ead2'},back(){},
 torso(t){nF('#6a5240',-8.8,-14,[-9.4,-5.6],[-1,-6],[0,-11],[1,-6],[9.4,-5.6],[8.8,-14]);nBody('#f0dfc0',11.4,-13);nF('#fffaf0',-6.4,-29,[0,-27.4,6.4,-29],[8.4,-20],[8.8,-7.4],[0,-5,-8.8,-7.4],[-8.4,-20]);nL('#d8c6a4',1,[[-5.6,-29,-7.6,-33],[5.6,-29,7.6,-33]]);nF('#efe0c0',-4,-18,[4,-18],[4,-12.4],[0,-11,-4,-12.4]);nF('#c8563e',-5.4,-33.6,[0,-30.6,5.4,-33.6],[4.6,-29.4],[0,-27.4,-4.6,-29.4]);nArm('#f0dfc0',0,1)},
 head(t){inEyes('#6a4a2a');if(BKP!==1){g.fillStyle='#ffdcc2';for(const x of[-1.2,5.6]){g.beginPath();g.ellipse(x,-40.8,3.4,3.6,0,0,7);g.fill()}for(const x of[-1.2,5.6])nL('#3a2430',1.3,[[x-2.3,-39.6,x,-42.8,x+2.3,-39.6]])}
  nL('#7a4a2c',2.3,[[-4.2,-44.8,-1.2,-46.8,1.4,-45],[3.4,-45,6,-46.8,8.8,-44.8]]);g.fillStyle='rgba(240,110,100,.4)';el(-4.4,-36.6,2.2,1.4);el(8.6,-36.8,1.8,1.3);g.fillStyle='rgba(120,80,56,.28)';g.beginPath();g.ellipse(2.4,-32.6,7.4,3.9,0,0,7);g.fill();nP(.2,-33.4,[2.6,-32.4,5,-33.4],[2.8,-29.4,.2,-33.4]);g.fillStyle='#a8434a';g.fill();nF('#8a5634',2.5,-37.2,[-.6,-38.6,-3.4,-36],[-5,-34,-4.4,-32.4],[-1.4,-33.6,2.5,-34.6],[6.4,-33.6,9.4,-32.4],[10,-34,8.4,-36],[5.6,-38.6,2.5,-37.2]);
  nL('rgba(140,90,60,.4)',.6,[[-4,-31.6,2.4,-28.8,8,-31.8]]);g.fillStyle='rgba(255,255,255,.95)';el(-5.4,-38.2,1.5,.8);
  nF('#ffffff',-12.6,-52,[-20,-64,-8,-67],[0,-75,9,-68],[21,-66,14.4,-52],[1,-49,-12.6,-52]);on(()=>{nL('rgba(120,130,170,.35)',1,[[-6,-64,-5,-55],[1.4,-68,1.4,-55],[8,-65,7.4,-55]])});nF('#ffe3b0',-12.8,-54,[1,-50.4,14.6,-54],[14.2,-48.6],[1,-45.4,-12.4,-48.6])}};
/* short hair of a man, grey at the temples */
{const C0=cHair;cHair=function(o,b){if(o.skn!=='n_bkd'){C0(o,b);return}const h='#8a5634';if(b){nF(h,-12,-40.4,[-13.6,-50,-8,-55],[0,-58,8,-55],[13,-50,11.4,-40.4],[0,-37,-12,-40.4]);return}for(const k of[-1,1])nF(h,k*11.9+.3,-49,[k*12.9+.3,-43,k*11.4+.3,-39],[k*9.2+.3,-41,k*8.6+.3,-47.6]);nL('#d8d0cc',1,[[-11.4,-45.6,-11,-41.4],[12,-45.6,11.6,-41.4]])}}
const dough=(x,y,w,h)=>{nF('#f6e6c6',x-w,y,[x-w*1.02,y-h,x,y-h*1.1],[x+w*1.02,y-h,x+w,y],[x,y+2,x-w,y]);on(()=>{g.fillStyle='rgba(255,255,255,.7)';el(x-w*.3,y-h*.72,w*.28,h*.13)})},
 sleeve=(a,b,c,d,e,f)=>{for(const[w,k]of[[6.6,'#7a5a48'],[4.6,'#ffd6b8']]){g.strokeStyle=k;g.lineWidth=w;g.lineCap=g.lineJoin='round';g.beginPath();g.moveTo(a,b);g.quadraticCurveTo(c,d,e,f);g.stroke()}const m=(a+2*c+(a+c)/2)/3.5,n=(b+2*d+(b+d)/2)/3.5;nC('#f0dfc0',(a*1.3+c*.7)/2,(b*1.3+d*.7)/2,4.3);nC('#ffdcc2',e,f,3)};
/* he stands at the window; 0,0 = the middle of the counter */
const dad=()=>{const s=.84,O={f:1,wk:0,mv:false,sit:false,hair:'#a86a3a',hs:0,skn:'n_bkd',wt:'none',atkA:-1e9,x:0},ns=NOSH;NOSH=1;g.save();g.translate(0,BKP===3?18.6:17);g.scale(s,s);try{drawChar0('kn',O,900)}finally{NOSH=ns}
 g.restore();
 if(BKP===3){/* leans on it */dough(3,0,15.4,6);sleeve(-6.6,-8,-10.6,-3,-4.4,-3.8);sleeve(9.4,-8,14,-3,9.4,-3.8)}
 else if(BKP===0){dough(3,0,13,8.4);sleeve(-6.6,-9,-10,-4,-3.6,-6.4);sleeve(9.4,-9,13.4,-4,8.4,-6.4)}
 else if(BKP===1){sleeve(-6.6,-9,-10,-3,-7,-3);sleeve(9.4,-9,15,-4,13.4,-3);nF('#a8703e',-12,-4.6,[18,-4.6],[18,-1.6],[-12,-1.6]);for(let i=0;i<3;i++)loaf(-5.6+i*9,-5.4,.52)}
 else{dough(5,0,12,8);sleeve(-6.6,-9,-10,-4,-3,-5.6);sleeve(9.4,-10,17,-14,10.6,-23.6);for(const[x,y]of[[16.6,-27],[19,-22]])nF('#9ad8ff',x,y-2.4,[x+1.7,y,x,y+1.1],[x-1.7,y,x,y-2.4])}};
BKDAD=dad;
const shopD=()=>{sh(112,13,2);two(()=>{
  /* oven */box('#9c6a58',66,-126,17,62,1);box('#b88470',63,-130,23,8,1);nF('#b8705a',40,3,[40,-34],[42,-64,74,-66],[106,-64,108,-34],[108,3]);on(()=>{g.strokeStyle='rgba(80,36,30,.4)';g.lineWidth=1.1;for(let y=-50,r=0;y<0;y+=9,r++)for(let x=(r%2?44:50);x<102;x+=13)if(y>-44||Math.abs(x+5-74)<22)g.strokeRect(x,y,12,8)});
  nF('#e4cdb4',54,-4,[54,-24],[55,-40,74,-41],[93,-40,94,-24],[94,-4]);nF('#3a1e1e',59,-4,[59,-23],[60,-34,74,-35],[88,-34,89,-23],[89,-4]);on(()=>{nF('#ff8a2a',62,-4,[64,-16],[68,-11],[73,-24],[78,-12],[83,-18],[86,-4]);nF('#ffe07a',67,-4,[70,-10],[74,-15],[78,-9],[81,-4])});loaf(74,-4,.7);box('#c8a890',48,-4,52,6,1);
  /* house */box('#f8e8c6',-78,-72,120,75,3);on(()=>{g.fillStyle='rgba(150,112,76,.25)';g.fillRect(-78,-9,120,12)});nL('#93623a',3.6,[[-76,-72,-76,2],[40,-72,40,2],[-4,-72,-4,2]])});
 /* the room behind the window, lit by the fire */
 const win0=()=>{g.beginPath();g.rect(-69,-66,58,48)};two(()=>box('#7a4a2e',-72,-69,64,53,2));g.save();win0();g.fillStyle='#6a3e30';g.fill();win0();g.clip();{const q=g.createRadialGradient(-14,-34,4,-22,-36,58);q.addColorStop(0,'rgba(255,190,90,.95)');q.addColorStop(.5,'rgba(230,140,70,.55)');q.addColorStop(1,'rgba(110,60,44,0)');g.fillStyle=q;g.fillRect(-72,-70,66,54)}
 two(()=>{box('#a8703e',-70,-44,16,3,0);box('#a8703e',-70,-57,16,3,0);box('#a8703e',-25,-50,16,3,0);loaf(-63,-46,.5);bun(-64,-59,.6);bun(-57.6,-59,.6);bun(-20,-52,.62);bun(-13.4,-52,.62)});
 g.translate(-41,-19);dad();g.restore();
 two(()=>{/* counter, what is ready, pretzels, awning, roof, door, sign, flour */box('#c08a50',-76,-20,72,6,2);loaf(-67,-22,.62);bun(-12,-22,.72);box('#a0683e',-70,-12,60,8,1);on(()=>{g.strokeStyle='rgba(70,34,20,.35)';for(const x of[-50,-30]){g.beginPath();g.moveTo(x,-12);g.lineTo(x,-4);g.stroke()}});
  awn(-77,-3,-73,7,'#fff6e0','#e8a23a');g.save();g.translate(-18,0);thatch(78,-124,-68,'#e0b054');g.restore();door(18,2,25,40);
  nL('#7a4e2c',3,[[-80,-80,-106,-80]]);nL('#7a4e2c',1.2,[[-87,-80,-87,-73],[-101,-80,-101,-73]]);g.beginPath();g.arc(-94,-61,12.5,0,7);cF('#fff3d6',-107,-74,-81,-48);pretz(-94,-61,1.05)});
 for(let i=0;i<2;i++)for(let k=0;k<14;k++){const x=[-72,-10][i]+(k%7)*1.4-4;on(()=>{g.fillStyle=['#ffb84a','#fff','#ff9ac0'][k%3];el(x+k%2,-3-(k%3)*1.6,1.9,1.7)})}steam(74,-70)};
const BKS=.86,bkAt=f=>{const s=1.3*BKS;g.save();g.scale(s,s);const M=g.getTransform();try{f(M)}finally{BKP=1;g.restore()}};
arenaKit.v_bake=()=>bkAt(()=>{BKP=0;shopD()});
arenaKit.v_bwin=v=>bkAt(()=>{BKP=v;g.beginPath();g.rect(-70,-63,60,48);g.clip();shopD()})}
const BKX=347,BKY=168,BKD={n:'คนอบขนมปัง',k:'bkd',x:1600+BKX-35,y:1600+BKY-7,c:'kn',hair:'#8a5634',hs:0,wt:'none',skn:'n_bkd'},BKG={n:'คนขายขนม',k:'bkg',x:1600+BKX+36,y:1600+BKY+18,c:'mc',hair:'#e8b04a',hs:11,wt:'none',skn:'n_bkg'};
NPC.push(BKD,BKG);TMI.bkd='🍞';
NPCL.bkd=['ขนมปังร้อนๆ เพิ่งออกจากเตา!','นวดอีกสิบทีก็ได้ที่แล้ว','กลิ่นนี้แหละ ปลุกคนทั้งหมู่บ้าน'];NPCL.bkg=['อบเสร็จพอดีเลยค่ะ','ไส้น้ำผึ้งนะคะ ระวังร้อน','ชิ้นนี้… ขอตรวจสอบคุณภาพก่อนค่ะ'];
{const V0=vlProps;vlProps=function(){V0();TP.push({k:'v_bake',x:1600+BKX,y:1600+BKY,fd:[86,108],lv:'bake',/* soft light only, no lit square: his face is in the window */lit:[64,-16,86],lit2:[-35,-32,78]})}}
/* what he does now: half a minute, then from the beginning */
const bkPose=t=>{const q=t/1000%30;return q<13||q>=17&&q<24?(q%1.3<.75?0:3):q<17?2:1};
{const L0=vlLive;vlLive=function(p,a){if(p.lv!=='bake'){L0(p,a);return}const t=now(),v=bkPose(t),k=1/1.3;if(v&&a>.95){const e=tpSprite({k:'v_bwin',v});g.drawImage(e.c,p.x+e.x*k,p.y+e.y*k,e.w*k,e.h*k)}if(GFX<1)return;
 g.globalCompositeOperation='lighter';g.globalAlpha=a*(.3+.1*Math.sin(t/130)+.06*Math.sin(t/47));g.drawImage(xmGlow('rgba(255,170,80,.9)'),p.x+34,p.y-44,60,60);g.globalCompositeOperation='source-over';
 for(let i=0;i<3;i++){const u=(t/4200+i/3)%1;g.globalAlpha=a*(1-u)*.5*Math.min(1,u*6);g.fillStyle='#fff';el(p.x+64+Math.sin(u*4+i)*3+u*12,p.y-113-u*40,4+u*7,3.4+u*5)}g.globalAlpha=1}}
/* he is part of the picture of the window */
{const D0=drawNpcBody;drawNpcBody=function(n,t){if(n.k!=='bkd')D0(n,t)}}
const BKQ={bkd:['"กินอะไรมาหรือยัง ถ้ายัง รอก้อนนี้ออกจากเตาก่อน"','"แป้งมันรู้นะว่าเราใจร้อน ต้องค่อยๆ นวด มันถึงจะยอมฟู"','"ลูกข้าบอกว่าตรวจสอบคุณภาพ ถาดหนึ่งก็เลยหายไปสองชิ้นทุกที"','"ข้าตื่นก่อนไก่ทุกวัน ไก่ในหมู่บ้านนี้ถึงได้ขี้เกียจขันไงล่ะ"','"ลูกข้าช่วยร้านมาตั้งนาน หน้าไม่เปลี่ยนเลย ข้าคงตาไม่ดีแล้ว"'],
 bkg:['"ขนมปังไส้น้ำผึ้งค่ะ อบใหม่ทุกเช้า"','"พ่อบอกว่าหนูกินเก่งกว่าขายค่ะ… ก็จริงค่ะ"','"เตาต้องฟังเสียงนะคะ ถ้าไฟเงียบไป แปลว่าขนมปังกำลังจะไหม้"','"คนที่ได้กินของอร่อยจะทำหน้าเหมือนกันหมดเลยค่ะ หนูชอบดู"']};
function bakeUI(n,i){const L=BKQ[n.k];i=((i|0)%L.length+L.length)%L.length;winShow({n,s:'ร้านขนมปังของพ่อลูก',b:L[i],h:brtBox()+`<div class="tlb"><b>🍞 ขนมปังอบใหม่ทุกเช้า</b><span>${brdFree()?'วันนี้ยังมีขนมฟรีรออยู่ 1 ชิ้น':'วันนี้รับขนมฟรีไปแล้ว'}</span></div>`,f:`<div class="kgo2"><button class="kgo w" data-bkq="${i+1}">💬 คุยต่อ</button><button class="kgo" data-brd="1">🍞 ดูเมนูขนม</button></div>`},'inn');$('#dlg').classList.remove('fixh');if(DLS){DLS.h=0;DLS.pin=0}dlgReset();dlgFit()}
$('#dB').addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('[data-bkq]');if(b&&me&&dlgNpc&&BKQ[dlgNpc.k])bakeUI(dlgNpc,+b.dataset.bkq)});
/* the two of them; in the morning of the village clock he also calls the girl of the storage next door */
const BKSW=[['ลูก ถาดนี้หายไปสองชิ้นนะ','หนูตรวจสอบคุณภาพค่ะพ่อ'],['ไฟแรงไปหรือเปล่าลูก','กำลังดีค่ะพ่อ เหลืองเหมือนน้ำผึ้งเลย'],['พักบ้างก็ได้นะลูก','พ่อก็พักสิคะ แป้งไม่หนีไปไหนหรอก']];let BKSN=0,BKSI=0,BKSM=0;
function bkTalk(){if(!me||!MAP||MAP.id!=='field'||me.dead||document.hidden)return;const t=now();if(t<BKSN||t-mapT0<6000||dist(me.x,me.y,BKD.x,BKD.y)>380)return;const m=typeof window.__inM==='number'?window.__inM:(Date.now()/60000)%20,S=NPC.find(n=>n.k==='stor'),am=m<4&&S&&t>BKSM,b=am?S:BKG;if(BKD._b||b._b){BKSN=t+1500;return}
 const L=am?['กินอะไรมาหรือยัง หนู','ยังเลยค่ะ!']:BKSW[BKSI++%BKSW.length];if(am)BKSM=t+240000;BKSN=t+28000+R()*20000;NPCB=t;BKD._b=L[0];BKD._bt=t;setTimeout(()=>{b._b=L[1];b._bt=now();NPCB=now()},2500);if(am)setTimeout(()=>{BKD._b='งั้นรับไปก้อนหนึ่ง ยังร้อนอยู่เลย';BKD._bt=now()},5600)}
setInterval(bkTalk,1000);
