/* ===== v0.9.937 ตะเกียงดวงใจลูมินา — a lantern that grows with its owner.
   Found (once): the unsigned letter nm_m1 has arrived, then stand still 6 s in the forest butterfly garden while the light butterflies are out (spNight).
   me.ln {s stage 1–5, t found at, n name engraved, cd next life-save (Date.now), off hidden, u times it saved you}. Stages rise by themselves (lnTick) when every line of lnNeed(next) is done:
   everything is read from data the game already keeps (bosses me.jbs, maps me.jmp, kills cn.k, story me.sq.c, days me.jdy.n, friend or pet closeness, helped hunts me.ah.h).
   Boss numbers must stay reachable: MT has 11 boss kinds, one only in December (t298 checks this).
   Bonus via eqBonus (LNB). Stage 5: a fatal hit leaves you at 30% HP + 3 s immune, once every 30 min; never in the arena or the endless tower. hurtMe calls lnSave(D) before die().
   Look: lnDraw(stage,t) floats behind the shoulder (lnFloat in the drawPlayer wrapper); net field ln = stage. GM: lnup / lnrs. ===== */
const LNN=['','ริบหรี่','อบอุ่น','สว่างไสว','เจิดจ้า','นิรันดร์'],LNB=[null,{},{hpP:2},{hpP:3,mvs:2},{hpP:4,mvs:3},{hpP:5,mvs:4}],LNCD=18e5;
const LNC=[null,'170,190,230','255,190,110','255,214,120','255,226,140','255,240,190'];
const lnS=()=>{const L=me&&me.ln;return L&&typeof L==='object'?cl(L.s|0,0,5):0};
const lnSan=o=>{if(!o||typeof o!=='object'||Array.isArray(o)||!(cl(o.s|0,0,5)>0))return null;return{s:cl(o.s|0,1,5),t:+o.t||0,n:clip(o.n||'',14),cd:Math.min(+o.cd||0,Date.now()+LNCD),off:o.off?1:0,u:cl(o.u|0,0,99999)}};
const lnOut=()=>me&&me.ln&&!me.ln.off?lnS():0;
function lnNeed(k){const cn=me.cn||{},b=Array.isArray(me.jbs)?me.jbs.length:0,m=Array.isArray(me.jmp)?me.jmp.length:0,q=Math.max(0,(me.sq?me.sq.c|0:1)-1),d=me.jdy?me.jdy.n|0:1,fr=(typeof frList==='function'&&frList().length)||(me.pet&&(me.pet.cl|0)>=500)||(me.ah&&(me.ah.h|0)>0)?1:0;
 return k===2?[['ล้มบอสไม่ซ้ำกัน',b,2],['ไปเยือนแมพ',m,5]]:k===3?[['ล้มบอสไม่ซ้ำกัน',b,4],['จบเนื้อเรื่องลูมินา (บท)',q,2],['ไปเยือนแมพ',m,7]]:k===4?[['ล้มมอนสเตอร์',cn.k|0,3000],['วันที่ผจญภัย',d,7],['มีเพื่อน · ช่วยคนที่ถูกล่า · หรือสัตว์เลี้ยงสนิท 500',fr,1]]:k===5?[['ล้มบอสไม่ซ้ำกัน',b,6],['จบเนื้อเรื่องลูมินา (บท)',q,5],['วันที่ผจญภัย',d,21]]:[]}
const lnOk=k=>k<=5&&lnNeed(k).every(e=>e[1]>=e[2]);
let lnSt=0,lnSx=0,lnSy=0,lnHint=0;
function lnGive(){if(me.ln&&me.ln.s)return false;me.ln={s:1,t:Date.now(),n:clip(me.n,14),cd:0,off:0,u:0};me._eb=null;sfx('jlvl');addFx('ring',me.x,me.y,0,0,1200,{r:90,c:'#ffe9a0'});for(let i=0;i<26;i++)addFx('pt',me.x,me.y-60,(R()-.5)*150,-R()*170,1300,{c:i%2?'#ffe9a0':'#9fb4ff'});
 bBanner('🏮 ตะเกียงดวงใจลูมินา','ผีเสื้อแสงตัวหนึ่งบินเข้ามาในมือ… แล้วกลายเป็นแสง','#ffe9a0');jrAdd('f','ได้ถือตะเกียงดวงใจลูมินา','แสงยังริบหรี่อยู่เลย… แต่อุ่นดีจัง',1);sys('🏮 ได้ตะเกียงดวงใจลูมินา! ดูได้ที่ ☰ → ตะเกียง');save(true);netTick(true);return true}
function lnGrow(){const L=me.ln;if(!L||L.s>=5)return;L.s++;me._eb=null;fixHp();sfx('mvp');shake=Math.max(shake,3);addFx('ring',me.x,me.y,0,0,1100,{r:110,c:'#ffe9a0'});for(let i=0;i<30;i++)addFx('pt',me.x,me.y-50,(R()-.5)*240,-R()*240,1200,{c:['#fff6d0','#ffd86a','#9fb4ff'][i%3]});
 bBanner(`🏮 ตะเกียงสว่างขึ้น · ${LNN[L.s]}`,L.s===5?'แสงจะไม่ยอมให้คุณล้มง่ายๆ อีกแล้ว':'ทุกก้าวที่เดินมา อยู่ในแสงดวงนี้','#ffe9a0');jrAdd('f',`ตะเกียงดวงใจ ขั้น ${L.s} · ${LNN[L.s]}`,L.s===5?'แสงที่ไม่มีวันดับ':'',1);if(L.s===5)gsPush('lantern');save(true);netTick(true)}
function lnTick(){if(!me||!MAP||me.dead)return;const t=now();if(me.ln&&me.ln.s){if(lnOk(me.ln.s+1))lnGrow();return}
 if(!(me.nml&&me.nml.n&&me.nml.n.m1)||!MAP.garden||!inGarden(me.x,me.y)||!spNight()){lnSt=0;lnHint=0;return}
 if(!lnSt||dist(me.x,me.y,lnSx,lnSy)>6||me.at||me.cast){lnSt=t;lnSx=me.x;lnSy=me.y;lnHint=0;return}
 if(t-lnSt>2200&&!lnHint){lnHint=1;addFx('txt',me.x,me.y-110,0,0,2600,{s:'…ผีเสื้อตัวหนึ่งกำลังมองคุณอยู่',c:'#cfd8ff'})}
 if(t-lnSt>6000)lnGive()}
setInterval(()=>{try{lnTick()}catch(e){}},700);
function lnSave(D){const L=me.ln;if(!L||L.s<5||Date.now()<(+L.cd||0)||!MAP||MAP.arena||MAP.endless)return false;L.cd=Date.now()+LNCD;L.u=(L.u|0)+1;me.hp=Math.max(1,Math.round(D.mhp*.3));me.lfInv=Math.max(me.lfInv||0,now()+3000);
 num(me.x,me.y-70,'🏮','#ffe9a0',1.6);addFx('txt',me.x,me.y-112,0,0,2200,{s:'แสงไม่ยอมดับ!',c:'#ffe9a0'});addFx('ring',me.x,me.y,0,0,900,{r:130,c:'#ffe9a0'});for(let i=0;i<34;i++)addFx('pt',me.x,me.y-30,(R()-.5)*320,-R()*260,1200,{c:i%2?'#fff6d0':'#9fb4ff'});sfx('mvp');shake=Math.max(shake,7);if(L.u===1)jrAdd('f','ตะเกียงช่วยชีวิตไว้ครั้งแรก','ในวินาทีที่คิดว่าจบแล้ว แสงกลับสว่างขึ้น',1);save(true);return true}
/* ---------- art: origin = middle of the glass, about 36 units high ---------- */
function lnBf(t,s,c1,c2){const f=.45+.55*Math.abs(Math.sin(t/170));g.save();g.scale(s,s);for(const k of[-1,1]){g.save();g.scale(k*f,1);g.beginPath();g.moveTo(0,0);g.bezierCurveTo(2,-7,8.6,-7.4,7.6,-2);g.bezierCurveTo(7,1,3,1.4,0,0);g.closePath();g.fillStyle=c1;g.fill();g.beginPath();g.moveTo(0,.4);g.bezierCurveTo(4,.6,6,3.4,4,5.4);g.bezierCurveTo(2,6.4,.6,3,0,.4);g.closePath();g.fillStyle=c2;g.fill();g.restore()}g.fillStyle='#5a5078';g.beginPath();g.ellipse(0,.6,.6,3,0,0,7);g.fill();g.restore()}
const LNM=[null,['#8a8f9c','#5b606e'],['#c08a4a','#8a5a2a'],['#e8b84a','#b07a1e'],['#f4cf62','#c8922a'],['#fff0b8','#e0b04a']];
function lnDraw(s,t){const M=LNM[s],hi=M[0],lo=M[1],rgb=LNC[s],p=.5+.5*Math.sin(t/(s===1?210:520)),glow=GFX>0;g.save();g.lineJoin='round';g.lineCap='round';
 if(glow)cGlow(0,0,16+s*7+p*2,rgb,(.2+s*.07)*(s===1?.55+.45*p:1));
 if(s>=5&&glow){g.save();g.rotate(t/3800);g.fillStyle=`rgba(${rgb},.2)`;for(let i=0;i<8;i++){g.rotate(Math.PI/4);g.beginPath();g.moveTo(-1.8,-15);g.lineTo(0,-29-(i%2)*5);g.lineTo(1.8,-15);g.closePath();g.fill()}g.restore()}
 if(s>=4)for(const k of[-1,1]){g.save();g.translate(k*9,-1);g.scale(k,1);g.rotate(-.12+.1*Math.sin(t/420));for(let i=0;i<3;i++){g.save();g.rotate(-.55+i*.42);g.beginPath();g.moveTo(0,1.6);g.quadraticCurveTo(6,-3.4,13.5-i*2.4,-1.2);g.quadraticCurveTo(7,3.4,0,1.6);g.closePath();cF(s>=5?'#fffaf0':'#ffe7a8',0,-3,13,3);g.restore()}g.restore()}
 /* hook + chain */g.strokeStyle='#4a3a2a';g.lineWidth=2.5;g.beginPath();g.arc(0,-18.6,3.3,2.7,6.72);g.stroke();g.strokeStyle=hi;g.lineWidth=1.3;g.stroke();
 /* glass */const Gp=()=>{g.beginPath();g.moveTo(-6.4,-9);g.quadraticCurveTo(-9.8,0,-6.8,8.6);g.lineTo(6.8,8.6);g.quadraticCurveTo(9.8,0,6.4,-9);g.closePath()};Gp();const q=g.createRadialGradient(0,0,1,0,0,11);q.addColorStop(0,s===1?`rgba(${rgb},.6)`:'rgba(255,253,240,.95)');q.addColorStop(1,`rgba(${rgb},${s===1?.22:.5})`);g.fillStyle=q;g.fill();g.strokeStyle='#4a3a2a';g.lineWidth=1.1;g.stroke();
 g.save();Gp();g.clip();g.translate(Math.sin(t/760)*1.5,Math.cos(t/600)*1.8);if(glow)cGlow(0,0,8,s===1?rgb:'255,255,255',.75);lnBf(t,s===1?.62:.8,s===1?'#a9b6dc':s>=4?'#8fa8ff':'#7f95f0',s===1?'#8b98c4':s>=4?'#c3b2ff':'#a9b8ff');g.restore();
 /* ribs */g.strokeStyle='#4a3a2a';g.lineWidth=2;for(const k of[-1,1]){g.beginPath();g.moveTo(k*6.6,-9);g.quadraticCurveTo(k*9.8,0,k*7,8.8);g.stroke()}g.strokeStyle=hi;g.lineWidth=1;for(const k of[-1,1]){g.beginPath();g.moveTo(k*6.6,-9);g.quadraticCurveTo(k*9.8,0,k*7,8.8);g.stroke()}
 if(s===1){g.strokeStyle='rgba(255,255,255,.7)';g.lineWidth=.5;g.beginPath();g.moveTo(3,-7);g.lineTo(1.6,-4);g.lineTo(3.4,-1.8);g.lineTo(2.4,.6);g.stroke()}
 /* roof + base */g.beginPath();g.moveTo(-8.6,-9);g.quadraticCurveTo(-5,-11,-3.4,-15.4);g.lineTo(3.4,-15.4);g.quadraticCurveTo(5,-11,8.6,-9);g.closePath();cF(hi,-8,-15,8,-8);cP(-8.8,-10,17.6,2.4,1);cF(lo,-8.8,-10,8.8,-7.6);cP(-8.2,8,16.4,2.8,1.1);cF(hi,-8,8,8,11);cP(-5.4,10.6,10.8,2.2,1);cF(lo,-5,10,5,13);
 if(s>=3){for(const k of[-1,1]){g.beginPath();g.moveTo(k*7.4,8.6);g.quadraticCurveTo(k*12.6,6.6,k*11.6,1.6);g.quadraticCurveTo(k*8,3.6,k*7.4,8.6);g.closePath();cF('#9ccf7a',Math.min(k*7,k*12),1,Math.max(k*7,k*12),9)}g.beginPath();g.arc(0,9.4,1.5,0,7);cF('#ff9ab8',-1.5,8,1.5,11)}
 if(s>=5){g.beginPath();g.moveTo(-4.4,-15);g.lineTo(-5.4,-20);g.lineTo(-2.2,-17.6);g.lineTo(0,-22.4);g.lineTo(2.2,-17.6);g.lineTo(5.4,-20);g.lineTo(4.4,-15);g.closePath();cF('#ffe08a',-5,-22,5,-15);g.beginPath();g.arc(0,-16.6,1.2,0,7);cF('#8fd8ff',-1,-18,1,-15)}
 if(glow&&s>=2)for(let i=0;i<s;i++){const k=((t/(1500+i*160))+i*.37)%1,x=Math.sin(i*2.4+t/900)*(8+s*1.6);g.globalAlpha=(1-k)*.9;g.fillStyle=i%2?'#fff6d0':`rgb(${rgb})`;g.beginPath();g.arc(x,8-k*32,.6+(1-k)*.8,0,7);g.fill()}g.globalAlpha=1;
 if(s>=5&&glow)for(let i=0;i<2;i++){const a=t/1100+i*3.14;g.save();g.translate(Math.cos(a)*19,-2+Math.sin(a)*8);lnBf(t+i*300,.42,'#ffe9a0','#fff6d8');g.restore()}
 g.restore()}
/* floats behind the shoulder; follows with a small lag */
const LNP=new WeakMap();
function lnFloat(o,x,y,t,s,key){let P=key&&LNP.get(key);const f=o.f||1,tx=x-f*30,ty=y-60;if(!P||Math.hypot(P.x-tx,P.y-ty)>260){P={x:tx,y:ty,t};if(key)LNP.set(key,P)}else{const k=1-Math.exp(-Math.min(80,Math.max(0,t-P.t))/170);P.x+=(tx-P.x)*k;P.y+=(ty-P.y)*k;P.t=t}
 g.save();g.translate(P.x,P.y+Math.sin(t/620)*3.4);g.rotate(cl((tx-P.x)*-.006,-.3,.3)+Math.sin(t/800)*.05);g.scale(.86,.86);lnDraw(s,t);g.restore()}
{const _p=drawPlayer;drawPlayer=function(o,x,y,t,mine){const r=_p(o,x,y,t,mine);if(o&&!o.__w&&!o.dead&&!o.lfk){const s=mine?lnOut():cl(o.ln|0,0,5);if(s)try{lnFloat(o,x,y,t,s,mine?me:o.lnk)}catch(e){}}return r}}
/* ---------- window ---------- */
let LNRAF=0;
function lnUI(){if(!me)return;const L=me.ln,s=lnS();if(!s){openDlg('🏮 ตะเกียง','<p class="note" style="text-align:center;margin:26px 0">ยังไม่มีแสงอยู่ในมือ…<br>บางทีจดหมายที่ไม่ลงชื่ออาจบอกใบ้ไว้</p>',null,'ln');return}
 const nx=s<5?lnNeed(s+1):[],left=Math.max(0,(+L.cd||0)-Date.now()),B=LNB[s];
 openDlg('🏮 ตะเกียงดวงใจลูมินา',`<div style="background:radial-gradient(circle at 50% 42%,#3a4488,#141a40 72%);border-radius:14px;padding:8px 10px 12px;text-align:center;color:#fff3cf"><canvas id="lnCv" width="440" height="330" style="width:220px;height:165px;display:block;margin:0 auto;-webkit-mask:radial-gradient(closest-side,#000 62%,transparent);mask:radial-gradient(closest-side,#000 62%,transparent)"></canvas><b style="font-size:18px">ขั้น ${s} · ${LNN[s]}</b><div style="display:flex;justify-content:center;gap:7px;margin:6px 0 8px">${[1,2,3,4,5].map(i=>`<i style="width:11px;height:11px;border-radius:50%;background:${i<=s?'#ffd86a':'rgba(255,255,255,.18)'};${i<=s?'box-shadow:0 0 8px #ffd86a':''}"></i>`).join('')}</div><div style="font:500 14px Mali,Mitr,sans-serif;color:#e8d9a8">สลักไว้ว่า “${esc(L.n)}”<br>${L.t?jrDate(L.t):''}</div></div>
 <p style="margin:10px 0 4px"><b>พลังตอนนี้</b></p><div class="mlBox" style="padding:9px 12px;margin:0;white-space:normal">${B.hpP?`HP สูงสุด +${B.hpP}%${B.mvs?` · ความเร็วเดิน +${B.mvs}%`:''}`:'ให้แสงสว่างอยู่ข้างตัว'}${s>=5?`<br>🕯️ แสงไม่ยอมดับ: เมื่อกำลังจะตาย ฟื้นที่ HP 30% และอมตะ 3 วินาที · ${left?`พร้อมในอีก ${Math.ceil(left/6e4)} นาที`:'<b style="color:#1a7a3a">พร้อมแล้ว</b>'}<br><small>ทุก 30 นาที · ใช้ในลานประลองและหอคอยไร้สิ้นสุดไม่ได้${L.u?` · ช่วยไว้แล้ว ${L.u} ครั้ง`:''}</small>`:''}</div>
 ${nx.length?`<p style="margin:12px 0 4px"><b>ทำให้สว่างขึ้นเป็น “${LNN[s+1]}”</b></p>${nx.map(([n,c,m])=>{const k=Math.min(1,c/m);return`<div style="margin:7px 0"><div style="display:flex;justify-content:space-between;gap:8px;font-size:13px"><span>${k>=1?'✅':'▫️'} ${n}</span><b>${Math.min(c,m).toLocaleString()}/${m.toLocaleString()}</b></div><div style="height:7px;border-radius:5px;background:#e4e9f6;overflow:hidden;margin-top:3px"><div style="height:100%;width:${k*100}%;background:${k>=1?'#5fb35f':'#f0b432'}"></div></div></div>`}).join('')}`:'<p class="note" style="text-align:center">แสงดวงนี้สว่างเต็มที่แล้ว ขอบคุณที่ถือมันมาไกลขนาดนี้</p>'}
 <div class="ia"><button data-lnoff="1" style="flex:1">${L.off?'🏮 แสดงตะเกียงข้างตัว':'🙈 ซ่อนตะเกียง (พลังยังอยู่)'}</button></div>`,null,'ln');
 const b=document.querySelector('#dB [data-lnoff]');if(b)b.onclick=()=>{L.off=L.off?0:1;save(true);netTick(true);lnUI()};
 cancelAnimationFrame(LNRAF);const loop=()=>{const c=document.getElementById('lnCv');if(!c||dlgKind!=='ln')return;const q=c.getContext('2d'),og=g;q.setTransform(1,0,0,1,0,0);q.clearRect(0,0,440,330);q.setTransform(5.2,0,0,5.2,220,176);g=q;try{lnDraw(s,now())}catch(e){}finally{g=og}LNRAF=requestAnimationFrame(loop)};loop()}
function lnGm(a){if(a==='lnrs'){me.ln=null;me._eb=null;fixHp();save(true);return'ลบตะเกียงแล้ว'}if(!lnS())lnGive();else if(me.ln.s<5)lnGrow();else{me.ln.cd=0;return'ขั้น 5 แล้ว · รีเซ็ตเวลารอช่วยชีวิตให้แล้ว'}return`ตะเกียงขั้น ${me.ln.s} · ${LNN[me.ln.s]}`}
/* ---------- news to everyone online: [id, kind, time]; only known kinds are shown, the text is written on the receiving side ---------- */
let GSH=null;const GSS=new Map(),GSK={asani:n=>`⚡ ${n} ล้มอสนีกาฬได้!`,lantern:n=>`🏮 ตะเกียงดวงใจของ ${n} สว่างเป็นนิรันดร์แล้ว`};
function gsPush(k){GSH={e:[(R()*1e9)|0,k,Date.now()],t:now()};try{globPush()}catch(e){}}
const gsOut=()=>GSH&&now()-GSH.t<30000?GSH.e:0;
function gsIngest(peer,pr){const e=pr&&pr.gs;if(!Array.isArray(e)||!Object.prototype.hasOwnProperty.call(GSK,e[1])||GSS.get(peer)===e[0])return;GSS.set(peer,e[0]);if(GSS.size>300)GSS.delete(GSS.keys().next().value);if(!me||Math.abs(Date.now()-(+e[2]||0))>120000)return;const s=GSK[e[1]](clip(pr.n,14));logAdd(`<span class="j">📢 ${esc(s)}</span>`);toast('📢 '+s)}
