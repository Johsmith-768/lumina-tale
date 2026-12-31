/* ===== v0.99609 a small story after chapter 8 (needs sqDone). me.sx = step, me.sg = bits of the three things.
   0 talk to Lumi · 1 the salon tells · 2 three things (Berk, smith, potion shop; Lumi asks after the second) · 3 back to the salon · 4 talk to Lumi · 5 finished.
   SSC = scenes: [who, line] · {p: picture} · {c: [[choice, [lines]]]}. One line at a time, no skipping button; closing the window = the scene starts again next time. After the end the scenes can be read again on the story page. ===== */
const SSC=[
  {n:'โคนผมสีทอง',b:[{p:'root0'},
   ['','เช้านี้ลูมิเช็ดพวงกุญแจไปฮัมเพลงไป โคนผมของเธอเป็นสีทองยาวเท่าปลายเล็บ และเรืองแสงอยู่นิดๆ'],
   ['stor','อรุณสวัสดิ์ค่ะ! วันนี้ฝากอะไรดีคะ'],
   {c:[['ผมเธอ…',[['stor','ผมลูมิทำไมเหรอคะ? อ๋อ สวยใช่ไหมคะ สีนี้มาตั้งแต่เกิดเลยค่ะ']]],['ไม่มีอะไร',[['stor','แปลกจัง เมื่อกี้ลุงช่างตีบวกก็พูดแบบนี้ค่ะ แล้วเดินชนเสาไปเลย']]]]},
   ['','ป้าพยาบาลเดินผ่าน เห็นโคนผม แล้วกางร่มให้ลูมิทันที'],
   ['heal','แดดแรงนะลูก กางไว้'],
   ['stor','แต่นี่มันในร่มนะคะ…'],
   ['heal','แดดวันนี้มันทะลุหลังคา'],
   ['','คุณเดินออกมา แล้วถูกมือหนึ่งดึงเข้าไปหลังร้านทำผม'],
   ['hair','จุ๊ๆ เห็นใช่ไหม โคนผมน่ะ'],
   ['hair','เธอรู้ใช่ไหมว่าเขาเป็นใคร ดูหน้าเธอก็รู้แล้ว คนเพิ่งรู้ความลับมักทำหน้าแบบนั้นแหละ'],
   {c:[['รู้อะไร? ไม่รู้เรื่องเลย',[['hair','โกหกเก่งนะ แต่ยังสู้ลุงช่างตีบวกไม่ได้ รายนั้นซ้อมทุกเช้า']]],['หมายความว่า… เธอก็รู้?',[['hair','ฉันรู้ ป้าพยาบาลรู้ แมวหลังร้านยาก็รู้']]]]},
   ['hair','ทั้งเมืองรู้กันหมดแหละ ยกเว้นเขาคนเดียวที่ไม่รู้ว่าพวกเรารู้'],
   ['hair','แวะมาที่ร้านฉันสิ เดี๋ยวเล่าให้ฟัง']]},
  {n:'การปลอมตัวสามครั้ง',b:[['','ช่างทำผมหยิบสมุดเก่าของร้านออกมา ข้างในมีภาพวาดเต็มไปหมด'],
   {p:'true'},
   ['hair','เรื่องนี้เล่าต่อกันมาในร้านฉันสี่รุ่นแล้ว สมัยนั้นเขาเพิ่งเดินเข้ามาในเมือง ผมสีทองยาวถึงเอว แสงออกรอบตัว แล้วบอกทุกคนว่า ดิฉันเป็นคนธรรมดาค่ะ'],
   {p:'glasses'},
   ['hair','ครั้งแรกเขาใส่แว่น แสงรอบตัวสะท้อนเลนส์ คนคุยด้วยต้องหรี่ตาทั้งตลาด พ่อค้าทักว่า อรุณสวัสดิ์ครับ ท่านเทพ… เขาก็วิ่งหนีไปเลย'],
   {p:'veil'},
   ['hair','ครั้งที่สองเขาใช้ผ้าคลุมหน้า มิดชิดดี แต่ผ้าเรืองแสงทั้งผืน เด็กๆ เดินตามเป็นขบวน นึกว่ามีงานเทศกาล'],
   {p:'stache'},
   ['hair','ครั้งที่สามเขาติดหนวด ใส่หมวก แล้วทำเสียงต่ำว่า ข้าชื่อลูมิโอ ทุกคนเงียบกันทั้งร้านซุป'],
   ['hair','แล้วหนวดก็ร่วงลงไปในชาม เขากินต่อจนหมดชามเลยนะ คงคิดว่าไม่มีใครเห็น'],
   ['hair','คืนนั้นเขามานั่งร้องไห้หน้าร้านทวดฉัน บอกว่าแค่อยากให้มีคนทักเหมือนทักคนทั่วไปบ้าง ทวดฉันเลยย้อมผมให้'],
   {p:'dyed'},
   ['hair','เช้ารุ่งขึ้นเขาเดินออกไป แสงก็ยังออก หน้าก็หน้าเดิม ทุกคนจำได้ตั้งแต่ก้าวแรก'],
   ['hair','แต่คนขายขนมปังเห็นตาเขาบวม เลยทักไปว่า มาใหม่เหรอหนู กินอะไรมาหรือยัง'],
   ['hair','ทวดเล่าว่าไม่เคยเห็นใครยิ้มแบบนั้นเลย ตั้งแต่วันนั้นไม่มีใครกล้าทำลายรอยยิ้มนั้นสักคน'],
   ['hair','มันเลยเป็นกฎข้อแรกของเมือง ใครย้ายเข้ามาก็ต้องมีคนกระซิบบอก วันนี้ถึงตาเธอแล้ว'],
   {p:''},
   ['hair','แต่ตอนนี้สีย้อมหมดร้าน! ช่วยไปขอเปลือกไม้แดงจากเบิร์กที่กิลด์นักผจญภัย ผงสนิมทองจากลุงช่างตีบวก แล้วก็น้ำมันดอกไม้จากร้านยาที อย่าให้ลูมิรู้นะ']]},
  {n:'เปลือกไม้แดง',b:[['','ชายร่างใหญ่เคราขาวเดินออกมาจากหลังกิลด์ เบิร์ก หัวหน้ากิลด์'],
   ['berk','เปลือกไม้แดงรึ เอาไปทำไม… ไม่ต้องตอบ ข้าไม่ได้ถาม'],
   ['berk','วันแรกที่ข้ามาถึง นางขอฝากดาบข้า ข้ามองปราดเดียวก็รู้ว่ายืนอยู่ต่อหน้าใคร เข่าข้าจะทรุดอยู่แล้ว ลุงช่างตีบวกหยิกหลังข้าไว้ทัน']]},
  {n:'ผงสนิมทอง',b:[['refine','เอ้า ผงสนิมทอง ข้าขูดเตรียมไว้ตั้งแต่เห็นโคนผม… ข้าหมายถึง เห็นอากาศ อากาศวันนี้เหมาะกับสนิม']]},
  {n:'น้ำมันดอกไม้',b:[['shop','ผสมน้ำมันนี่ลงไปด้วยนะ สูตรเดิมมันแสบหนังศีรษะ เขาไม่เคยบ่นหรอก แต่ฉันเห็นเขาเกาหัว']]},
  {n:'ของเยอะจังเลย',b:[['','ระหว่างทาง ลูมิเดินเข้ามาทัก'],
   ['stor','ถือของเยอะจังเลยค่ะ เอาไปทำอะไรเหรอคะ'],
   {c:[['ทำซุป',[['stor','เปลือกไม้กับสนิม… ทำซุปเหรอคะ? ลูมิไม่ขอชิมนะคะ']]],['ทาสีรั้ว',[['stor','ดีจังเลยค่ะ! สีน้ำตาลแดงสวยที่สุดในโลกเลยนะคะ ลูมิการันตี']]],['ความลับ',[['stor','ลูมิเข้าใจค่ะ ทุกคนมีความลับกันทั้งนั้น'],
   ['','เธอหันไปทางอื่น ทำเป็นผิวปาก']]]]}]},
  {n:'ไม่เคยเห็น',b:[['hair','ครบแล้ว! คืนนี้ฉันจะ… เดี๋ยว ข้างนอกเงียบแปลกๆ'],
   {p:'envoy'},
   ['','ชายแต่งตัวแปลกถือสมุดบัญชียืนอยู่กลางเมือง ที่อกมีตราแบบเดียวกับหมุดในป่านิลวัน'],
   ['envoy','ข้าตามหาหญิงผู้หนึ่ง ผมสีทอง มีแสงรอบกาย นางไม่ได้อยู่ในที่ที่นางควรอยู่'],
   ['envoy','ใครชี้ตัวได้ เมืองนี้จะได้สิ่งที่ขอหนึ่งอย่าง อะไรก็ได้'],
   ['','ลูมิยืนอยู่หลังเคาน์เตอร์ มือกำพวงกุญแจแน่น แสงรอบตัวสั่นไหว'],
   ['refine','ไม่เคยเห็น'],
   ['heal','ไม่เคยเห็นจ้ะ'],
   ['job','ข้าสอนคนมาทั้งเมือง ไม่มีคนแบบนั้น'],
   ['berk2','สิ่งที่เมืองนี้อยากได้ เมืองนี้มีอยู่แล้ว เชิญท่านกลับไปเถอะ'],
   ['envoy','แล้วคนนั้นเล่า'],
   ['','เขาชี้ไปที่ลูมิ'],
   {c:[['นั่นลูมิ คนเฝ้าคลังของ',[['','ชาวเมืองทุกคนพูดพร้อมกัน "ลูมิ คนเฝ้าคลังของ"']]],['ก้าวไปยืนบังลูมิ',[['','เบิร์กก้าวมายืนข้างๆ แล้วป้าพยาบาล แล้วคนอื่นๆ จนมองไม่เห็นเคาน์เตอร์ "ลูมิ คนเฝ้าคลังของ"']]]]},
   ['','ทูตมองไปทีละหน้า แล้วขีดเส้นลงในสมุดบัญชี'],
   ['envoy','…ไม่พบ'],
   ['','เขาเดินออกประตูเมืองไป ลูมิยังยืนนิ่ง แล้วกระซิบกับคุณ'],
   ['stor','เห็นไหมคะ… ไม่มีใครจำลูมิได้เลยจริงๆ ด้วย'],
   ['stor','สีผมนี่เก่งมากเลยนะคะ'],
   ['','เธอน้ำตาคลอ แต่ยิ้ม']]},
  {n:'วันนี้แดดดีนะ',b:[['','คืนนั้นลูมิหลับคาเก้าอี้ที่ร้านทำผม ช่างทำผมย้อมโคนผมให้เงียบๆ ไม่จุดตะเกียง เพราะแสงจากตัวลูมิสว่างพออยู่แล้ว'],
   ['hair','เขานึกว่าฉันคิดว่าผมเขาหงอกน่ะ ฉันเลยบอกว่าหงอกสีทองเป็นเรื่องปกติของคนแถวนี้ เขาก็เชื่อนะ'],
   {p:'sun'},
   ['','เช้าวันต่อมา ลูมิเดินผ่านตลาด ผมน้ำตาลแดงเงางาม เธอดีใจจนแสงรอบตัวสว่างขึ้นทั้งถนน'],
   ['heal','วันนี้แดดดีนะ'],
   ['refine','แดดดีจริงๆ'],
   ['shop','แดดดีมากเลย'],
   ['','ฝนกำลังจะตก'],
   ['','ลูมิดึงคุณไปหลังคลังของ มองซ้ายมองขวา'],
   ['stor','นี่… เธอเป็นคนเดียวที่รู้ความลับของลูมินะคะ เธอว่าคนอื่นจะสงสัยกันบ้างไหม'],
   {c:[['ไม่มีใครสงสัยเลย',[['stor','ใช่ไหมล่ะคะ! ลูมิปลอมตัวเก่งขึ้นทุกปีเลย']]],['ถ้าพวกเขารู้ เธอจะกลัวไหม',[['','ลูมิเงียบไปครู่หนึ่ง'],
   ['stor','กลัวค่ะ… กลัวว่าจะไม่มีใครถามลูมิอีกว่ากินข้าวหรือยัง']]]]},
   ['stor','นี่ค่ะ ของขวัญขอบคุณ ลูมิไม่ได้ใช้แล้ว เก็บเป็นความลับนะคะ'],
   ['','เธอยื่นหนวดปลอมเก่าๆ ให้ มีกลิ่นซุปจางๆ'],
   {p:'dyed'},
   ['','คุณเดินออกมา คนขายขนมปังยื่นขนมปังให้ลูมิหนึ่งก้อน เหมือนทุกเช้า'],
   ['baker','กินอะไรมาหรือยัง หนู'],
   ['stor','ยังเลยค่ะ!']]}];
SSC.bark={n:SSC[2].n,b:[['','เบิร์กวางถ้วยชา แล้วลุกขึ้นยืน']].concat(SSC[2].b.slice(1))};/* asked at his own place */
Object.assign(IT,ITJ.side_story);
const SSN='ความลับที่ทุกคนรู้',ssOn=()=>!!me&&sqDone()&&(me.sx|0)<5&&!(me.tut&&me.tut<=5),ssX=()=>me.sx|0;
const SS3={quest:[0,2,'เปลือกไม้แดง'],refine:[1,3,'ผงสนิมทอง'],shop:[2,4,'น้ำมันดอกไม้']},ssN=()=>{const b=me.sg|0;return(b&1)+(b>>1&1)+(b>>2&1)};
const ssWho=k=>k==='berk'||k==='berk2'?'เบิร์ก':k==='envoy'?'ทูตถือสมุดบัญชี':k==='baker'?'คนขายขนมปัง':k==='shop'?'คนขายยา':ncName(k);
/* is somebody of this story waiting for me? */
const ssHas=k=>{if(k==='berk')k='quest';if(!ssOn()||!MAP||MAP.id!=='field')return false;const x=ssX();return k==='stor'?x===0||x===4:k==='hair'?x===1||x===3:x===2&&!!SS3[k]&&!((me.sg|0)>>SS3[k][0]&1)};
const ssText=()=>['คุยกับลูมิ (คลังของ)','แวะไปที่ร้านช่างทำผม',`ขอของสามอย่าง (${ssN()}/3)`,'เอาของไปให้ช่างทำผม','คุยกับลูมิ (คลังของ)'][ssX()]||'';
const ssLine=()=>ssOn()?`<span class="qt sqh" data-sqo="1">🌙 เรื่องเสริม: ${esc(ssText())}</span>`:'';
/* Lumi's roots show their colour while the story runs */
const ssRoot=()=>!!me&&ssOn();
let SSP=null;/* the scene that plays: q lines still to come, i number, n person to go back to, re = only reading again */
function ssPlay(i,n,end,re){SSP={i,n,end,re,q:SSC[i].b.slice(),pic:'',cur:null,ch:null,tot:0,no:0};ssStep()}
function ssStep(){const P=SSP;if(!P)return;P.ch=null;while(P.q.length){const b=P.q.shift();if(b.p!=null&&!Array.isArray(b)){P.pic=b.p;continue}if(b.c){P.ch=b.c;break}P.cur=b;break}ssDraw()}
function ssDraw(){const P=SSP,c=P.cur,last=!P.q.length&&!P.ch,face=c&&c[0]?ssFace(c[0]):'';
 openDlg('🌙 '+SSC[P.i].n,`<div class="ssw">${P.pic?`<img class="ssp" src="${ssPicUrl(P.pic)}" alt="">`:''}${c?(c[0]?`<div class="ssl"><img src="${face}" alt=""><div><b>${esc(ssWho(c[0]))}</b><p>${esc(c[1])}</p></div></div>`:`<p class="ssn">${esc(c[1])}</p>`):''}<div class="ssb">${P.ch?P.ch.map((o,i)=>`<button data-ss="c${i}">${esc(o[0])}</button>`).join(''):`<button class="pri" data-ss="${last?'end':'go'}">${last?'จบฉากนี้':'ต่อไป'}</button>`}</div></div>`,P.n,'ss')}
document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('[data-ss],[data-sst],[data-ssr]');if(!b||!me)return;const d=b.dataset;
 if(d.sst){const n=dlgNpc;if(ssHas(ncKey(n)==='stor'?'stor':''))ssTalk(n);return}
 if(d.ssr!=null){if((me.sx|0)>=5&&SSC[+d.ssr])ssPlay(+d.ssr,null,null,1);return}
 const P=SSP;if(!P||dlgKind!=='ss')return;if(d.ss==='go')ssStep();else if(d.ss[0]==='c'&&P.ch){const o=P.ch[+d.ss.slice(1)];if(o){P.q=o[1].concat(P.q);ssStep()}}else if(d.ss==='end'){const f=P.end,n=P.n,re=P.re;SSP=null;if(re){sqUI();return}if(f)f(n);else closeDlg()}});
const ssSet=(x,m)=>{me.sx=x;sfx('buff');if(m)toast('🌙 '+m);renderBar();save(true)};
/* true = the story took the talk */
function ssTalk(n){const bk=ncKey(n)==='berk',k=bk?'quest':ncKey(n);if(!ssHas(k))return false;const x=ssX(),bye=()=>closeDlg();
 if(k==='stor'){if(x===0)ssPlay(0,n,()=>{ssSet(1,'แวะไปที่ร้านช่างทำผม');bye()});else ssPlay(7,n,()=>{ssEnd();bye()});return true}
 if(k==='hair'){if(x===1)ssPlay(1,n,()=>{me.sg=0;ssSet(2,'ไปขอของจากเบิร์ก ลุงช่างตีบวก และร้านยา');bye()});else ssPlay(6,n,()=>{ssSet(4,'ไปคุยกับลูมิ');bye()});return true}
 const s=SS3[k];ssPlay(bk?'bark':s[1],n,()=>{if((me.sg|0)>>s[0]&1){bye();return}me.sg=(me.sg|0)|1<<s[0];const c=ssN();logAdd(`<span class="j">🌙 ได้${s[2]} (${c}/3)</span>`);if(c>=3)ssSet(3,'ครบแล้ว! เอาไปให้ช่างทำผม');else ssSet(2,`ได้${s[2]}`);if(c===2)ssPlay(5,null,()=>bye());else bye()});return true}
function ssEnd(){if((me.sx|0)>=5)return;me.sx=5;addItem('lumi_stache',1);sfx('mvp');addFx('ring',me.x,me.y,0,0,900,{r:90,c:'#ffe9a0'});for(let j=0;j<20;j++)addFx('pt',me.x,me.y-50,(R()-.5)*200,-R()*220,1100,{c:j%2?'#ffd86a':'#fff6d0'});logAdd(`<span class="j">🌙 จบเรื่องเสริม ${SSN} · ได้หนวดปลอมของลูมิ</span>`);toast('🌙 ได้หนวดปลอมของลูมิ!');try{jrAdd('f','จบเรื่องเสริม '+SSN,'กฎข้อแรกของเมือง',1)}catch(e){}renderBar();save(true)}
/* in Lumi's window: she is needed for the storage all the time, so the story is only offered */
const ssBox=()=>!ssHas('stor')?'':`<div style="border:2px solid #e8b830;border-radius:14px;background:#fffaf0;padding:10px 12px;margin:6px 0"><div style="font-weight:800;color:#8a5a10;margin-bottom:6px">🌙 เรื่องเสริม · ${SSN}</div><div class="ia"><button data-sst="1" class="pri">คุยกับลูมิ</button></div></div>`;
/* on the story page */
const ssPage=()=>!me||!sqDone()?'':(me.sx|0)<5?`<div style="margin-top:8px;border:2px solid #e8b830;border-radius:14px;background:#fffaf0;padding:10px 12px"><div style="font-weight:800;color:#8a5a10">▶ เรื่องเสริม · ${SSN}</div><div style="font-size:13.5px;line-height:1.7;margin-top:4px">${esc(ssText())}${ssX()===2?`<br>${Object.values(SS3).map(s=>`${(me.sg|0)>>s[0]&1?'✅':'⬜'} ${s[2]}`).join(' · ')}`:''}</div>${ssX()?`<div class="ia" style="margin-top:8px"><button data-sqnav="1" class="${sqS().nv?'sel':''}">🧭 นำทาง: ${sqS().nv?'เปิด':'ปิด'}</button></div>`:''}</div>`:`<div style="margin-top:8px;border:1px solid #e1e7f5;border-radius:14px;background:#fff;padding:10px 12px"><div style="font-weight:800;color:#8a5a10">✅ เรื่องเสริม · ${SSN}</div><div class="ssr">${[0,1,5,6,7].map(i=>`<button data-ssr="${i}">📖 ${esc(SSC[i].n)}</button>`).join('')}</div></div>`;
/* where to go (arrow) */
const ssAt=()=>{if(!ssOn()||!MAP)return null;if(!ssX()||!sqS().nv)return null;if(MAP.id!=='field')return sqWay('field');let b=null,bd=1e9;for(const n of NPCS||[])if(ssHas(n.k)){const d=dist(me.x,me.y,n.x,n.y);if(d<bd){bd=d;b=n}}return b?{x:b.x,y:b.y}:null};
/* her roots on the figure in town: the same drawing with another colour, cut to a ring at the top of the head */
function ssRootFr(n,tt,S,q){const c=rcv(Math.ceil(112*S),Math.ceil(148*S)),y=c.getContext('2d'),og=g;g=y;y.setTransform(S,0,0,S,56*S,124*S);try{drawChar(n.c,{f:1,wk:0,mv:false,hair:'#f2c445',hs:n.hs|0,skn:n.skn,wt:n.wt,atkA:-1e9,x:0},tt);y.globalCompositeOperation='destination-in';const G=y.createRadialGradient(-1,-60,0,-1,-60,17);G.addColorStop(.62,'#000');G.addColorStop(.86,'rgba(0,0,0,0)');y.fillStyle=G;y.fillRect(-56,-124,112,148)}catch(e){}finally{g=og}q.save();q.setTransform(1,0,0,1,0,0);q.drawImage(c,0,0);q.restore()}
/* what the town says when she is near, ever since */
const ssSay=n=>me&&(me.sx|0)>=5&&MAP&&MAP.id==='field'&&n.k!=='stor'&&R()<.16?'วันนี้แดดดีนะ':'';
/* ---- pictures of the old book: 800 x 880 units, painted at .65 when first shown ---- */
let ssPic=null;function ssPics(){if(ssPic)return ssPic;const LN='#1b2233',W0=800,H0=880,K=9,KR=6.5,QS=.65,GY=760;
const LOOK={berk:{c:'kn',hair:'#eceef6',hs:0,wt:'none',skn:'n_berk'},baker:{c:'mr',hair:'#a86a3a',hs:10,wt:'none'},envoy:{c:'mr',hair:'#aeb4c4',hs:5,wt:'none'}};
/* clothes of the two who have no house in town */
const pt=(x,P,f,w)=>{x.beginPath();P.forEach((p,i)=>i?(p.length>2?x.quadraticCurveTo(...p):x.lineTo(...p)):x.moveTo(...p));x.closePath();x.fillStyle=f;x.fill();if(w!==0){x.lineWidth=w||1.3;x.strokeStyle=LN;x.lineJoin='round';x.stroke()}};
const EXT={baker:x=>{pt(x,[[-5,-30],[11,-30],[13,-8],[4,-5,-6,-8]],'#fffaf0');pt(x,[[-3,-20],[9,-20],[9,-13],[3,-11,-3,-13]],'#f0e2c8',.8);pt(x,[[-13,-55],[-20,-66,-8,-69],[0,-77,9,-70],[21,-68,15,-55],[1,-51,-13,-55]],'#ffffff');pt(x,[[-13,-57],[1,-53,15,-57],[15,-52],[1,-48,-13,-52]],'#ffe3b0',.9)},
 envoy:x=>{pt(x,[[-10,-31],[12,-31],[17,-5],[3,-1,-12,-5]],'#2f3f58');pt(x,[[-10,-31],[-3,-31],[-6,-4],[-12,-5]],'#46597a',0);pt(x,[[-3,-31],[5,-31],[1,-22]],'#e8dcc0',.8);x.fillStyle='#e0b050';x.strokeStyle=LN;x.lineWidth=.8;x.beginPath();x.moveTo(-6,-25);x.lineTo(-3,-22);x.lineTo(-6,-19);x.lineTo(-9,-22);x.closePath();x.fill();x.stroke();pt(x,[[-9,-56],[-10,-80],[12,-80],[11,-56]],'#28364c');pt(x,[[-9,-56],[-10,-80],[-4,-80],[-4,-56]],'#3f5270',0);pt(x,[[-9.4,-62],[11.2,-62],[11,-57],[-9,-57]],'#b0402f',.8);pt(x,[[-19,-56],[1,-61,20,-56],[1,-50,-19,-56]],'#28364c');pt(x,[[2,-30],[19,-32],[20,-17],[3,-15]],'#8a4a2a');pt(x,[[4.5,-28.5],[17,-30],[17.6,-19.5],[5.2,-18]],'#c98a4a',.6);x.fillStyle='#ffe0a0';x.fillRect(8,-26,7,2)}};
const fr=(k,hair,blink)=>{const n=Object.assign({},LOOK[k]||NPC.find(n=>n.k===k),hair?{hair}:{}),c=document.createElement('canvas');c.width=112*KR;c.height=148*KR;const q=c.getContext('2d'),og=g;g=q;q.setTransform(KR,0,0,KR,56*KR,124*KR);try{drawChar0(n.c,{f:1,wk:0,mv:false,hair:n.hair,hs:n.hs|0,skn:n.skn,wt:n.wt,atkA:-1e9,x:0,hv:n.hv,mo:n.mo},blink?4220:200);if(EXT[k])EXT[k](q)}finally{g=og}return c};
const RED='#8a4232',GOLD='#f2c445';
const cv=()=>{const c=document.createElement('canvas');c.width=W0*QS;c.height=H0*QS;c.getContext('2d').scale(QS,QS);return c};
function put(x,f,X,Y,s,flip){x.save();x.translate(X,Y);x.scale(flip?-s:s,s);x.drawImage(f,-56*K,-124*K,112*K,148*K);x.restore()}
const glow=(x,X,Y,r,c,a)=>{const q=x.createRadialGradient(X,Y,0,X,Y,r);q.addColorStop(0,`rgba(${c},${a})`);q.addColorStop(.45,`rgba(${c},${a*.45})`);q.addColorStop(1,`rgba(${c},0)`);x.fillStyle=q;x.fillRect(X-r,Y-r,r*2,r*2)};
const star=(x,X,Y,r,c)=>{x.fillStyle=c||'#fffbe0';x.beginPath();for(let i=0;i<8;i++){const a=i*.785-1.57,q=i%2?r*.18:r;x.lineTo(X+Math.cos(a)*q,Y+Math.sin(a)*q)}x.fill()};
function aura(x,X,Y,k){glow(x,X,Y,430*k,'255,226,130',.95);x.save();x.translate(X,Y);for(let i=0;i<16;i++){x.rotate(Math.PI/8);const q=x.createLinearGradient(0,0,0,-430*k);q.addColorStop(.3,'rgba(255,240,170,.55)');q.addColorStop(1,'rgba(255,240,170,0)');x.fillStyle=q;x.beginPath();x.moveTo(-9,-120*k);x.lineTo(0,-(i%2?430:330)*k);x.lineTo(9,-120*k);x.fill()}x.restore();for(let i=0;i<9;i++)star(x,X+Math.cos(i*2.4)*300*k*(.6+.4*((i*7)%5)/5),Y+Math.sin(i*2.4)*290*k*(.6+.4*((i*3)%5)/5),9+(i%3)*6)}
function house(x,X,Y,s,wall,roof,lit){x.save();x.translate(X,Y);x.scale(s,s);x.lineWidth=5;x.strokeStyle=LN;x.lineJoin='round';x.fillStyle=wall;x.beginPath();x.rect(-90,-130,180,130);x.fill();x.stroke();x.fillStyle='rgba(0,0,0,.1)';x.fillRect(40,-127,47,125);x.fillStyle=roof;x.beginPath();x.moveTo(-118,-122);x.lineTo(-70,-216);x.lineTo(70,-216);x.lineTo(118,-122);x.closePath();x.fill();x.stroke();x.fillStyle='rgba(255,255,255,.18)';x.beginPath();x.moveTo(-108,-128);x.lineTo(-66,-211);x.lineTo(-20,-211);x.lineTo(-44,-128);x.fill();for(const a of[-48,48]){x.fillStyle=lit?'#ffe39a':'#9fd2ee';x.beginPath();x.rect(a-20,-96,40,42);x.fill();x.stroke();x.beginPath();x.moveTo(a,-96);x.lineTo(a,-54);x.stroke()}x.fillStyle='#8a5a3a';x.beginPath();x.moveTo(-18,0);x.lineTo(-18,-50);x.quadraticCurveTo(0,-72,18,-50);x.lineTo(18,0);x.fill();x.stroke();x.restore()}
function bg(x,sky,ground,edge,lit){const q=x.createLinearGradient(0,0,0,GY);sky.forEach((c,i)=>q.addColorStop(i/(sky.length-1),c));x.fillStyle=q;x.fillRect(0,0,W0,H0);house(x,110,640,1.2,'#f2e2c4','#c8624e',lit);house(x,690,640,1.25,'#ead8e6','#6f78b8',lit);house(x,400,622,.85,'#f0e6d0','#5f9f88',lit);x.fillStyle=ground;x.fillRect(0,636,W0,H0);x.fillStyle=edge;x.fillRect(0,636,W0,9);x.fillStyle='rgba(60,40,20,.09)';for(let i=0;i<34;i++){x.beginPath();x.ellipse((i*271)%W0,660+(i*83)%210,20+(i%4)*8,6,0,0,7);x.fill()}}
function bub(x,X,Y,t,tail,w){x.font="600 34px 'Noto Sans Thai','Mitr',sans-serif";const L=t.split('\n'),ww=Math.max(...L.map(q=>x.measureText(q).width))+48,h=L.length*46+28;x.lineWidth=5;x.strokeStyle=LN;x.fillStyle='#fff';x.beginPath();x.roundRect(X-ww/2,Y-h/2,ww,h,26);x.fill();x.stroke();const s=tail||0;x.beginPath();x.moveTo(X+s-15,Y+h/2-3);x.lineTo(X+s*1.5,Y+h/2+34);x.lineTo(X+s+17,Y+h/2-3);x.fill();x.stroke();x.fillRect(X+s-13,Y+h/2-9,28,8);x.fillStyle='#2a2f45';x.textAlign='center';L.forEach((q,i)=>x.fillText(q,X,Y-h/2+50+i*46))}
const at=(x,X,Y,s,f,m)=>{x.save();x.translate(X,Y);x.scale(K*s*(m?1:-1),K*s);x.lineJoin=x.lineCap='round';f(x);x.restore()};
const O={};
O.true=()=>{const c=cv(),x=c.getContext('2d');bg(x,['#5fb0ee','#bfe4ff','#fff0d8'],'#e8cfa0','#c9a874');aura(x,400,500,1.05);put(x,fr('stor',GOLD),410,800,1.05);bub(x,300,96,'ดิฉันเป็นคนธรรมดาค่ะ',40);return c};
O.glasses=()=>{const c=cv(),x=c.getContext('2d');bg(x,['#5fb0ee','#bfe4ff','#fff0d8'],'#e8cfa0','#c9a874');aura(x,440,500,.95);put(x,fr('stor',GOLD),450,800,1.05);
 at(x,450,800,1.05,x=>{const G=(a,b)=>{x.fillStyle='rgba(190,230,255,.55)';x.beginPath();x.arc(a,b,3.7,0,7);x.fill();x.fillStyle='rgba(255,255,255,.92)';x.beginPath();x.moveTo(a-2.7,b+1.2);x.lineTo(a+.9,b-3.1);x.lineTo(a+2.5,b-2.2);x.lineTo(a-1.2,b+2.8);x.fill();x.strokeStyle=LN;x.lineWidth=1.5;x.beginPath();x.arc(a,b,3.7,0,7);x.stroke();x.strokeStyle='#8a5a34';x.lineWidth=.8;x.beginPath();x.arc(a,b,3.7,0,7);x.stroke()};G(-1.1,-40);G(7.4,-40);x.strokeStyle=LN;x.lineWidth=1.2;x.beginPath();x.moveTo(2.7,-40.8);x.quadraticCurveTo(3.1,-41.8,3.6,-40.8);x.stroke()},1);
 for(const[a,b,r]of[[428,404,66],[508,404,46]]){glow(x,a,b,r*1.7,'255,255,230',.9);star(x,a,b,r,'#ffffff')}
 x.save();x.globalAlpha=.55;for(const[a,b]of[[-.5,.16],[.12,.13]]){x.fillStyle='#fffbd8';x.beginPath();x.moveTo(430,404);x.lineTo(430-900*Math.cos(a-b),404-900*Math.sin(a-b)+240);x.lineTo(430-900*Math.cos(a+b),404-900*Math.sin(a+b)+240);x.fill()}x.restore();
 put(x,fr('eqshop',null,1),140,850,.86,1);bub(x,220,96,'ส...สวัสดีครับ แสบตา!',-60);return c};
O.veil=()=>{const c=cv(),x=c.getContext('2d');bg(x,['#141a48','#2c3a80','#5a5aa0'],'#5a5478','#3f3a60',1);for(let i=0;i<46;i++)star(x,(i*197)%W0,(i*71)%330,3+(i%3)*2,'#e8ecff');aura(x,330,500,1.1);put(x,fr('stor',GOLD),330,790,1);
 at(x,330,790,1,x=>{x.fillStyle='#fff7d0';x.strokeStyle=LN;x.lineWidth=1.3;x.beginPath();x.moveTo(-11.8,-39);x.quadraticCurveTo(-3,-36.4,7.6,-39);x.quadraticCurveTo(10,-30,6,-20.5);x.quadraticCurveTo(2,-23,-2,-19.6);x.quadraticCurveTo(-6,-22.4,-10.6,-20.4);x.quadraticCurveTo(-13.6,-30,-11.8,-39);x.fill();x.stroke();x.fillStyle='#ffe9a0';x.beginPath();x.moveTo(1,-36.8);x.quadraticCurveTo(5,-30,3,-21.6);x.lineTo(5.6,-21);x.quadraticCurveTo(9.2,-30,7,-38);x.fill();x.strokeStyle='rgba(190,140,40,.55)';x.lineWidth=.7;for(const a of[-7,-3]){x.beginPath();x.moveTo(a,-36.6);x.quadraticCurveTo(a-1.4,-29,a+.4,-21.6);x.stroke()}});glow(x,350,530,190,'255,236,150',.75);
 [['shop',545,.42],['hair',640,.4],['craft',738,.42]].forEach(([k,X,s],i)=>{put(x,fr(k),X,806+i*10,s);x.strokeStyle='#6a4a2a';x.lineWidth=6;x.beginPath();x.moveTo(X-32,770);x.lineTo(X-40,540);x.stroke();glow(x,X-40,520,70,'255,190,90',.9);x.fillStyle=['#ff8a5a','#ffd05a','#ff9ac0'][i];x.strokeStyle=LN;x.lineWidth=4;x.beginPath();x.ellipse(X-40,520,20,25,0,0,7);x.fill();x.stroke()});bub(x,560,106,'งานเทศกาลใช่ไหม!',70);return c};
O.stache=()=>{const c=cv(),x=c.getContext('2d'),q=x.createLinearGradient(0,0,0,H0);q.addColorStop(0,'#7a5038');q.addColorStop(1,'#a87a52');x.fillStyle=q;x.fillRect(0,0,W0,H0);x.strokeStyle='rgba(50,28,16,.35)';x.lineWidth=6;for(let a=60;a<W0;a+=120){x.beginPath();x.moveTo(a,0);x.lineTo(a,H0);x.stroke()}x.fillStyle='#ffe6a6';x.strokeStyle=LN;x.lineWidth=7;x.beginPath();x.roundRect(560,120,170,190,14);x.fill();x.stroke();x.beginPath();x.moveTo(645,120);x.lineTo(645,310);x.moveTo(560,215);x.lineTo(730,215);x.stroke();aura(x,390,500,.95);put(x,fr('stor',GOLD),390,810,1);
 at(x,390,810,1,x=>{/* hat */x.strokeStyle=LN;x.lineWidth=1.4;x.fillStyle='#4a5a86';x.beginPath();x.moveTo(-14,-53);x.quadraticCurveTo(-15,-70,-3,-70.5);x.quadraticCurveTo(10,-70.5,9.6,-53);x.closePath();x.fill();x.stroke();x.fillStyle='#6a7cb0';x.beginPath();x.moveTo(-12.4,-56);x.quadraticCurveTo(-12.6,-67.6,-4,-68.6);x.quadraticCurveTo(-7.4,-64,-7,-56);x.fill();x.fillStyle='#c8463e';x.fillRect(-13.8,-57.4,23.4,3.6);x.fillStyle='#3e4c74';x.beginPath();x.ellipse(-2.4,-52.6,21,4.4,-.03,0,7);x.fill();x.stroke();x.fillStyle='#5b6ca0';x.beginPath();x.ellipse(-6,-53.6,12,1.7,-.03,0,7);x.fill();
  /* moustache, one side already loose */x.save();x.translate(-3.6,-35.2);x.rotate(.16);x.fillStyle='#5a3420';x.beginPath();x.moveTo(0,-1.8);x.bezierCurveTo(-3,-3.8,-7,-2,-9.4,1.4);x.bezierCurveTo(-10.6,3,-12,2.6,-12.4,1);x.bezierCurveTo(-12.4,5,-6,5.2,0,1.2);x.bezierCurveTo(6,5.2,12.4,5,12.4,1);x.bezierCurveTo(12,2.6,10.6,3,9.4,1.4);x.bezierCurveTo(7,-2,3,-3.8,0,-1.8);x.fill();x.lineWidth=1;x.stroke();x.fillStyle='#8a5a38';x.beginPath();x.ellipse(-4.6,-.8,3,1,-.3,0,7);x.fill();x.beginPath();x.ellipse(4.6,-.8,3,1,.3,0,7);x.fill();x.restore()});
 x.fillStyle='#8a5a34';x.strokeStyle=LN;x.lineWidth=7;x.beginPath();x.roundRect(-20,726,W0+40,190,10);x.fill();x.stroke();x.fillStyle='#b07c4a';x.fillRect(0,731,W0,22);x.fillStyle='#e8f0f6';x.beginPath();x.moveTo(330,700);x.quadraticCurveTo(346,782,430,782);x.quadraticCurveTo(514,782,530,700);x.closePath();x.fill();x.stroke();x.fillStyle='#f0a34a';x.beginPath();x.ellipse(430,700,100,24,0,0,7);x.fill();x.stroke();x.fillStyle='#ffd08a';x.beginPath();x.ellipse(406,696,46,8,0,0,7);x.fill();x.strokeStyle='rgba(255,255,255,.7)';x.lineWidth=8;for(const a of[365,500]){x.beginPath();x.moveTo(a,664);x.bezierCurveTo(a-18,640,a+18,626,a,600);x.stroke()}bub(x,250,70,'ข้าชื่อลูมิโอ',40);bub(x,650,560,'(เงียบทั้งร้าน)',70);return c};
O.dyed=()=>{const c=cv(),x=c.getContext('2d');bg(x,['#ffb98a','#ffd9ae','#fff2d6'],'#ecd0a0','#c9a26c');glow(x,400,520,420,'255,226,140',.7);put(x,fr('stor',RED,1),370,800,1.08);for(let i=0;i<8;i++)star(x,370+Math.cos(i*2.4)*290,470+Math.sin(i*2.4)*250,8+(i%3)*5);
 at(x,370,800,1.08,x=>{x.fillStyle='#8fd4ff';x.strokeStyle='#3f86c0';x.lineWidth=.6;for(const[a,b]of[[-7,-35.6],[.6,-35.6]]){x.beginPath();x.moveTo(a,b-2.4);x.quadraticCurveTo(a+2.2,b+1,a,b+2.4);x.quadraticCurveTo(a-2.2,b+1,a,b-2.4);x.fill();x.stroke()}/* bread */x.strokeStyle=LN;x.lineWidth=1.3;x.fillStyle='#d8893e';x.beginPath();x.ellipse(-7.4,-23.5,8.6,5.4,-.15,0,7);x.fill();x.stroke();x.fillStyle='#f0b468';x.beginPath();x.ellipse(-8.8,-25.2,6,2.8,-.15,0,7);x.fill();x.strokeStyle='#8a4c1c';x.lineWidth=.9;for(const a of[-11,-7.4,-3.8]){x.beginPath();x.moveTo(a,-27.4);x.lineTo(a+1.6,-23.6);x.stroke()}});
 put(x,fr('baker'),690,846,.86,1);bub(x,560,100,'มาใหม่เหรอหนู\nกินอะไรมาหรือยัง',80);return c};
const gold=(()=>{let m=null;return()=>{if(m)return m;const B0=fr('stor',GOLD);m=document.createElement('canvas');m.width=B0.width;m.height=B0.height;const y=m.getContext('2d');y.drawImage(B0,0,0);y.globalCompositeOperation='destination-in';const q=y.createRadialGradient(55*KR,64*KR,0,55*KR,64*KR,17*KR);q.addColorStop(.62,'#000');q.addColorStop(.86,'rgba(0,0,0,0)');y.fillStyle=q;y.fillRect(0,0,m.width,m.height);return m}})();
O.root0=()=>{const c=cv(),x=c.getContext('2d');bg(x,['#5fb0ee','#bfe4ff','#fff0d8'],'#e8cfa0','#c9a874');glow(x,400,470,340,'255,226,130',.6);put(x,fr('stor',RED),400,800,1.1);put(x,gold(),400,800,1.1);for(let i=0;i<6;i++)star(x,400+Math.cos(i*1.1-2.7)*170,250+Math.sin(i*1.1-2.7)*70,9+(i%3)*6);bub(x,400,90,'ฮัม… ฮัม… ฮืม…',20);return c};
O.sun=()=>{const c=cv(),x=c.getContext('2d');bg(x,['#8a98b8','#b8c4d8','#d8dce4'],'#d8c39a','#b8986a');for(const[a,b,w]of[[150,70,150],[420,40,190],[680,80,150]]){x.fillStyle='#6f7c9a';x.beginPath();x.ellipse(a,b+12,w,48,0,0,7);x.fill();x.fillStyle='#98a4bf';x.beginPath();x.ellipse(a-14,b-4,w*.86,38,0,0,7);x.fill()}aura(x,400,490,1.05);put(x,fr('stor',RED,1),400,800,1.1);put(x,fr('refine',null,1),120,850,.84);put(x,fr('heal',null,1),690,850,.84,1);bub(x,190,190,'วันนี้แดดดีนะ',-60);bub(x,612,176,'แดดดีจริงๆ',70);return c};
O.envoy=()=>{const c=cv(),x=c.getContext('2d');bg(x,['#8fa0c4','#c4cde0','#ece4d8'],'#d6c39c','#b29468');put(x,fr('stor',RED),668,742,.62);put(x,gold(),668,742,.62);put(x,fr('refine'),110,800,.66);put(x,fr('heal'),560,770,.6);BKST=1;try{put(x,fr('berk'),226,776,.68)}finally{BKST=0};put(x,fr('envoy'),400,858,.94);bub(x,400,66,'ข้าตามหาหญิงผู้หนึ่ง',0);return c};

return ssPic={O,fr}}
const ssImg={},ssFc={};
function ssPicUrl(k){if(ssImg[k])return ssImg[k];try{return ssImg[k]=ssPics().O[k]().toDataURL('image/jpeg',.9)}catch(e){return''}}
/* a face for the one who speaks */
function ssFace(k){if(ssFc[k])return ssFc[k];try{BKST=k==='berk2'?1:0;const f=ssPics().fr(k==='berk2'?'berk':k,k==='stor'?'#8a4232':null),c=document.createElement('canvas');c.width=c.height=132;const x=c.getContext('2d'),e=k==='envoy'||k==='baker'?1.34:1;x.fillStyle=k==='envoy'?'#c4cad8':'#e4f0ff';x.fillRect(0,0,132,132);const w=36*e*6.5;x.drawImage(f,(57.5*6.5)-w/2,((e>1?58:66)-0)*6.5+(18-18*e)*0-(e>1?7*6.5:4*6.5),w,w,0,0,132,132);return ssFc[k]=c.toDataURL()}catch(e){return''}finally{BKST=0}}
