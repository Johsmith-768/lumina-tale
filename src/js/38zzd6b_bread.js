/* ===== v0.99666 the legend of the bread: the story of the bread shop (owner's text, 2 Jan 2027). Level 10+, the girl before the case tells it while her father answers from the back; once with a keepsake, then again from the shelf or the story page.
   Full-screen tale, player of 38zzd2. me.tal bit 4 (value 16) = known. Pictures in the order of the story, none shows the joke before its line (private/bread_scene.js).
   The boy of the story is the boy with the wooden sword (38zzp): he has one more thing to say afterwards. ===== */
const BRTN='ขนมปังในตำนาน',BRTLV=10,BRTG='คนขายขนม',BRTB='คนอบขนมปัง',BRTY='คนอบขนมปัง (ตะโกนจากหลังร้าน)',BRTK='เด็กชาย';
const BRT={n:BRTN,I:Array.from({length:13},(_,i)=>'bread'+(i+1)),S:[
 {p:0},[1,'แถวนี้ไม่มีใครต้องมีนาฬิกาปลุกหรอกค่ะ ขนมปังของพ่อปลุกให้ทุกเช้าเลย',BRTG],[0,'หน้าร้านมีป้ายไม้เก่าๆ เขียนว่า “ขนมปังของบรูโน อร่อยหรือไม่ จงตัดสินด้วยตัวท่านเอง”'],[0,'ใต้นั้นมีลายมือเล็กๆ เติมไว้ “กรุณาจ่ายเงินก่อนตัดสินค่ะ”'],
 {p:1},[1,'อร่อยจนคนลือกันทั้งเมืองค่ะ บ้างว่าแป้งมีเวทมนตร์ บ้างว่าพ่อแอบเข้าป่าไปหาของวิเศษ บ้างว่าเตาทำจากหินวิเศษ',BRTG],[1,'ความลับอยู่ที่ลูกสาวเขาต่างหาก! ถ้าอบไม่อร่อย เขาโดนลูกดุแน่!',SUQM],[0,'ลูกสาวของเขายืนอยู่ข้างหลังพอดี'],[0,'วันนั้นเขาต้องซื้อขนมปังไถ่โทษไปสิบก้อน ซึ่งเขาก็ไม่ได้เสียใจสักนิด'],[1,'แล้วพี่ล่ะคะ คิดว่าสูตรลับคืออะไร',BRTG],
 {c:[['เวทมนตร์',[[1,'ข้าร่ายเป็นอยู่บทเดียว “อย่าเพิ่งเปิดเตา!”',BRTY]]],['เตาหินวิเศษ',[[1,'หินพวกนั้นข้าเก็บมาจากข้างบ่อน้ำ!',BRTY]]],['กลัวโดนลูกดุ',[[1,'…ข้อนี้มีส่วนจริงอยู่บ้าง','คนอบขนมปัง (เสียงเบาจากหลังร้าน)']]]]},
 {p:2},[1,'แล้วเช้าวันหนึ่ง ร้านก็ไม่เปิดค่ะ',BRTG],[0,'ไม่มีควันจากปล่องไฟ ไม่มีกลิ่นหอม มีแค่ป้ายแผ่นเดียวว่าวันนี้หยุดพัก'],[0,'ช่างตีบวกตีพลาดไปสามที กิลด์นักผจญภัยจดชื่อคนผิด ส่วนไก่ต้องขันเองเป็นครั้งแรกในรอบหลายปี'],[1,'วันนี้ช่างโหดร้ายกับข้าเหลือเกิน…',SUQM],[1,'เมื่อเช้าเห็นกินไปสามจานแล้วนะคะ',SUQL],[1,'นั่นไม่เกี่ยวกัน!',SUQM],
 {p:3},[1,'บรูโนเป็นอะไรไป! เตาระเบิดหรือ! ของวิเศษหมดแล้วใช่ไหม!','ชาวเมือง'],
 {p:4},[1,'พ่อแค่อยากนอนตื่นสายบ้างค่ะ',BRTG],[0,'ทุกคนเงียบลงทันที มีเสียงกรนดังลงมาจากชั้นบน'],[1,'ข้าไม่ได้กรน!',BRTY],[1,'กรนค่ะ',BRTG],
 {p:5},[0,'บ่ายวันนั้น มีเด็กชายคนหนึ่งกำเหรียญมายืนหน้าร้าน'],[1,'วันนี้ร้านปิดนะ เจ้าหนู',BRTB],[1,'ข้าไม่ได้มาซื้อครับ ข้าอยากทำเป็น… แม่ชอบขนมปังของลุงมาก แต่แม่ป่วย เดินมาไม่ไหว',BRTK],[0,'เขามองเด็กชายอยู่ครู่หนึ่ง แล้ววางถ้วยชา ลุกไปเปิดประตูร้าน'],
 {p:6},[1,'แล้วของวิเศษล่ะครับ ใส่ตอนไหน',BRTK],[1,'ถ้าแป้งกับเนยเป็นเวทมนตร์ ข้าก็เป็นจอมเวทที่เก่งที่สุดในเมืองแล้ว!',BRTB],[0,'ก้อนแรกแข็งเหมือนหิน ก้อนที่สองไหม้'],
 {p:7},[0,'ก้อนที่สามพองจนล้นเตา เขาเลยตั้งชื่อให้มันว่า จอมมารแห่งเตาอบ'],[0,'แต่ก้อนที่สี่ ออกมากลมสวยอย่างไม่น่าเชื่อ'],[1,'รีบเอาไปให้แม่เจ้าเถอะ ตอนยังอุ่นๆ',BRTB],
 {p:8},[0,'เย็นนั้น แม่ของเขากินจนหมดทุกชิ้น ไม่เหลือแม้แต่เศษ'],
 {p:9},[1,'แม่บอกว่าอร่อยที่สุดในโลกเลยครับ! แต่… งั้นของลุงก็ต้องเป็นอันดับสองสิครับ',BRTK],[1,'ฮ่าๆๆ ถ้าอย่างนั้น ข้ายินดีเป็นอันดับสอง!',BRTB],[1,'แล้วความลับจริงๆ คืออะไรครับ',BRTK],[1,'ใช้ของดี อย่าใจร้อน แล้วก็นึกถึงหน้าคนที่จะกินมัน เท่านั้นเอง',BRTB],
 {p:10},[1,'ตั้งแต่วันนั้น ทุกเย็นพ่อจะวางตะกร้าไว้หน้าร้าน ใครหิวก็หยิบได้เลย ไม่คิดเงินค่ะ',BRTG],[0,'คืนหนึ่ง นายหน้าตลาดเดินผ่านมา มองซ้าย มองขวา แล้วหยิบไปหนึ่งก้อน'],
 {p:11},[0,'เดินไปได้สามก้าว เขาก็หันกลับมา วางเหรียญลงในตะกร้า'],[1,'ข้าหิวก็จริง แต่วันนี้ข้ายังมีเงินนี่นา',SUQM],
 {p:12},[1,'แม่ของเด็กคนนั้นหายดีแล้วค่ะ เมื่อเช้ายังเดินมาซื้อขนมปังเองเลย',BRTG],[1,'จริงๆ แล้วของพ่อหนูอร่อยกว่านะ แต่อย่าบอกลูกชายฉันล่ะ','แม่ของเด็กชาย (กระซิบ)'],[1,'ข้าไม่ได้ยินอะไรทั้งนั้น! ข้าเป็นอันดับสอง!',BRTY]]};
const brtKnown=()=>!!me&&!!((me.tal|0)&16),brtNew=()=>!!me&&!brtKnown()&&me.lv>=BRTLV&&!(me.tut&&me.tut<=5);
/* keepsake: loaf three */
MATI.bread_devil=()=>{g.save();g.translate(0,3);g.scale(1.06,1.06);g.lineJoin=g.lineCap='round';const q=g.createLinearGradient(-8,-14,8,14);q.addColorStop(0,'#ffe09a');q.addColorStop(.5,'#e8983c');q.addColorStop(1,'#a84e20');const P=f=>{g.beginPath();f();g.closePath();g.fillStyle=q;g.fill();g.lineWidth=1.7;g.strokeStyle='#4a2014';g.stroke()};
 for(const k of[-1,1])P(()=>{g.moveTo(k*7,-8);g.quadraticCurveTo(k*9,-17,k*14.6,-19);g.quadraticCurveTo(k*15,-11,k*13,-5)});P(()=>{g.moveTo(-14.6,10);g.bezierCurveTo(-20,-2,-14,-9.6,-4,-9.6);g.bezierCurveTo(0,-13.4,3,-10.4,5,-9.8);g.bezierCurveTo(15,-9,19.4,-1,14.6,10);g.quadraticCurveTo(0,14,-14.6,10)});
 g.fillStyle='rgba(255,246,214,.75)';g.beginPath();g.ellipse(-8,-5.6,4,1.4,-.5,0,7);g.fill();for(const k of[-1,1]){g.beginPath();g.moveTo(k*2.4,-.6);g.quadraticCurveTo(k*6,-4,k*10,-2.6);g.quadraticCurveTo(k*9,2.4,k*5.6,2.6);g.closePath();g.fillStyle='#3a1418';g.fill();g.fillStyle='#ffcf4a';g.beginPath();g.arc(k*6,0,1.9,0,7);g.fill();g.beginPath();g.moveTo(k*1.6,-2.4);g.lineTo(k*10.6,-5.4);g.lineWidth=1.7;g.strokeStyle='#6a2c14';g.stroke()}
 g.beginPath();g.moveTo(-9,4.6);g.quadraticCurveTo(0,7,9,4.6);g.quadraticCurveTo(7.4,10.6,0,10.6);g.quadraticCurveTo(-7.4,10.6,-9,4.6);g.fillStyle='#3a1418';g.fill();g.fillStyle='#fff2d0';for(const a of[-6,-2,2,5.4]){g.beginPath();g.moveTo(a-1.5,5.4);g.lineTo(a+1.5,5.4);g.lineTo(a,8.2);g.fill()}g.restore()};
/* after the last page she hands it over */
function brtEnd(){if(!me||brtKnown())return;me.tal=(me.tal|0)|16;addItem('bread_devil',1);const x=me.inv.find(x=>x.id==='bread_devil');if(x)x.lk=1;sfx('mvp');for(let j=0;j<16;j++)addFx('pt',me.x,me.y-50,(R()-.5)*170,-R()*200,1100,{c:j%2?'#ffd86a':'#e8983c'});logAdd(`<span class="j">🍞 จบเรื่อง${BRTN} · ได้จอมมารแห่งเตาอบ</span>`);toast('🍞 ได้จอมมารแห่งเตาอบ');try{jrAdd('f','จบเรื่อง'+BRTN,'ยินดีเป็นอันดับสอง',1)}catch(e){}renderBar();save(true);
 brtWin({n:BKG,s:'ร้านขนมปังของพ่อลูก',b:'"ก้อนที่สามพ่อยังเก็บไว้เลยค่ะ เอาไปไหมคะ มันชอบจ้องหนูตอนกลางคืน"',h:`<div class="tlb"><b><img alt="" src="${iconURL('bread_devil')}" style="width:30px;height:30px;vertical-align:middle;margin-right:5px">จอมมารแห่งเตาอบ</b><span>ของที่ระลึก เก็บไว้ในกระเป๋าแล้ว</span></div>`,f:'<button class="kgo" data-brd="1">🍞 ดูเมนูขนม</button>'})}
const brtWin=o=>{winShow(o,'inn');$('#dlg').classList.remove('fixh');if(DLS){DLS.h=0;DLS.pin=0}dlgReset();dlgFit()};
const brtBox=()=>!brtNew()?'':`<div class="tlb"><b>🍞 ${BRTN}</b><span>เรื่องสั้น · 3 นาที · มีของที่ระลึก</span><button data-brtgo="1" class="pri">นั่งฟัง</button></div>`;
/* a tap on her, while the story waits: she asks first, the menu is one button away */
function brtAsk(){brtWin({n:BKG,s:'ร้านขนมปังของพ่อลูก',b:'"ขนมกำลังจะออกจากเตาพอดีเลยค่ะ ระหว่างรอ อยากฟังเรื่องของพ่อไหมคะ"',h:brtBox(),f:'<button class="kgo" data-brd="1">🍞 ดูเมนูขนม</button>'})}
const brtPage=()=>!me||!brtKnown()&&!brtNew()?'':`<div class="tlb"><b>${brtKnown()?'✅':'🍞'} ${BRTN}</b>${brtKnown()?'<button data-brtgo="2">📖 เปิดอ่านอีกครั้ง</button>':'<span>คนขายขนมหน้าร้านขนมปังมีเรื่องของพ่อจะเล่าให้ฟัง</span>'}</div>`;
document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('[data-brtgo]');if(!b||!me)return;const pg=b.dataset.brtgo==='2';if(pg?!brtKnown():!brtNew())return;taleOpen(()=>{if(!me)return;if(pg)sqUI();else brtEnd()},BRT)});
/* the boy, once the story is known */
const BRTB1='"ขนมปังข้าเป็นอันดับหนึ่งของโลกนะ! ไม่เชื่อถามแม่ดูสิ!"';
