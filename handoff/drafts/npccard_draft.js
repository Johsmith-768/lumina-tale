/* ===== draft: NPC friendship cards (owner 23 ธ.ค.: ออกแบบการ์ด npc ต่างๆ พร้อมคุณสมบัติ). s = stats (existing keys), p = kindness perk (needs new code) ===== */
const NCD={
 heal:{t:'หัวใจแห่งเมือง',c:'#e8708e',c2:'#ffe3ea',m:'heart',q:'อย่าฝืนตัวเองนะลูก',s:['VIT +3','ฮีลแรงขึ้น 8%'],p:'หมดสติแล้วฟื้นด้วย HP เต็ม'},
 shop:{t:'กลิ่นสมุนไพรยามเช้า',c:'#3fa86a',c2:'#e2f8e4',m:'potion',q:'ซื้อยาติดตัวก่อนออกล่านะ',s:['MaxHP +300','AGI +2'],p:'ซื้อยาที่ร้านถูกลง 10%'},
 refine:{t:'ค้อนที่ไม่เคยยอมแพ้',c:'#d8702a',c2:'#ffe8cf',m:'anvil',q:'+10 ไม่ได้มาง่าย ๆ นะ',s:['ATK +3%','DEF +3'],p:'ค่าตีบวกลดลง 10%'},
 job:{t:'ผู้เห็นศักยภาพ',c:'#6a5ad0',c2:'#e9e5ff',m:'book',q:'ฝึกฝนทุกวันนะ',s:['MATK +3%','INT +2'],p:'Job EXP +5%'},
 eqshop:{t:'พ่อค้าตาแหลม',c:'#3a72c8',c2:'#e0ecff',m:'shield',q:'เกราะดีช่วยชีวิตได้นะ',s:['ATK +15','STR +2'],p:'ขายของให้ร้านได้ราคาเพิ่ม 5%'},
 quest:{t:'แผนที่ไม่มีวันหมด',c:'#c08a28',c2:'#fff1cf',m:'map',q:'วันนี้ล่าอะไรดี?',s:['HIT +8','DEX +2'],p:'EXP จากเควสต์รายวัน +10%'},
 stor:{t:'แสงดาวประจำใจ',c:'#5a9ae8',c2:'#e3f1ff',m:'stars',q:'ฝากของไว้กับลูมิได้นะคะ',s:['ทุกค่าสถานะ +2','เดินเร็วขึ้น 3%'],p:'เปิดคลังได้ทุกที่ วันละ 3 ครั้ง',r:1},
 guild:{t:'ธงที่รวมทุกคน',c:'#3f5aa0',c2:'#e2e9fb',m:'flag',q:'ตั้งกิลด์กับเพื่อนสิ!',s:['MaxHP +4%','MDEF +4'],p:'อยู่ในปาร์ตี้ EXP +3%'},
 hair:{t:'กรรไกรสีชมพู',c:'#e070b0',c2:'#ffe6f4',m:'scissor',q:'วันนี้ผมสวยนะ',s:['LUK +3','FLEE +6'],p:'เปลี่ยนทรงผมฟรีวันละครั้ง'},
 tower:{t:'ผู้นับทุกชั้น',c:'#7a4ab0',c2:'#efe4fc',m:'tower',q:'หอคอยรอผู้กล้าอยู่',s:['MaxSP +80','ร่ายเร็วขึ้น 4%'],p:'เหรียญหอคอยที่ได้ +10%'},
 craft:{t:'เฟืองในหัวไม่เคยหยุด',c:'#a8683a',c2:'#fbeadb',m:'gear',q:'เอาวัตถุดิบมาประดิษฐ์ของสิ',s:['DEX +2','CRIT +4'],p:'คราฟต์แล้วมีโอกาส 10% คืนวัสดุ 1 ชิ้น'},
 arena:{t:'เสียงระฆังเริ่มศึก',c:'#c83a3a',c2:'#ffe3df',m:'swords',q:'มาลองฝีมือกับผู้เล่นอื่นสิ',s:['ATK +2%','ต้านมึน 15%'],p:'ปลดล็อกท่าฉลองชัยหลังชนะ'},
 cpq:{t:'เทียนเล่มสุดท้าย',c:'#8a7a4a',c2:'#f6f0dc',m:'candle',q:'แสงเล็ก ๆ ก็ยังเป็นแสง',s:['MDEF +8','ดาเมจใส่อันเดด +10%'],p:'ในมหาวิหาร รับดาเมจลดลง 8%'},
 fq:{t:'เพื่อนของเครื่องจักร',c:'#56788a',c2:'#e2eef4',m:'gear',q:'เครื่องเก่ายังมีหัวใจนะ',s:['DEF +5','VIT +2'],p:'ชิ้นส่วนจักรกลดรอปเพิ่ม 15%'},
 mwq:{t:'นิทานใต้หมวกเห็ด',c:'#2f9c92',c2:'#dcf8f2',m:'shroom',q:'เดินเบา ๆ เห็ดกำลังหลับ',s:['MaxSP +100','ต้านพิษ 30%'],p:'วัสดุในป่าเห็ดดรอปเพิ่ม 15%'},
 santa:{t:'ของขวัญจากฟ้าหนาว',c:'#c8303a',c2:'#fff0ee',m:'snow',q:'ปีนี้เป็นเด็กดีไหม โฮ่ โฮ่',s:['LUK +3','EXP +3%'],p:'เปิดกล่องของขวัญวันละ 1 กล่อง',r:2}};
const NCN={cpq:{n:'บาทหลวงเฝ้าวิหาร',c:'pr',hair:'#d9d9e8'},fq:{n:'ลุงเกียร์',c:'mc',hair:'#cfcfcf'},mwq:{n:'ยายเห็ดหอม',c:'mg',hair:'#e8e0f0'}};
const ncS=(w,c)=>{g.lineWidth=w;g.lineCap=g.lineJoin='round';g.strokeStyle=c;g.stroke()},ncP=(p,z)=>{g.beginPath();p.forEach((a,i)=>i?(a.length>4?g.bezierCurveTo(...a):a.length>2?g.quadraticCurveTo(...a):g.lineTo(...a)):g.moveTo(...a));if(z!==0)g.closePath()};
/* one motif, about 100 px, centre 0,0 */
function ncM(m,c){const F=(k)=>{g.fillStyle=k;g.fill()};switch(m){
 case'heart':ncP([[0,38],[-58,2,-40,-46,0,-18],[40,-46,58,2,0,38]]);F(c);g.fillStyle='#fff';g.fillRect(-5,-20,10,34);g.fillRect(-17,-8,34,10);break;
 case'potion':ncP([[-12,-44],[12,-44],[12,-16],[40,6,34,40,14,42],[-14,42],[-34,40,-40,6,-12,-16]]);F('#fff');ncS(5,c);ncP([[-28,12],[-10,4,8,20,28,10],[34,34,20,40,12,40],[-12,40],[-24,38,-30,28,-28,12]]);F(c);g.fillStyle='#fff';g.beginPath();g.arc(-6,26,4,0,7);g.arc(9,20,3,0,7);g.fill();ncP([[-15,-52],[15,-52],[15,-42],[-15,-42]]);F('#b07a4a');break;
 case'anvil':ncP([[-50,-6],[-28,-14],[40,-14],[40,4],[14,10],[14,24],[30,36],[-26,36],[-12,24],[-12,10],[-36,8,-50,-6]]);F(c);g.save();g.translate(8,-32);g.rotate(-.5);g.fillStyle='#8a5a34';g.fillRect(-3,-6,7,50*-1);g.fillStyle=c;g.fillRect(-19,-16,38,20);g.restore();for(let i=0;i<5;i++){const a=-2.6+i*.5;g.beginPath();g.moveTo(-14+Math.cos(a)*14,-20+Math.sin(a)*14);g.lineTo(-14+Math.cos(a)*26,-20+Math.sin(a)*26);ncS(4,'#ffc84a')}break;
 case'book':ncP([[0,-22],[-18,-36,-48,-32],[-48,28],[-18,24,0,38],[18,24,48,28],[48,-32],[18,-36,0,-22]]);F('#fff');ncS(5,c);ncP([[0,-22],[0,38]],0);ncS(4,c);for(const s of[-1,1])for(let i=0;i<3;i++){ncP([[s*10,-10+i*13],[s*38,-17+i*13]],0);ncS(3,c)}break;
 case'shield':ncP([[0,-46],[20,-34,40,-34],[42,14,0,46],[-42,14,-40,-34],[-20,-34,0,-46]]);F(c);ncS(5,'#fff');ncP([[0,-30],[0,30]],0);ncS(6,'#fff');ncP([[-26,-8],[26,-8]],0);ncS(6,'#fff');break;
 case'map':ncP([[-46,-30],[-16,-38],[16,-28],[46,-38],[46,28],[16,38],[-16,28],[-46,36]]);F('#fff7e0');ncS(5,c);ncP([[-16,-38],[-16,28]],0);ncS(2.5,c);ncP([[16,-28],[16,38]],0);ncS(2.5,c);g.setLineDash([7,7]);ncP([[-34,18],[-20,-14,4,6],[18,18,30,-14]],0);ncS(4,'#d8503a');g.setLineDash([]);break;
 case'stars':for(const[x,y,r]of[[0,-4,38],[36,-34,14],[-38,26,12]]){g.beginPath();for(let i=0;i<10;i++){const a=-1.571+i*.6283,q=i%2?r*.44:r;g.lineTo(x+Math.cos(a)*q,y+Math.sin(a)*q)}g.closePath();F('#ffe07a');ncS(4,c)}break;
 case'flag':ncP([[-30,-48],[-30,48]],0);ncS(7,'#8a6a44');ncP([[-26,-44],[10,-54,14,-36],[24,-26,46,-36],[34,-12,46,10],[20,20,10,8],[-6,-2,-26,6]]);F(c);g.fillStyle='#fff';g.beginPath();for(let i=0;i<10;i++){const a=-1.571+i*.6283,q=i%2?6:14;g.lineTo(8+Math.cos(a)*q,-16+Math.sin(a)*q)}g.fill();break;
 case'scissor':for(const s of[-1,1]){ncP([[s*-16,-48],[s*10,18]],0);ncS(9,'#b8c4d4');g.beginPath();g.arc(s*18,32,13,0,7);ncS(7,c)}g.fillStyle='#fff';g.beginPath();g.arc(0,-6,4,0,7);g.fill();break;
 case'tower':ncP([[-24,46],[-18,-18],[-26,-18],[-26,-36],[-13,-36],[-13,-28],[-6,-28],[-6,-36],[6,-36],[6,-28],[13,-28],[13,-36],[26,-36],[26,-18],[18,-18],[24,46]]);F(c);g.fillStyle='#ffe07a';for(const y of[-8,14]){g.beginPath();g.arc(0,y,6,Math.PI,0);g.rect(-6,y,12,10);g.fill()}break;
 case'gear':for(const[x,y,r,k]of[[-8,6,34,c],[32,-28,20,'#e0a84a']]){g.beginPath();for(let i=0;i<32;i++){const a=i*.19635,q=(i%4<2)?r:r*.78;g.lineTo(x+Math.cos(a)*q,y+Math.sin(a)*q)}g.closePath();F(k);g.beginPath();g.arc(x,y,r*.36,0,7);F('#fff')}break;
 case'swords':for(const s of[-1,1]){g.save();g.scale(s,1);g.rotate(.72);ncP([[-5,20],[-5,-44],[0,-54],[5,-44],[5,20]]);F('#dfe8f4');ncS(3,c);g.fillStyle='#e0a83a';g.fillRect(-16,18,32,7);g.fillStyle=c;g.fillRect(-4,25,8,20);g.restore()}break;
 case'candle':for(const[x,h]of[[-24,34],[0,54],[24,26]]){g.fillStyle='#fff';g.fillRect(x-8,40-h,16,h);g.strokeStyle=c;g.lineWidth=3.5;g.strokeRect(x-8,40-h,16,h);ncP([[x,14-h],[x+11,28-h,x,34-h],[x-11,28-h,x,14-h]]);F('#ffb43a')}break;
 case'shroom':for(const[x,y,k]of[[-4,0,1],[32,22,.5]]){g.save();g.translate(x,y);g.scale(k,k);ncP([[-11,4],[-15,44],[15,44],[11,4]]);F('#fff6e6');ncS(4,c);ncP([[-44,8],[-40,-44,0,-44],[40,-44,44,8],[0,20,-44,8]]);F(c);g.fillStyle='#d8fff4';for(const[a,b,r]of[[-20,-14,7],[4,-26,8],[23,-8,5]]){g.beginPath();g.arc(a,b,r,0,7);g.fill()}g.restore()}break;
 case'snow':g.fillStyle=c;g.fillRect(-34,-12,68,52);g.fillRect(-40,-24,80,18);g.fillStyle='#ffe07a';g.fillRect(-7,-24,14,64);for(const s of[-1,1]){ncP([[0,-24],[s*10,-52,s*34,-46],[s*34,-28,0,-24]]);F('#ffe07a')}break}}
function ncCard(x,k,X,Y,S){const og=g,D=NCD[k],N=NPCS.find(n=>n.k===k)||NCN[k],W=500,H=760,sp=D.r;g=x;x.save();x.translate(X,Y);x.scale(S,S);const fo=(w,z)=>`${w} ${z}px Mitr`,rr=(a,b,w,h,r)=>{x.beginPath();x.roundRect(a,b,w,h,r)};
 try{x.save();x.shadowColor='rgba(20,20,60,.4)';x.shadowBlur=22;x.shadowOffsetY=8;rr(0,0,W,H,34);let q=x.createLinearGradient(0,0,W,H);(sp===1?['#8ad8ff','#fff6c8','#ffb8e0','#b8c8ff']:['#fff0b8','#d8a43a','#fff6d8','#b87f22']).forEach((c,i)=>q.addColorStop(i/3,c));x.fillStyle=q;x.fill();x.restore();
 rr(12,12,W-24,H-24,25);x.fillStyle=D.c;x.fill();rr(18,18,W-36,H-36,21);q=x.createLinearGradient(0,18,0,H);q.addColorStop(0,'#fff');q.addColorStop(1,D.c2);x.fillStyle=q;x.fill();
 // art window
 x.save();rr(32,84,W-64,372,20);x.clip();q=x.createLinearGradient(0,84,0,456);q.addColorStop(0,D.c);q.addColorStop(.55,D.c2);q.addColorStop(1,'#fff');x.fillStyle=q;x.fillRect(32,84,W-64,372);
 x.save();x.translate(250,262);x.globalAlpha=.3;for(let i=0;i<18;i++){x.rotate(Math.PI/9);x.beginPath();x.moveTo(0,0);x.lineTo(-22,-330);x.lineTo(22,-330);x.closePath();x.fillStyle='#fff';if(i%1===0)x.fill()}x.restore();
 q=x.createRadialGradient(250,262,20,250,262,210);q.addColorStop(0,'rgba(255,255,255,.95)');q.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=q;x.fillRect(32,84,W-64,372);
 for(const[a,b,s,r,o]of[[92,160,1,-.2,1],[410,168,1,.2,1],[72,318,.45,.3,.5],[432,330,.45,-.3,.5]]){x.save();x.translate(a,b);x.rotate(r);x.scale(s,s);x.globalAlpha=o;ncM(D.m,D.c);x.restore()}
 x.fillStyle='rgba(255,255,255,.85)';x.beginPath();x.ellipse(250,452,280,40,0,0,7);x.fill();x.fillStyle=D.c;x.globalAlpha=.25;x.beginPath();x.ellipse(250,430,86,14,0,0,7);x.fill();x.globalAlpha=1;
 for(let i=0;i<16;i++){const a=52+(i*97)%396,b=100+(i*61)%300,r=1.6+i%3;x.fillStyle='rgba(255,255,255,.95)';x.fillRect(a-r*3,b-.8,r*6,1.6);x.fillRect(a-.8,b-r*3,1.6,r*6)}
 x.save();x.translate(250,428);x.scale(3.9,3.9);drawChar(N.c,{f:1,wk:0,mv:false,hair:N.hair,hs:N.hs|0,skn:N.skn,wt:N.wt,atkA:-1e9,x:0,hv:N.hv,mo:N.mo},870);x.restore();
x.restore();
 rr(32,84,W-64,372,20);x.lineWidth=5;x.strokeStyle=D.c;x.stroke();
 // words
 x.textAlign='center';x.textBaseline='middle';x.fillStyle='#2c2a4a';x.font=fo(600,33);x.fillText(N.n.replace(/ \(.*/,''),250,52);
 const tw=(x.font=fo(600,23),x.measureText(D.t).width)+52;rr(250-tw/2,434,tw,44,22);x.fillStyle=D.c;x.fill();x.lineWidth=3;x.strokeStyle='#fff';x.stroke();x.fillStyle='#fff';x.fillText(D.t,250,457);
 D.s.forEach((s,i)=>{const a=36+i*218;rr(a,494,210,52,16);x.fillStyle='#fff';x.fill();x.lineWidth=2.5;x.strokeStyle=D.c;x.stroke();x.fillStyle='#2c2a4a';let z=25;do{x.font=fo(600,z--)}while(x.measureText(s).width>192);x.fillText(s,a+105,521)});
 rr(36,558,428,92,18);x.fillStyle=D.c;x.fill();x.fillStyle='rgba(255,255,255,.9)';x.font=fo(500,19);x.fillText('♥ น้ำใจพิเศษ',250,580);x.fillStyle='#fff';{let z=26;do{x.font=fo(600,z--)}while(x.measureText(D.p).width>402);x.fillText(D.p,250,619)}
 x.fillStyle='#55527a';x.font=fo(400,22);x.fillText('“'+D.q+'”',250,679);x.fillStyle=D.c;x.font=fo(600,17);x.fillText(sp===2?'การ์ดเทศกาล · ผูกตัวละคร':sp===1?'การ์ดพิเศษ · ผูกตัวละคร':'การ์ดมิตรภาพ · ผูกตัวละคร',250,718);
 }finally{x.restore();g=og}}
window.__nc={card:ncCard,keys:Object.keys(NCD)};
