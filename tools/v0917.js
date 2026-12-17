
/* ===== v0.9.17: New Year 2027 — login calendar (20 Dec – 7 Jan, 14 login days), firework wings, title, firecrackers, EXP x2 ticket, EXP-curve mail ===== */
WNG.fwk={au:'255,205,130',n:'ปีกพลุปีใหม่',fl:(t,mv)=>Math.sin(t/(mv?150:330))*(mv?.4:.28),
 draw(t,far){
  wBird(t,(k,x,y,a,len,i)=>{g.save();g.translate(x,y);g.rotate(a+1.5708);const L=len*(1+.04*Math.sin(t/300+i));
   const c0=k==='p'?(far?'#4a3ab8':'#6a56f0'):k==='s'?(far?'#6a3aa8':'#9a50e0'):(far?'#3a3090':'#5040c0'),c1=far?'#221a60':'#2c2280';
   wFeather(L,k==='p'?10:k==='s'?9:7,c0,c1,k==='c'?c0:'#ffd36a','rgba(255,215,120,.55)');
   if(k==='p'&&i%2===0){g.fillStyle='rgba(255,240,200,.95)';g.beginPath();g.arc(0,-L*.55,1.3,0,7);g.fill()}g.restore()});
  for(let i=0;i<7;i++){const a=i*1.7+.4,r=14+((i*37)%26),x=Math.cos(a)*r*.9+14,y=-Math.abs(Math.sin(a))*r-8,tw=.5+.5*Math.sin(t/140+i*2);g.fillStyle=`rgba(255,${200+i*7},${150+i*10},${.35+.6*tw})`;g.beginPath();g.arc(x,y,1+tw*1.3,0,7);g.fill()}
  for(const[bx,by,off,rgb]of[[46,-58,0,'255,210,90'],[30,-80,.5,'255,120,190'],[58,-30,.25,'120,220,255']]){const p=((t/1885)+off)%1;if(p>.8)continue;const q=p/.8,R0=4+q*16,al=(1-q)*.95;g.save();g.translate(bx,by);g.globalCompositeOperation='lighter';
   for(let k2=0;k2<10;k2++){const a=k2/10*6.283;g.strokeStyle=`rgba(${rgb},${al})`;g.lineWidth=1.6;g.beginPath();g.moveTo(Math.cos(a)*R0*.45,Math.sin(a)*R0*.45);g.lineTo(Math.cos(a)*R0,Math.sin(a)*R0);g.stroke();
    g.fillStyle=`rgba(255,255,235,${al})`;g.beginPath();g.arc(Math.cos(a)*R0,Math.sin(a)*R0,1.2,0,7);g.fill()}
   g.fillStyle=`rgba(255,250,220,${al*.9})`;g.beginPath();g.arc(0,0,2.2*(1-q)+.5,0,7);g.fill();g.restore()}}};
WEV.wn='fwk';if(!EVS.includes('wn'))EVS.push('wn');
Object.assign(IT,{
 wfw:{n:'ปีกพลุปีใหม่',k:'eq',sl:'eye',ic:'pwing',ev:'wn',c:'#ffd36a',dex:2,agi:1,cs:0,w:20,s:1000,uq:1,nt:1,d:'รางวัลปฏิทินปีใหม่ 2027 · ปีกขนนกยามค่ำคืน ปลายขนสีทอง มีพลุเล็ก ๆ แตกที่ปลายปีก · ผูกกับตัวละคร'},
 nyfw:{n:'ประทัดปีใหม่',k:'use',ic:'xm',xi:'nyfw',c:'#e5484d',w:0,b:0,s:1,d:'จุดพลุเหนือหัว ทุกคนรอบตัวเห็นด้วย 🎆'},
 nyexp:{n:'บัตร EXP x2 (1 ชม.)',k:'use',ic:'xm',xi:'nyxp',c:'#ffd36a',w:0,b:0,s:1,d:'ใช้แล้วได้ EXP และ Job EXP สองเท่า 1 ชั่วโมง (นับเวลาจริง ใช้ซ้ำแล้วเวลาต่อกัน)'}});
const NYR=[['red',20],['z',5000],['nyfw',5],['orange',10],['nyfw',5,'ฉายา'],['blue',10],['z',10000],['nyfw',10],['nyexp',1],['smithc',2],['orange',20],['z',20000],['nyexp',1],['wfw',1]];
const NYIC={red:'🧪',orange:'🧪',blue:'🫧',z:'💰',nyfw:'🧨',nyexp:'⭐',smithc:'🛡️',wfw:'🎆'};
function nyOn(){if(window.__nyForce!=null)return!!window.__nyForce;const d=new Date(gmNow()),m=d.getMonth(),day=d.getDate();return(m===11&&day>=20)||(m===0&&day<=7)}
function nySeason(){const d=new Date(gmNow());return d.getMonth()===11?d.getFullYear()+1:d.getFullYear()}
function nyToday(){const d=new Date(gmNow());return d.getFullYear()+'-'+(d.getMonth()+1)+'-'+d.getDate()}
function nySt(){const y=nySeason();if(!me.nyc||me.nyc.y!==y)me.nyc={y,n:0,d:''};return me.nyc}
const nyCan=()=>!!me&&!me.gm&&nyOn()&&nySt().n<14&&nySt().d!==nyToday();
function nyRwTxt(r){return r[0]==='z'?r[1].toLocaleString()+'z':IT[r[0]].n+(r[1]>1?' x'+r[1]:'')}
function nyClaim(){if(!nyCan())return;const S=nySt(),r=NYR[S.n],day=S.n+1;
 if(r[0]==='z')me.z+=r[1];else if(!addItem(r[0],r[1])){toast('กระเป๋าหนักเกินไป ลองเก็บของก่อนแล้วกดรับใหม่');return}
 S.n=day;S.d=nyToday();cnt('nyd');sfx('mvp');pushFx('nyfw',me.x,me.y,0,0,(Math.random()*1e6)|0);
 logAdd(`<span class="j">🎆 ปฏิทินปีใหม่ วันที่ ${day}: ได้ ${esc(nyRwTxt(r))}</span>`);if(day===5)toast('ปลดล็อกฉายา "ผู้ต้อนรับปี 2027"! ตั้งได้ที่ ☰ → ความสำเร็จ');if(day===14)toast('ได้ปีกพลุปีใหม่! ใส่ได้ที่ช่องตา 🎆');
 achCheck();save(true);renderBar();nyUI()}
function nyUI(){if(!me)return;const on=nyOn(),S=nySt(),can=nyCan(),y=S.y;
 const cells=NYR.map((r,i)=>{const d=i+1,got=d<=S.n,today=can&&d===S.n+1,big=d===5||d===10,last=d===14;
  return`<div style="position:relative;border-radius:10px;padding:5px 2px 4px;text-align:center;background:${last?'linear-gradient(160deg,#5b3bd6,#c04ad0)':big?'linear-gradient(160deg,#9a6a12,#d8a43a)':'#f7f1e4'};color:${last||big?'#fff':'#3a2c14'};border:${today?'2.5px solid #ff9a1a':'1px solid rgba(160,120,40,.3)'};${today?'box-shadow:0 0 0 3px rgba(255,170,40,.25);':''}${last?'grid-column:span 2;':''}${got?'opacity:.5;':''}">
  <div style="font-size:10px;font-weight:600;color:${last||big?'#fff3c8':'#a0742a'}">วัน ${d}</div><div style="font-size:${last?26:19}px;line-height:1.2">${r[2]?'🏷️':NYIC[r[0]]||'🎁'}</div><div style="font-size:9.5px;line-height:1.15">${esc(r[2]?'ฉายา + '+nyRwTxt(r):nyRwTxt(r))}</div>${got?'<div style="position:absolute;right:3px;top:1px;color:#1f9a3e;font-size:13px;font-weight:700">✓</div>':''}</div>`}).join('');
 const st=!on?'อีเวนต์เปิด 20 ธ.ค. – 7 ม.ค.':S.n>=14?'รับครบ 14 วันแล้ว สวัสดีปีใหม่! 🎉':can?`วันนี้: <b>${esc(NYR[S.n][2]?'ฉายา "ผู้ต้อนรับปี 2027"':nyRwTxt(NYR[S.n]))}</b>`:'รับของวันนี้แล้ว พรุ่งนี้มาใหม่นะ';
 openDlg(`🎆 ปฏิทินปีใหม่ ${y}`,`<p class="note" style="margin:0 0 8px">ล็อกอินครบ 14 วันรับ <b>ปีกพลุปีใหม่</b> · วันที่ 5 ได้ฉายา · วันที่ 10 ได้ผลึกช่างตี (กันตีบวกแตก) · นับวันที่เข้าเกม ขาดได้ 5 วันก็ยังได้ครบ</p>
 <div style="display:grid;grid-template-columns:repeat(5,1fr);gap:5px">${cells}</div>
 <div style="margin-top:10px;display:flex;gap:8px;align-items:center"><div style="flex:1;font-size:12px">รับแล้ว <b class="gold">${S.n}/14</b> วัน · ${st}</div><button class="big" data-nyc="1" ${can?'':'disabled'} style="flex:none;width:auto;padding:0 16px">รับรางวัล</button></div>`,null,'ny')}
function nyBar(){if(!me)return;const sd=document.getElementById('side');if(!sd)return;let e=document.getElementById('nyI');const on=nyOn()&&!me.gm;
 if(!on){if(e)e.remove()}else{if(!e){e=document.createElement('div');e.id='nyI';e.className='chip';e.onclick=ev=>{ev.stopPropagation();nyUI()};sd.insertBefore(e,document.getElementById('mlI')||sd.firstChild)}
  const can=nyCan(),h=`🎆 ปีใหม่ ${nySt().n}/14${can?' <b style="background:#ff4a5a;color:#fff;border-radius:9px;padding:0 6px;font-size:11px">รับได้</b>':''}`;if(e.innerHTML!==h)e.innerHTML=h;
  if(can&&!nyBar.told){nyBar.told=1;sys('🎆 ปฏิทินปีใหม่: วันนี้รับรางวัลได้แล้ว กดปุ่ม 🎆 ด้านข้าง')}}
 let x=document.getElementById('xpI');const left=(+me.xpbU||0)-Date.now();
 if(left>0){if(!x){x=document.createElement('div');x.id='xpI';x.className='chip';sd.insertBefore(x,document.getElementById('mlI')||sd.firstChild)}const h=`⭐ EXP x2 · ${Math.ceil(left/60000)} นาที`;if(x.textContent!==h)x.textContent=h}else if(x)x.remove();
 if(me.lv>20&&!me.gm&&!(me.cn&&me.cn.m915)){me.cn=me.cn||{};me.cn.m915=1;mailAdd({id:'exp0915',ic:'📈',t:'ปรับสูตร EXP ใหม่ (v0.9.15)',s:'ตั้งแต่ Lv 20 ขึ้นไป หลอด EXP ยาวขึ้นตามลำดับ เพื่อให้การเก็บเลเวลช่วงปลายมีความหมายมากขึ้น เลเวลและ EXP ที่มีอยู่ไม่หายไปไหน แค่เปอร์เซ็นต์จะดูลดลง · ตีมอนที่เลเวลใกล้ตัวได้ EXP เต็ม ต่ำกว่าตัวเองเกิน 10 เลเวลจะได้น้อยลง · ขอบคุณที่เล่นด้วยกันนะ รับของชดเชยเล็ก ๆ ด้านล่างได้เลย',it:[['nyexp',2],['smithc',1]],exp:Date.now()+30*86400000})}}
function nyUse(x,id){if(id==='nyfw'){delItem(x,1);pushFx('nyfw',me.x,me.y,0,0,(Math.random()*1e6)|0);cnt('nyf')}
 else{delItem(x,1);me.xpbU=Math.max(Date.now(),+me.xpbU||0)+3600000;sfx('buff');toast(`EXP x2 ถึงอีก ${Math.ceil((me.xpbU-Date.now())/60000)} นาที`)}
 save(true);renderBar();nyBar()}
function nyBurst(x,y,seed){const rnd=wSR((seed|0)%2147483646+1),P=['255,210,90','255,120,190','120,220,255','190,140,255','255,160,80','150,255,170'];
 for(let i=0;i<3;i++){const dx=(rnd()-.5)*260,dy=-230-rnd()*170,rgb=P[(rnd()*P.length)|0],at=now()+i*280;
  bfq.push({at,fn:()=>{const X=x+dx,Y=y+dy;VFX('shards',X,Y,0,0,1500,{r:90,n:28,rgb,sz:4,grav:.4,lift:0});VFX('motes',X,Y,0,0,1500,{r:75,n:16,shape:'spark',rgb,up:20});VFX('flash',X,Y,0,0,200,{rgb,a:.04});if(me&&dist(me.x,me.y,x,y)<900)sfxAt('buff',X,Y,.6)}})}}
