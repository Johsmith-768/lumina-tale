/* ---------- graphics quality ---------- */
function applyGfx(){const a=document.getElementById('atmo');if(a)a.style.display=GFX===0?'none':''}
function gfxTo(v){GFX=v;DRSP=1;applyGfx();DCACHE={};MSPR.clear();dresK=0;for(const[k,F]of HFS)hDrop(HFS,k,F);for(const[k,F]of HFO)hDrop(HFO,k,F);HFB=HOB=0;HLD.clear();HMF=null}
function setGfx(v){try{localStorage.setItem('lumina-gfx',String(v));localStorage.removeItem('lumina-gfxa')}catch(e){}gfxTo(v)}
applyGfx();
/* v0.9.9959 hiccups: the average may be fine (50 fps) while 60-200 frames a minute take over 40 ms, because the graphics chip is late. q = such frames in the last 2 s.
   5 or more in 6 s: coarser (.72; before v0.99601 also .5). After 6 s it is judged: not at least 40 % fewer = the pixels are not to blame, sharp again and no new try for 3 min.
   Sharp again after a calm minute; comes the trouble back within a minute, the wait doubles (3 min at most, since v0.99620; it was 8). Returns the new step or -1 */
const SG={L:[],s0:0,nst:0,m:1,on:0,up:-1e9,hold:0};
function sgStep(q,t,k,a){const G=SG;G.L.push(q);if(G.L.length>3)G.L.shift();if(G.L.length<3)return-1;const s=G.L[0]+G.L[1]+G.L[2];
 if(G.s0){if(s>G.s0*.6){G.L=[];G.s0=0;G.on=0;G.nst=t+180000;return 1}G.s0=0;return-1}
 if(!G.on&&s>=5&&k<3&&t>=G.nst){G.m=t-G.up<60000?Math.min(3,G.m*2):1;G.s0=s;G.on=1;G.hold=t+60000*G.m;G.L=[];return 3}
 if(G.on&&t>G.hold&&s<=1&&a<18.5){G.on=0;G.up=t;G.L=[];return 1}return-1}
/* v0.8.34 dynamic resolution: slow frames -> render fewer pixels (sharpness only, effects stay); fast again -> back up */
{let fs=0,fn=0,fl=0,t0=0,good=0,bad=0,lockT=0,upT=-1e9,wt=20000;/* wt: wait before going sharper again; doubles when that did not hold */const st=[1,1,.85,.72,.6,.5];let k=0,lg=0,sl=0,sls=0,em=0,b0=0,bn=0,nog=0;/* b0 = frame time before the picture was made coarser; at the last step, when that saved less than 15 %, the pixels are not what is slow: sharp again, next try after 3 min *//* v0.9.9929: frames of 250 ms and more count when there are at least three in a window (one alone is a hiccup) *//* step 1 = shadow glow off, same resolution */
 const tick=t=>{if(fl&&me&&!document.hidden&&!(typeof GP!=='undefined'&&GP.on)){const d=t-fl;if(d>40&&d<250&&!winOpen()&&Math.max(OWN[0],OWN[1])<d*.5/* v0.99673 pictures being made are not the fault of the pixels */)lg++;/* v0.99621: a window's own hiccups do not blur the scene */if(d<250){fs+=d;fn++}else if(d<2500){sls+=d;sl++}if(!t0)t0=t;if(t-t0>2000){const a=sl>=3?(fs+sls)/(fn+sl):fs>1100?fs/fn:0;sl=0;sls=0;
   const lq=lg*2000/(t-t0);lg=0;if(fpWarm(performance.now())){good=0;bad=0;em=0;SG.L=[]}else if(!FPSC&&a>0&&a<=24&&DMS<16&&(!navigator.webdriver||window.__sgT)&&(SG.k=sgStep(lq,t,k,a))>=0){k=SG.k;bad=0;good=0;lockT=t+20000;NOGLW=k>=1?1:0;if(DRS!==st[k]){DRS=st[k];DRSP=1}}else if(a>24){em=a>80&&k===st.length-1?em+1:0;if(em>=3){em=-1e9;slowSave()}if(k===st.length-1&&a<=60&&b0&&++bn>=2){if(a>b0*.85){k=1;DRS=1;DRSP=1;nog=t+180000;lockT=t+20000}b0=0;bn=0}else if(++bad>=2&&k<st.length-1&&(t>nog||a>60||k<1)){if(k<=1){b0=a;bn=0}k=a>60?st.length-1:k+1;bad=0;good=0;wt=t-upT<30000?Math.min(120000,wt*2):20000;lockT=t+wt;NOGLW=k>=1?1:0;if(DRS!==st[k]){DRS=st[k];DRSP=1}}}else{bad=0;if(a)em=Math.min(em,0)}
   if(a&&a<18&&!FPSC&&k>0&&t>lockT&&(!SG.on||k>3)/* below .72 the calm rule works during a trial too */){if(++good>=3){k--;good=0;upT=t;lockT=t+8000;NOGLW=k>=1?1:0;if(DRS!==st[k]){DRS=st[k];DRSP=1}}}else if(!(a&&a<18&&!FPSC))good=0;fs=0;fn=0;t0=t}}fl=t;requestAnimationFrame(tick)};requestAnimationFrame(tick)}
/* still crawling at the lowest sharpness: the browser has most likely lost the graphics chip. Lowest graphics for this visit only (the player's own setting is not touched) */
function slowSave(){if(GFX>0)gfxTo(0);toast('🐢 เครื่องวาดภาพช้ามาก เปิดโหมดประหยัดให้ชั่วคราว · ปิดแอปเบราว์เซอร์ให้สนิทแล้วเปิดใหม่ จะลื่นเหมือนเดิม')}
/* auto quality: only while the player has never picked a graphics level themselves */
{let gUser=false;try{gUser=localStorage.getItem('lumina-gfx')!==null}catch(e){}let fs=0,fn=0,fl=0,ft0=0;
 /* v0.9.9943: {g: level that ran well here, t: until when, n: how often it had to go down}. After t one level higher is tried again */
 let ga=null;if(!gUser){try{ga=JSON.parse(localStorage.getItem('lumina-gfxa'))}catch(e){}const v=ga&&[0,1].includes(ga.g)&&ga.t>0?Date.now()<ga.t?ga.g:ga.g+1:/Android|iPhone|Mobi/i.test(navigator.userAgent)&&((+navigator.deviceMemory||4)<=2||(+navigator.hardwareConcurrency||8)<=4)?1:GFX;if(v!==GFX){GFX=v;DRSP=1;applyGfx()}}
 const keep=()=>{const n=Math.min(4,(ga&&ga.n|0)+1);ga={g:GFX,t:Date.now()+[0,2,5,10,20][n]*864e5,n};try{localStorage.setItem('lumina-gfxa',JSON.stringify(ga))}catch(e){}};
 const tick=t=>{if(fl&&me&&fpWarm(performance.now())){fs=fn=0;ft0=t}else if(fl&&me&&!document.hidden&&!gUser&&GFX>0&&!(typeof GP!=='undefined'&&GP.on)){const d=t-fl;if(d<1500){fs+=d;fn++}if(!ft0)ft0=t;if(t-ft0>6000){if(fn>5&&fs/fn>30){gfxTo(GFX-1);keep();toast(`ลดคุณภาพกราฟิกอัตโนมัติให้ลื่นขึ้น (${['ต่ำ','กลาง','สูง'][GFX]}) · ปรับเองได้ที่ ☰ → ตั้งค่า`)}fs=0;fn=0;ft0=t}}fl=t;requestAnimationFrame(tick)};requestAnimationFrame(tick);
 addEventListener('click',e=>{if(e.target.closest&&e.target.closest('[data-gfx]'))gUser=true},true)}

/* ---------- hair salon ---------- */
let hairSel=null;
function hairUI(n,msg){if(!hairSel)hairSel={hr:me.hr|0,hs:me.hs|0};const free=!me.hairFree,eo=hairEyeOnly(),cost=free||eo||ncHair()?0:3000;
 openDlg(n.n,`<p>"มาแปลงโฉมกันจ้า! ${free?'ครั้งแรกทำฟรี':ncHair()?'วันนี้ทำให้ฟรีหนึ่งครั้ง เพราะเราเป็นเพื่อนกัน':'ครั้งละ 3,000 z'}"</p>${tlBox()}<div style="display:flex;justify-content:center"><canvas id="hairPv" width="240" height="250" style="width:120px;height:125px"></canvas></div>
  <p class="note" style="margin:6px 0 4px">สีผม</p><div class="hairs">${HAIR.map((c,i)=>`<button data-hhr="${i}" class="${i===hairSel.hr?'on':''}" style="background:${c}" aria-label="สีผม ${i+1}"></button>`).join('')}</div>
  <p class="note" style="margin:8px 0 4px">ทรงผม</p><div class="sxStyles" style="display:flex;gap:6px">${['สั้น','ยาว','หางม้า','ชี้ฟู','มวย'].map((t,i)=>`<button data-hhs="${i}" class="${i===hairSel.hs%5?'on':''}" style="flex:1;min-height:32px;padding:0">${t}</button>`).join('')}</div>
  <p class="note" style="margin:8px 0 4px">ทรงตา · ฟรี</p><div class="sxStyles" style="display:flex;gap:6px">${EYN.map((t,i)=>`<button data-hes="${i}" class="${i===(hairSel.hs/5|0)?'on':''}" style="flex:1;min-height:32px;padding:0">${t}</button>`).join('')}</div>
  ${msg?`<p style="font-weight:600;margin:8px 0 0">${esc(msg)}</p>`:''}<button class="big" data-hok="1" style="margin-top:10px">${cost?`เปลี่ยนทรงผม · ${cost.toLocaleString()} z`:eo?'เปลี่ยนทรงตา (ฟรี)':'เปลี่ยนทรงผม (ฟรี)'}</button>
  <hr style="border:0;border-top:1px solid rgba(0,0,0,.12);margin:14px 0 10px"><p class="note" style="margin:0 0 4px">เปลี่ยนชื่อตัวละคร · ${me.rnFree?`${RNCOST.toLocaleString()} z`:'ครั้งแรกฟรี'}</p><div style="display:flex;gap:6px"><input id="rnIn" maxlength="14" autocomplete="off" placeholder="${esc(me.n)}" style="flex:1;min-width:0"><button data-hrn="1" style="flex:none;padding:0 14px">${me.rnArm?'ยืนยัน':'เปลี่ยนชื่อ'}</button></div>${me.rnArm?`<p class="note" style="margin:4px 0 0">แตะ "ยืนยัน" อีกครั้งเพื่อเปลี่ยนเป็น <b>${esc(me.rnArm)}</b></p>`:''}`,n,'hair');hairDraw();if(me.rnArm){const i=$('#rnIn');if(i)i.value=me.rnArm}}
const RNCOST=20000;
function rnOk(){const i=$('#rnIn'),n=clip(String(i&&i.value||'').replace(/\s+/g,' ').trim(),14);
 if(n.length<2){me.rnArm='';hairUI(dlgNpc,'ชื่อต้องยาว 2–14 ตัวอักษร');return}if(/^\[?gm\b|\[gm\]|\[bot\]/i.test(n)){me.rnArm='';hairUI(dlgNpc,'ใช้ชื่อนี้ไม่ได้');return}
 if(n===me.n){me.rnArm='';hairUI(dlgNpc,'ชื่อใหม่ต้องไม่ซ้ำชื่อเดิม');return}if(slots.some((v,k)=>k!==me.slot&&valid(v)&&v.n===n)){me.rnArm='';hairUI(dlgNpc,'มีตัวละครชื่อนี้ในบัญชีแล้ว');return}
 const cost=me.rnFree?RNCOST:0;if(me.z<cost){me.rnArm='';hairUI(dlgNpc,'เงินไม่พอ');return}
 if(me.rnArm!==n){me.rnArm=n;hairUI(dlgNpc);return}
 const old=me.n;me.z-=cost;me.n=n;me.rnFree=1;me.rnArm='';save(true);renderBar();sfx('jlvl');logAdd(`<span class="j">เปลี่ยนชื่อ ${esc(old)} → ${esc(n)} แล้ว</span>`);hairUI(dlgNpc,`เปลี่ยนชื่อเป็น ${n} แล้ว!`)}
function hairDraw(){const c=document.getElementById('hairPv');if(!c)return;const q=c.getContext('2d'),sg=g;q.setTransform(1,0,0,1,0,0);q.clearRect(0,0,240,250);q.setTransform(2.6,0,0,2.6,120,225);g=q;try{drawChar(me.c,{f:1,wk:0,mv:false,hair:HAIR[hairSel.hr],hs:hairSel.hs,jh:me.jmh||hairSel.hr!==me.hr?1:0},1000)}catch(e){}g=sg}
const hairEyeOnly=()=>hairSel.hr===me.hr&&hairSel.hs%5===(me.hs|0)%5&&hairSel.hs!==(me.hs|0);
function hairOk(){const free=!me.hairFree,eo=hairEyeOnly(),nh=!free&&!eo&&ncHair(),cost=free||eo||nh?0:3000;if(hairSel.hr===me.hr&&hairSel.hs===(me.hs|0)){hairUI(dlgNpc,'เลือกทรงใหม่ก่อนนะ');return}if(me.z<cost){hairUI(dlgNpc,'เงินไม่พอ');return}
 me.z-=cost;if(nh)me.nc.hd=dayKey();if(me.c==='jm'&&hairSel.hr!==me.hr)me.jmh=1;me.hr=hairSel.hr;me.hs=hairSel.hs;if(!eo)me.hairFree=1;sfx('buff');addFx('ring',me.x,me.y,0,0,600,{r:40,c:'#ff8ab0'});save(true);netTick(true);hairUI(dlgNpc,'สวยมาก! เปลี่ยนเรียบร้อย')}

/* ---------- beginner guide: 5 steps for new characters ---------- */
const TUT=[null,{t:'ตีมอนให้ตาย',n:3,ev:'kill',z:300,it:[['red',5]],h:'แตะมอนรอบเมืองเพื่อโจมตี'},{t:'เก็บของที่มอนดรอป',n:1,ev:'pick',z:200,it:[['fly',3]],h:'แตะของบนพื้น หรือกด ☰ → เก็บของ'},{t:'อัปสเตตัส',n:1,ev:'stat',z:200,it:[['blue',3]],h:'กด ☰ → สเตตัส แล้วกด + ที่ STR/AGI/INT…'},{t:'อัปสกิล ทักษะพื้นฐาน',n:1,ev:'skill',z:300,it:[['red',5]],h:'กด ☰ → สกิล แล้วกด + ที่ ทักษะพื้นฐาน'},{t:'เปลี่ยนอาชีพที่ครูฝึก (Job Lv 10)',n:1,ev:'job',z:1000,it:[['orange',10],['bfly',3]],h:'เก็บ Job Lv ให้ถึง 10 และ ทักษะพื้นฐาน Lv 9 แล้วไปหาครูฝึกอาชีพ (ลูกศรชี้ทาง)'}];
function tutEv(ev){if(!me||!me.tut||me.tut>5)return;const S=TUT[me.tut];if(S.ev!==ev)return;me.tutN=(me.tutN|0)+1;if(me.tutN<S.n)return;
 me.z+=S.z;for(const[id,q]of S.it)addItem(id,q);const st=me.tut;me.tut++;me.tutN=0;sfx('jlvl');addFx('txt',me.x,me.y-100,0,0,1800,{s:`ภารกิจสำเร็จ ${st}/5`,c:'#8dff6a'});
 logAdd(`<span class="j">ภารกิจมือใหม่ ${st}/5 สำเร็จ! ได้ ${S.z} z และ ${S.it.map(([id,q])=>IT[id].n+' x'+q).join(', ')}</span>`);if(!nqOn())toast(me.tut>5?'จบก้าวแรกแล้ว! เมนูอื่นเปิดให้แล้วที่ปุ่ม ☰':`ภารกิจต่อไป: ${TUT[me.tut].t}`);renderBar();save(true)}
function tutTarget(){if(!me||!me.tut||me.tut>5)return null;const s=me.tut;
 if(s===1||(s===5&&me.c==='nv'&&!gsReady())){const b=gsMob();return b?{x:b.rx,y:b.ry}:null}
 if(s===2){let b=null,bd=1e9;for(const it of gi){const d=dist(me.x,me.y,it.x,it.y);if(d<bd){bd=d;b=it}}return b?{x:b.x,y:b.y}:null}
 if(s===5&&MAP.id==='field'){const n=NPC.find(n=>n.k==='job');return n?{x:n.x,y:n.y}:null}return null}
function drawTutArrow(t){const T=tutTarget();if(!T||me.dead)return;const d=dist(me.x,me.y,T.x,T.y);if(d<70)return;const a=Math.atan2(T.y-me.y,T.x-me.x),r=52+Math.sin(t/180)*4,x=me.x+Math.cos(a)*r,y=me.y-24+Math.sin(a)*r*.6;
 g.save();g.translate(x,y);g.rotate(a);g.beginPath();g.moveTo(12,0);g.lineTo(-6,-9);g.lineTo(-2,0);g.lineTo(-6,9);g.closePath();g.fillStyle='#8dff6a';g.fill();g.lineWidth=2;g.strokeStyle='rgba(20,40,20,.85)';g.stroke();g.restore()}
