/* ===== v0.9.925 NPCs that remember you (owner pick 4) and talk to each other (pick 3).
   npcSay wrapper: 40% of the time an NPC says a line built from what the player has done (journal + state): last boss beaten, days in Lumina, pet / rare pet,
   job, refine level, recent fall (me.dtT), story finished, arena wins… (npcMem). nTalk: every 25–45 s two NPCs standing within 230 of each other near the player
   trade a short two-line exchange (topics follow the world: caravan, night, December, the player's own deeds). ===== */
function npcMem(n){const L=[],t=now(),pet=me.pet,bs=Array.isArray(me.jbs)?me.jbs:[],w=wep(me),cn=me.cn||{},dy=me.jdy?me.jdy.n|0:1,J=CLS[me.c]?String(CLS[me.c].n).trim():'';
 const I=w&&IT[w.id];
 if(bs.length)L.push(`เห็นว่าล้ม${bs[bs.length-1]}ได้แล้วนี่ เก่งจริงๆ`);
 if(dy>=7)L.push(`อยู่ลูมินามา ${dy} วันแล้วสินะ คุ้นหน้ากันแล้วล่ะ`);
 if(pet)L.push(`${pet.n} ตัวนั้นน่ารักจัง ดูแลดีๆ นะ`);
 if(pet&&pet.rc&&typeof PRC!=='undefined'&&PRC[pet.rc])L.push(`นั่น${petName(pet.d)}สี${PRC[pet.rc].n}เหรอ! ไม่เคยเห็นมาก่อนเลย`);
 if(typeof sqDone==='function'&&sqDone()&&n.k!=='stor')L.push('ช่วงนี้ลูมิดูอารมณ์ดีนะ มีเรื่องอะไรหรือเปล่า');
 const k=n.k;
 if(k==='heal'){if(me.dtT&&t-me.dtT<600000)L.push('เพิ่งล้มมาใช่ไหม พักก่อนนะลูก อย่าฝืน');if((cn.k|0)>=1000)L.push(`ล่ามอนไปตั้ง ${(cn.k|0).toLocaleString()} ตัวแล้ว ระวังตัวด้วยนะ`)}
 if(k==='refine'&&I){if(w.r>=7)L.push(`${I.n} +${w.r} เงาวับเลย! ฝีมือข้าหรือเปล่าเนี่ย`);else if(!w.r)L.push(`${I.n} ยังไม่ได้ตีบวกเลยนี่ ลองดูไหม?`)}
 if(k==='eqshop'&&I)L.push(`${I.n} ใช้มานานแล้วสินะ ดูแลดีนะ`);
 if(k==='job'&&J&&me.c!=='nv')L.push(`${J}สินะ เส้นทางนี้เหมาะกับเธอดี`);
 if(k==='guild'&&typeof frList==='function'&&frList().length)L.push('มีเพื่อนร่วมทางแล้วนี่ ชวนไปล่าด้วยกันสิ');
 if(k==='kout'&&Array.isArray(me.jr)&&me.jr.length>=10)L.push('สมุดบันทึกของเธอหนาขึ้นทุกวันเลยนะคะ');
 if(k==='arena'&&(me.pvk|0)>0)L.push(`ชนะในลานมาแล้ว ${me.pvk|0} ครั้ง ไม่เบาเลยนะ`);
 return L}
const npcSayMem0=npcSay;
npcSay=function(n,t){try{if(me&&!n.fk&&R()<.4&&t-NPCB>=3800&&t-mapT0>=2500){const L=npcMem(n);if(L.length){NPCB=t;n._b=L[(R()*L.length)|0];n._bt=t;return}}}catch(e){}return npcSayMem0(n,t)};
const NTKG=[['วันนี้ลมเย็นสบายดีนะ','นั่นสิ เหมาะกับออกไปล่าเลย'],['ได้ยินไหม มีรูปปั้นใหม่กลางด่านพักแล้ว','ไปดูมาแล้ว สวยมากเลยล่ะ'],['ช่วงนี้มอนในป่าดุขึ้นนะ','งั้นต้องซื้อยาติดตัวไว้เยอะๆ'],
 ['เมื่อคืนฝันว่าเห็นผีเสื้อแสงจันทร์','ว่ากันว่ามันออกมาเฉพาะกลางคืนนะ'],['ขาดเงินอีกนิดจะได้ดาบใหม่แล้ว','อย่าลืมเก็บไว้ตีบวกด้วยล่ะ'],['เด็กสมัยนี้ตีบวกกันเก่งจัง','สมัยข้า +5 ก็ดีใจแล้ว'],
 ['เคยไปสวนผีเสื้อกลางป่าไหม','ไปแล้ว นั่งพักแป๊บเดียวหายเหนื่อยเลย'],['อยากไปเที่ยวโอเอซิสจัง','ทะเลทรายร้อนนะ พกยาฟ้าไปด้วย']];
function ntTopics(){const P=NTKG.slice(),bs=Array.isArray(me.jbs)?me.jbs:[];
 try{if(typeof oasCvOn==='function'&&oasCvOn())P.push(['ได้ยินว่าคาราวานซาฮีร์มาถึงโอเอซิสแล้ว','จริงเหรอ! ต้องรีบไปดูของหายาก'])}catch(e){}
 try{if(MAP.id==='field'&&duskK()>.3)P.push(['คืนนี้หิ่งห้อยเยอะจัง','ทุ่งลูมินาตอนกลางคืนสวยที่สุดเลย'])}catch(e){}
 if(new Date().getMonth()===11)P.push(['ปีนี้ต้นคริสต์มาสสวยกว่าทุกปีนะ','ใกล้ปีใหม่แล้ว ตื่นเต้นจัง']);
 if(bs.length)P.push([`รู้จัก ${me.n} ไหม?`,`คนที่ล้ม${bs[bs.length-1]}ได้น่ะเหรอ รู้สิ!`],[`${me.n} เก่งขึ้นทุกวันเลยนะ`,'นั่นสิ จำได้ว่าตอนมาใหม่ๆ ยังตัวเล็กอยู่เลย']);
 if(me.pet&&me.pet.rc)P.push(['เมื่อกี้เห็นคนจูงสัตว์เลี้ยงสีแปลกๆ ด้วย','ว่ากันว่าโอกาสเจอแค่ 1 ในร้อยเองนะ']);
 return P}
const NTK={nx:0,b:null};
function ntTick(){if(!me||!MAP||me.dead||!Array.isArray(NPCS)||NPCS.length<2)return;const t=now();if(NTK.b&&t>=NTK.b.at){const{n,s}=NTK.b;NTK.b=null;n._b=s;n._bt=t;n._hop=t;NPCB=t;return}
 if(NTK.b||t<NTK.nx||t-mapT0<4000)return;NTK.nx=t+25000+R()*20000;const near=NPCS.filter(n=>n&&!n.fk&&n.x!=null&&dist(me.x,me.y,n.x,n.y)<520);const pr=[];
 for(let i=0;i<near.length;i++)for(let j=i+1;j<near.length;j++)if(dist(near[i].x,near[i].y,near[j].x,near[j].y)<230&&!(near[i]._b&&t-near[i]._bt<3600)&&!(near[j]._b&&t-near[j]._bt<3600))pr.push([near[i],near[j]]);if(!pr.length){NTK.nx=t+3000;return}
 let[a,b]=pr[(R()*pr.length)|0];if(R()<.5)[a,b]=[b,a];const T=ntTopics(),c=T[(R()*T.length)|0];a._f=b.x<a.x?-1:1;b._f=a.x<b.x?-1:1;a._b=c[0];a._bt=t;a._hop=t;NPCB=t;NTK.b={n:b,s:c[1],at:t+2600}}
setInterval(ntTick,500);
/* longer NPC lines wrap to two lines instead of being cut */
function bubble2(s,x,y){g.font='13px Mitr,sans-serif';const mw=176;if(g.measureText(s).width<=mw)return bubble(s,x,y);
 let TK;try{TK=[...new Intl.Segmenter('th',{granularity:'word'}).segment(s)].map(x=>x.segment)}catch(e){TK=s.match(/.[\u0E31\u0E34-\u0E3A\u0E47-\u0E4E]*/g)||[s]}
 const L=[];let cur='';for(const ch of TK){if(g.measureText(cur+ch).width>mw&&cur){L.push(cur);cur=ch;if(L.length===2)break}else cur+=ch}
 if(L.length<2)L.push(cur);else if(cur&&L.join('').length<s.length){let t=L[1];while(g.measureText(t+'…').width>mw&&t.length>1)t=t.slice(0,-1);L[1]=t+'…'}
 const w=Math.max(...L.map(l=>g.measureText(l).width))+16;g.fillStyle='rgba(255,255,255,.95)';rr(x-w/2,y-40,w,38,9);g.beginPath();g.moveTo(x-5,y-2);g.lineTo(x+5,y-2);g.lineTo(x,y+5);g.fill();
 g.fillStyle='#1d2a44';g.textAlign='center';g.fillText(L[0].trim(),x,y-24);g.fillText(L[1].trim(),x,y-8)}
drawNpcBub=function(n,t){if(!n._b)return;const e=t-n._bt;if(e>3600){n._b='';return}g.save();g.globalAlpha=e<180?e/180:e>3200?(3600-e)/400:1;bubble2(n._b,n.x,n.y-96);g.restore()};
