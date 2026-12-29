/* ===== v0.99622 skill forks: a skill at its top level can go one of two ways; round 1 = the smith line (cart swing, ground hammer, arm cannon).
   me.fk {skill: 1|2} · me.fkr = times the choices were cleared at the job master (first time free, then the price of a skill reset).
   A way works only while the player's own skill is at its top level (a copied skill has none). Nothing chosen = the skill as it always was.
   FK[skill].w[way-1]: n name, d(l) text, g the word on its picture (FKG), ct cast ms, ac cooldown factor, x(m,l) what it does. All numbers live in FKN;
   measured with tests/t419_balance.py against the skill without a way (one boss / five monsters): each way wins one of the two, sums within 10 % (the hammer pays for its hold with damage).
   Another line later: add its skills to FK and its two ready-made sets to FKSET. ===== */
const FKN={crv:{r:142,k:.9,k1:1.6,push:90},hmf:{k:.8,rt:5000,k2:.7,gap:360},acn:{ct:1200,k:1.4,r:60,k3:.37,gap:150,near:150}};
const FKG={m:'หลายตัว',s:'ตัวเดียว',c:'คุมมอน',d:'เน้นแรง'};
const FK={
 crv:{st:'ขั้น 1',w:[
  {n:'กวาดวง',g:'m',d:l=>`วงกว้างขึ้นครึ่งหนึ่ง โดนตัวละ ${Math.round((150+15*l)*FKN.crv.k)}%`,x(m,l){pushFx('crv',m.rx,m.ry,0,0,0,1);aoe(m.rx,m.ry,FKN.crv.r,q=>pd(q,(150+15*l)*FKN.crv.k),380,null,20)}},
  {n:'พุ่งชน',g:'s',d:l=>`พุ่งชนตัวเดียว ${Math.round((150+15*l)*FKN.crv.k1)}% และกระเด็น (บอสไม่กระเด็น)`,x(m,l){const d=pd(m,(150+15*l)*FKN.crv.k1);pushFx('crv',m.rx,m.ry,me.x,me.y,0,2);if(d>0){pushFx('n',0,0,m.rx,m.ry-MT[m.t].r,d,14);dealt(m,d,0,4,FKN.crv.push)}}}]},
 hmf:{st:'ขั้น 2',w:[
  {n:'ตรึงแผ่นดิน',g:'c',d:l=>`ทุบรอบตัว ${Math.round((150+30*l)*FKN.hmf.k)}% ตรึงมอน ${FKN.hmf.rt/1000} วิ (บอสไม่ติด)`,x(m,l){pushFx('hmf',me.x,me.y,0,0,0,1);aoe(me.x,me.y,110,q=>pd(q,(150+30*l)*FKN.hmf.k),160,()=>[2,FKN.hmf.rt])}},
  {n:'แผ่นดินซ้อน',g:'d',d:l=>`ทุบรอบตัว 2 ครั้ง ครั้งละ ${Math.round((150+30*l)*FKN.hmf.k2)}% ไม่ตรึงมอน`,x(m,l){const f=c=>{pushFx('hmf',me.x,me.y,0,0,0,c);aoe(me.x,me.y,110,q=>pd(q,(150+30*l)*FKN.hmf.k2),160)};f(2);fkLater(FKN.hmf.gap,()=>{me.atkA=now();f(3)})}}]},
 acn:{st:'ขั้น 3',w:[
  {n:'ปืนหนัก',g:'s',ct:FKN.acn.ct,d:l=>`ร่ายนานขึ้น ยิงนัดเดียว ${Math.round((600+100*l)*FKN.acn.k)}% วงระเบิดแคบลง`,x(m,l){pushFx('acn',me.x,me.y-30,m.rx,m.ry-MT[m.t].r,0,1);aoe(m.rx,m.ry,FKN.acn.r,q=>pd(q,(600+100*l)*FKN.acn.k),320)}},
  {n:'ปืนรัว',g:'m',ct:0,d:l=>`ไม่ต้องร่าย ยิง 3 นัด นัดละ ${Math.round((600+100*l)*FKN.acn.k3)}% นัดต่อไปหามอนใกล้เป้าเอง`,x(m,l){const hit=[],cx=m.rx,cy=m.ry,f=()=>{/* the next shot looks for one nearby that no shot was aimed at yet, otherwise the same one again */
    let q=null,b=1e9;for(const o of mobs.values()){const e=dist(o.rx,o.ry,cx,cy);if(o.ah||o.dying||e>FKN.acn.near)continue;const v=e+(hit.includes(o.id)?1e4*hit.filter(i=>i===o.id).length:0);if(v<b){b=v;q=o}}if(!hit.length)q=m;if(!q)return;hit.push(q.id);me.atkA=now();me.f=q.rx<me.x?-1:1;pushFx('acn',me.x,me.y-30,q.rx,q.ry-MT[q.t].r,0,2);aoe(q.rx,q.ry,90,o=>pd(o,(600+100*l)*FKN.acn.k3),200)};f();fkLater(FKN.acn.gap,f);fkLater(FKN.acn.gap*2,f)}}]}};
/* ready-made sets for "pick for me" */
const FKSET=[{k:'boss',e:'🎯',n:'ปืนล่าบอส',s:'เน้นตัวเดียวแรงๆ',w:{crv:2,hmf:2,acn:1}},{k:'mob',e:'🌀',n:'ช่างคุมฝูง',s:'เน้นมอนหลายตัว',w:{crv:1,hmf:1,acn:2}}];
const fkMax=(p,id)=>!!(FK[id]&&SKL[id]&&p&&p.sk&&(p.sk[id]|0)>=SKL[id].max),fkOf=id=>me&&me.fk&&fkMax(me,id)?me.fk[id]|0:0,fkW=id=>{const w=fkOf(id);return w?FK[id].w[w-1]:null};
const fkCast=(id,l)=>{const W=fkW(id);return W&&W.ct!=null?W.ct:SV(SKL[id].cast,l)},fkAcd=id=>{const W=fkW(id);return(SKL[id].acd||500)*(W&&W.ac||1)};
const fkMine=()=>Object.keys(FK).filter(id=>{const j=SKL[id].j;return j===me.c||j===baseOf(me.c)||j===(CLS[me.c]||{}).prev}),fkOpen=()=>fkMine().filter(id=>fkMax(me,id)&&!fkOf(id)),fkCost=()=>me.fkr?rsCost():0;
/* saved choices: only known skills at their top level, way 1 or 2 */
function fkSan(s){const o={};for(const id of Object.keys(FK)){const w=s.fk&&typeof s.fk==='object'?s.fk[id]|0:0;if((w===1||w===2)&&fkMax(s,id))o[id]=w}s.fk=o;s.fkr=Math.max(0,Math.floor(+s.fkr)||0)}
/* a later blow of the same skill: same strength, same map, still standing */
function fkLater(ms,fn){const k=CPK,M=MAP;setTimeout(()=>{if(!me||me.dead||MAP!==M||stunned(now()))return;const o=CPK;CPK=k;try{fn()}finally{CPK=o}},ms)}
/* host: pushed straight away from the one who hit it */
function fkPush(m,by,r){let x=null,y=0;if(me&&by===my6()){x=me.x;y=me.y}else for(const[k,o]of others)if(k.slice(0,6)===by){x=o.rx;y=o.ry;break}if(x==null)return;const a=Math.atan2(m.y-y,m.x-x),d=cl(+r||0,0,120);m.x=cl(m.x+Math.cos(a)*d,60,WS-60);m.y=cl(m.y+Math.sin(a)*d*.8,60,WS-60)}
/* what the ways look like; c = 0 is the old picture. Other players see the same */
{const A=MFX.crv,B=MFX.hmf,C=MFX.acn;
MFX.crv=(x1,y1,x2,y2,c,t)=>{if(!c)return A(x1,y1,x2,y2,c,t);
 if(c===1){A(x1,y1,x2,y2,0,t);VFX('circle',x1,y1,0,0,800,{t0:t+340,r:150,rgb:'255,215,110'});VFX('dust',x1,y1,0,0,900,{t0:t+400,r:170,n:12});return null}
 const f=x1>=x2?1:-1;VFX('thrust',x2,y2-18,x1,y1-14,300,{pal:'gold',w:13,ext:70,len:150});VFX('dust',x2,y2,0,0,600,{r:50,n:7});VFX('boom',x1,y1-8,0,0,480,{t0:t+130,pal:'gold',r:62,n:18,nosmoke:1});VFX('motes',x1+f*20,y1-16,0,0,800,{t0:t+140,r:44,n:12,shape:'coin',rgb:'255,215,80',up:60,rot:1,sz:4});VFX('streaks',x1+f*30,y1,0,0,420,{t0:t+140,r:30,n:10,pal:'gold',h:50});SHK(x1,y1,7,130);return null};
MFX.hmf=(x1,y1,x2,y2,c,t)=>{if(c<2)B(x1,y1,x2,y2,0,t);
 if(c===1){VFX('circle',x1,y1,0,0,1300,{t0:t+160,r:118,rgb:'226,170,90',dk:'60,34,10'});VFX('shards',x1,y1,0,0,800,{t0:t+180,r:90,n:12,rgb:'170,130,80',solid:'#6a5236',sz:6,grav:1,lift:4})}
 else if(c>1){const k=c===3?1.12:.9;VFX('boom',x1,y1,0,0,480,{t0:t+120,pal:'gold',r:110*k,n:18,nosmoke:1});VFX('crack',x1,y1,0,0,800,{t0:t+120,r:112*k,n:c===3?13:8,pal:c===3?'fire':'gold'});VFX('dust',x1,y1,0,0,800,{t0:t+120,r:130*k,n:9});SHK(x1,y1,c===3?8:5,120)}return null};
MFX.acn=(x1,y1,x2,y2,c,t)=>{if(!c)return C(x1,y1,x2,y2,c,t);const f=x2>=x1?1:-1;
 if(c===1){VFX('glow',x1+f*20,y1,0,0,260,{r:66,rgb:'255,220,150',a:1});VFX('boom',x1+f*24,y1,0,0,300,{pal:'fire',r:40,n:10,nosmoke:1});VFX('smoke',x1+f*24,y1,0,0,900,{r:44,n:9,rgb:'90,90,100',a:.5,up:34});VFX('trail',x1+f*20,y1,x2,y2-10,300,{t0:t+40,pal:'fire',sty:'ball',r:15,tl:.55,sp:14,arc:16});VFX('boom',x2,y2,0,0,860,{t0:t+330,pal:'fire',r:86,n:36});VFX('crack',x2,y2+14,0,0,800,{t0:t+330,r:86,n:9,pal:'fire'});VFX('flash',x2,y2,0,0,240,{t0:t+330,rgb:'255,170,90',a:.26});SHK(x2,y2,9,330);return null}
 VFX('glow',x1+f*20,y1,0,0,140,{r:34,rgb:'255,225,160',a:1});VFX('trail',x1+f*20,y1,x2,y2-8,190,{pal:'fire',sty:'ball',r:6,tl:.4,sp:6,arc:8});VFX('boom',x2,y2,0,0,440,{t0:t+190,pal:'fire',r:74,n:14,nosmoke:1});SHK(x2,y2,3,190);return null}}
const fkShout=(k,c)=>FK[k]&&c?FK[k].w[(k==='hmf'&&c===3?2:c)-1]?.n+'!!':'';
/* ---------- the page ---------- */
let FKP={};/* chosen on the page, not confirmed yet */
const FKIM={};
/* a small still picture of each way, made once from the game's own figures and effects: circle = reach, pale = not hit */
function fkPic(id,w){const key=id+w+me.c;if(FKIM[key])return FKIM[key];const c=document.createElement('canvas');c.width=330;c.height=190;const x=c.getContext('2d'),og=g,sv=CPZ,boss=MT.findIndex(T=>T.d==='golem'&&T.boss),mob=0;g=x;
 const fx=(f,e,p)=>{g.save();try{NFX[f](Object.assign({f,s:77123,q:2,x2:0,y2:0},e),p,1300)}catch(_){}g.restore()},M=(X,Y,on,ti,k)=>{g.save();if(!on)g.globalAlpha=.42;g.fillStyle='rgba(20,40,20,.25)';el(X,Y,15*(k||1),5*(k||1));g.translate(X,Y);g.scale(k||1,k||1);try{drawMob({t:ti||mob,rx:0,ry:0,fl:-1e9,atkA:-1e9,f:-1,ph:X,hp:1,st:0},1300,true)}catch(_){}g.restore()},
  H=(X,Y)=>{g.save();g.translate(X,Y);g.fillStyle='rgba(20,40,20,.28)';el(0,0,15,5);try{drawChar(me.c,Object.assign(meOpts(),{f:1,wt:'mace'}),900)}catch(_){}g.restore()},
  ring=(X,Y,r,col)=>{g.save();g.translate(X,Y);g.scale(1,.42);g.beginPath();g.arc(0,0,r,0,7);g.fillStyle=col+'38';g.fill();g.lineWidth=3;g.strokeStyle=col;g.stroke();g.restore()},
  tag=(s,X,Y)=>{g.save();g.font='700 27px Mitr,sans-serif';g.textAlign='center';g.lineWidth=6;g.lineJoin='round';g.strokeStyle='rgba(30,30,50,.85)';g.strokeText(s,X,Y);g.fillStyle='#fff';g.fillText(s,X,Y);g.restore()},
  arr=(X,Y,n)=>{g.save();g.strokeStyle='#fff3c0';g.lineWidth=5;g.lineCap='round';g.lineJoin='round';for(let i=0;i<n;i++){g.globalAlpha=.5+.25*i;g.beginPath();g.moveTo(X+i*13,Y-9);g.lineTo(X+9+i*13,Y);g.lineTo(X+i*13,Y+9);g.stroke()}g.restore()};
 try{const G=g.createLinearGradient(0,0,0,190);G.addColorStop(0,'#8fc06e');G.addColorStop(1,'#5f9650');g.fillStyle=G;g.fillRect(0,0,330,190);g.fillStyle='rgba(255,255,255,.07)';for(let i=0;i<14;i++)el((i*83)%330,(i*47)%190,16,5);
  const P=[[178,66],[250,72],[212,118],[140,104],[286,124]];
  if(id==='crv'){if(w===1){ring(212,104,112,'#ffd45a');for(const[a,b]of P)M(a,b,1);fx('boom',{x:212,y:104,r:60,n:12,pal:'gold',nosmoke:1},.35);fx('cart',{x:212,y:110},.55);H(52,142)}
   else{M(262,62,0);M(286,150,0);fx('thrust',{x:70,y:104,x2:178,y2:104,pal:'gold',w:12,ext:20,len:120},.35);fx('cart',{x:142,y:122},.55);M(214,122,1);fx('boom',{x:196,y:112,r:22,n:10,pal:'gold',nosmoke:1},.3);arr(246,108,3);H(52,130)}}
  else if(id==='hmf'){const C=[[78,84],[252,84],[92,148],[240,150],[166,54]];ring(165,112,118,w===1?'#e2aa5a':'#ffb04a');fx('crack',{x:165,y:112,r:w===1?84:100,n:w===1?9:13,pal:w===1?'gold':'fire'},.2);if(w===2)fx('boom',{x:165,y:112,r:66,n:12,pal:'gold',nosmoke:1},.4);
   for(const[a,b]of C){M(a,b,1);if(w===1){g.strokeStyle='#7a5a2a';g.lineWidth=4;g.beginPath();g.ellipse(a,b,21,8,0,0,7);g.stroke();g.fillStyle='#d8b050';for(let i=0;i<6;i++){const q=i/6*6.283;g.beginPath();g.moveTo(a+Math.cos(q)*21-3,b+Math.sin(q)*8);g.lineTo(a+Math.cos(q)*21,b+Math.sin(q)*8-10);g.lineTo(a+Math.cos(q)*21+3,b+Math.sin(q)*8);g.fill()}}}H(165,118);tag(w===1?'5 วิ':'x2',300,180)}
  else if(w===1){if(boss>=0)M(244,138,1,boss,.8);fx('trail',{x:70,y:96,x2:206,y2:98,pal:'fire',sty:'ball',r:15,tl:.7,arc:10},.82);fx('boom',{x:212,y:104,r:36,n:14,pal:'fire',nosmoke:1},.3);H(46,136)}
  else{const Q=[[196,58],[272,96],[204,146]];for(const[a,b]of Q){M(a,b,1);fx('trail',{x:66,y:98,x2:a-14,y2:b-14,pal:'fire',sty:'ball',r:6,tl:.5,arc:4},.86);fx('boom',{x:a-6,y:b-10,r:26,n:9,pal:'fire',nosmoke:1},.3)}H(46,136);tag('x3',302,180)}
 }catch(_){}finally{g=og;CPZ=sv}return FKIM[key]=c.toDataURL('image/webp',.9)}
function fkPics(){const e=document.querySelector('#dB [data-fkim]');if(!e||$('#dlg').hidden)return;const[a,b]=e.dataset.fkim.split('_');e.removeAttribute('data-fkim');e.src=fkPic(a,+b);setTimeout(fkPics,16)}
function forkUI(){const L=fkMine();if(!L.length)return;if(dlgKind!=='fork')FKP={};const n=L.filter(fkOf).length,op=fkOpen(),pd0=Object.keys(FKP).filter(id=>op.includes(id));
 const h=(n<L.length&&op.length?`<div class="fkset"><span class="nwt">แนะนำให้หน่อย</span><div>${FKSET.map(S=>`<button data-fkset="${S.k}" class="${op.every(id=>FKP[id]===S.w[id])?'on':''}"><i>${S.e}</i><b>${S.n}</b><small>${S.s}</small></button>`).join('')}</div></div>`:'')+
  L.map(id=>{const s=SKL[id],w=fkOf(id),mx=fkMax(me,id),l=me.sk[id]|0;return`<div class="fks${mx?'':' lock'}"><div class="fkh"><span class="sktl atk si c-${skCat(id)}">${skImg(id)}</span><div><b>${esc(s.n)}</b><small>${FK[id].st} · ${esc(CLS[s.j].n)}</small></div><em class="${w?'y':mx?'g':''}">${w?'✓ เลือกแล้ว':mx?'เลือกได้':`🔒 Lv ${l}/${s.max}`}</em></div>
   <div class="fk2">${FK[id].w.map((W,i)=>`<button data-fkw="${id}_${i+1}" class="${w===i+1?'on':w?'off':FKP[id]===i+1?'sel':''}" aria-pressed="${w===i+1||FKP[id]===i+1}"><span class="im"><img alt="" ${FKIM[id+(i+1)+me.c]?`src="${FKIM[id+(i+1)+me.c]}"`:`data-fkim="${id}_${i+1}"`}><u class="${W.g}">${FKG[W.g]}</u></span><b>${W.n}</b><small>${esc(W.d(s.max))}</small></button>`).join('')}</div></div>`}).join('');
 const c=fkCost(),free=c?`${c.toLocaleString()} z`:'ฟรีครั้งแรก',f=pd0.length?`<div class="fkf"><span>${pd0.map(id=>`${esc(SKL[id].n)} → <b>${FK[id].w[FKP[id]-1].n}</b>`).join('<br>')}</span><button class="kgo" data-fkok="1">ใช้ทางนี้</button></div><small class="fkn">เปลี่ยนใจได้ที่ครูฝึกอาชีพ · ${free}</small>`:`<small class="fkn">${op.length?'แตะทางที่ชอบ ยังไม่เลือกก็ใช้สกิลแบบเดิมได้':n===L.length?`ครบทุกทางแล้ว เปลี่ยนใจได้ที่ครูฝึกอาชีพ · ${free}`:'อัปสกิลให้เต็มก่อน แล้วกลับมาเลือกทาง'}</small>`;
 winShow({t:'ทางแยกสกิล',s:`เลือกแล้ว ${n}/${L.length}`,r:`<button class="fkb" data-fkback="1">‹ หน้าสกิล</button>`,h,f},'fork');setTimeout(fkPics,40)}
/* line on top of the skill window, and the chip in a skill's row */
const fkBan=()=>{const L=fkMine();if(!L.length)return'';const o=fkOpen().length;return`<button class="fkban${o?' new':''}" data-fkui="1"><i>⑂</i><span><b>ทางแยกสกิล</b><small>${o?`มี ${o} สกิลรอให้เลือกทาง`:`เลือกแล้ว ${L.filter(fkOf).length}/${L.length} · สกิลเต็มแล้วเลือกได้`}</small></span><em>›</em></button>`};
const fkChip=id=>{const W=fkW(id);return W?`<span class="hk fkc">⑂ ${W.n}</span>`:''};
const fkRow=()=>{const n=fkMine().filter(fkOf).length,c=fkCost();return fkMine().length?`<div class="nwc s"><div class="nwm"><b>เปลี่ยนทางแยกสกิล</b><small>ล้างทางที่เลือกไว้ ${n} ทาง แล้วเลือกใหม่ · ${c?`${c.toLocaleString()} z`:'ฟรีครั้งแรก'}</small></div><button class="nwgo w" data-fkre="1" ${n?'':'disabled'}>เปลี่ยนทาง</button></div>`:''};
let fkArm=0;
function fkClick(d,b){if(!me)return false;
 if(d.fkui){forkUI();return true}if(d.fkback){skillUI();return true}
 if(d.fkset){const S=FKSET.find(q=>q.k===d.fkset);if(S){const op=fkOpen(),on=op.every(id=>FKP[id]===S.w[id]);FKP={};if(!on)for(const id of op)FKP[id]=S.w[id];sfx('ui',.5);forkUI()}return true}
 if(d.fkw){const[id,w]=d.fkw.split('_');if(!FK[id])return true;if(fkOf(id)){if(fkOf(id)!==+w)toast('เปลี่ยนทางได้ที่ครูฝึกอาชีพในเมือง');return true}if(!fkMax(me,id)){toast(`อัป ${SKL[id].n} ให้ถึง Lv ${SKL[id].max} ก่อน`);return true}if(FKP[id]===+w)delete FKP[id];else FKP[id]=+w;sfx('ui',.5);forkUI();return true}
 if(d.fkok){const op=fkOpen(),L=[];me.fk=me.fk||{};for(const id of Object.keys(FKP))if(op.includes(id)&&(FKP[id]===1||FKP[id]===2)){me.fk[id]=FKP[id];L.push(FK[id].w[FKP[id]-1].n)}FKP={};if(L.length){sfx('buff');toast(`⑂ เลือกทาง ${L.join(' · ')} แล้ว`);save(true)}forkUI();return true}
 if(d.fkre){if(!dlgNpc||dlgNpc.k!=='job'||!fkMine().some(fkOf))return true;const c=fkCost();if(me.z<c){toast('เงินไม่พอค่าบริการเปลี่ยนทาง');return true}if(!fkArm){fkArm=1;b.textContent=`แตะอีกครั้ง${c?` · ${c.toLocaleString()} z`:' · ฟรี'}`;return true}fkArm=0;me.z-=c;me.fkr=(me.fkr|0)+1;me.fk={};save(true);sfx('buff');toast('ล้างทางแยกแล้ว เลือกใหม่ได้เลย');forkUI();return true}
 return false}
