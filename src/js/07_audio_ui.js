/* ---------- thief tricks: steal and plagiarism ---------- */
function steal(m,auto){const T=MT[m.t];if(T.boss||T.minion){if(!auto)toast('ขโมยจากตัวนี้ไม่ได้');return}if(m.stl){if(!auto)toast('มอนตัวนี้ถูกขโมยไปแล้ว');return}
 const D=der(me),ch=auto?100:10+4*L(me,'stl')+(D.s.dex-T.lv)/3;if(R()*100>=ch){if(!auto)num(me.x,me.y-60,'ขโมยพลาด','#c8ccd8',.9);return}
 const pool=(T.dr||[]).filter(e=>IT[e[0]]);let pick=null;for(const[id,c]of pool)if(R()<Math.min(1,c*3)){pick=id;break}if(!pick&&pool.length)pick=pool[0][0];if(!pick){m.stl=1;if(!auto)toast('ตัวนี้ไม่มีของให้ขโมย');return}
 if(weight(me)+IT[pick].w>der(me).maxw){if(!auto)toast('ของหนักเกิน ขโมยไม่ได้');return}m.stl=1;addItem(pick,1);sfx('pick');num(me.x,me.y-72,'ขโมย '+IT[pick].n,'#ffe14a',.9);logAdd(`<span class="j">ขโมยได้ ${esc(IT[pick].n)}</span>`);renderBar();save()}
const COPY=['bash','mag','fb','cb','lb','nb','fball','ts','ds','as','bb','pierce','sg','ms','lov','jt','magnus','heal','blitz','clay','mam','crv','hmf'],COPY3=['ib','hsp','crk','sxp','aim','ars','adr','cxi','rct','tsh','fmn','dil','acn','axt','fln'],FX2SK={mb:'mag'};
function tryCopy(k,o){if(!me||me.dead)return;const pl=L(me,'plag'),rp=L(me,'rpd');if(!pl&&!rp)return;const id=FX2SK[k]||k;if(!SKL[id]||(me.sk&&me.sk[id])||me.cp===id)return;
 if(!COPY.includes(id)&&!(rp&&COPY3.includes(id)))return;if(dist(o.rx,o.ry,me.x,me.y)>520)return;const old=me.cp;me.cp=id;me.cpl=Math.min(SKL[id].max,Math.max(pl,rp),COPY3.includes(id)?5:99);
 me.hot=hotNorm(me.hot);const i=old?me.hot.indexOf(old):-1;if(i>=0)me.hot[i]=id;else hotAdd(id);renderBar();save();toast(`ก๊อปสกิล ${SKL[id].n} Lv${me.cpl} แล้ว!`);addFx('txt',me.x,me.y-110,0,0,1600,{s:'ก๊อป '+SKL[id].n+'!',c:'#d8b44a'})}

/* ---------- audio: original music + sound effects, synthesised live (no files) ---------- */
const AK='lumina-audio',AU={ctx:null,vol:{bgm:.45,sfx:.7},mute:false,cur:'',want:'field',step:0,next:0,sw:0,noise:null};
try{const a=JSON.parse(localStorage.getItem(AK)||'null');if(a){AU.vol.bgm=cl(+a.bgm||0,0,1);AU.vol.sfx=cl(+a.sfx||0,0,1);AU.mute=!!a.mute}}catch(e){}
function auSave(){try{localStorage.setItem(AK,JSON.stringify({bgm:AU.vol.bgm,sfx:AU.vol.sfx,mute:AU.mute}))}catch(e){}}
function auInit(){if(AU.ctx){if(AU.ctx.state==='suspended'&&!document.hidden)AU.ctx.resume().catch(()=>{});return}const C=window.AudioContext||window.webkitAudioContext;if(!C)return;try{AU.ctx=new C()}catch(e){return}
 const c=AU.ctx,comp=c.createDynamicsCompressor();comp.connect(c.destination);AU.out=c.createGain();AU.out.connect(comp);AU.bg=c.createGain();AU.fx=c.createGain();AU.bg.connect(AU.out);AU.fx.connect(AU.out);
 AU.bgIn=c.createGain();AU.bgIn.connect(AU.bg);const dl=c.createDelay(1);dl.delayTime.value=.27;const fb=c.createGain();fb.gain.value=.25;const wet=c.createGain();wet.gain.value=.2;AU.bgIn.connect(dl);dl.connect(fb);fb.connect(dl);dl.connect(wet);wet.connect(AU.bg);
 const nb=c.createBuffer(1,c.sampleRate,c.sampleRate),d=nb.getChannelData(0);for(let i=0;i<d.length;i++)d[i]=Math.random()*2-1;AU.noise=nb;
 auVol();setInterval(auTick,25);if(c.resume)c.resume().catch(()=>{})}
function auVol(){if(!AU.ctx)return;const t=AU.ctx.currentTime;AU.out.gain.setTargetAtTime(AU.mute?0:1,t,.05);AU.bg.gain.setTargetAtTime(AU.vol.bgm*.55,t,.1);AU.fx.gain.setTargetAtTime(AU.vol.sfx,t,.05)}
for(const ev of['pointerdown','keydown','touchend'])addEventListener(ev,auInit,{capture:true,passive:true});
document.addEventListener('visibilitychange',()=>{if(!AU.ctx)return;if(document.hidden)AU.ctx.suspend().catch(()=>{});else AU.ctx.resume().catch(()=>{})});
const NT={C:0,'C#':1,Db:1,D:2,'D#':3,Eb:3,E:4,F:5,'F#':6,Gb:6,G:7,'G#':8,Ab:8,A:9,'A#':10,Bb:10,B:11};
const m2h=m=>440*Math.pow(2,(m-69)/12),hz=n=>{const m=/^([A-G][#b]?)(\d)$/.exec(n);return m?m2h(NT[m[1]]+12*(+m[2]+1)):0};
function tone(f,t,d,o){o=o||{};const c=AU.ctx,os=c.createOscillator(),gn=c.createGain();os.type=o.type||'sine';try{os.detune.value=(GLS[(f|0)&7]-128)/64}catch(e){}os.frequency.setValueAtTime(f,t);if(o.to)os.frequency.exponentialRampToValueAtTime(Math.max(20,o.to),t+d);if(o.det)os.detune.value=o.det;
 const v=o.v||.2,a=Math.min(o.a||.005,d*.5),r=Math.min(o.r||.08,d*.5);gn.gain.setValueAtTime(0,t);gn.gain.linearRampToValueAtTime(v,t+a);gn.gain.setValueAtTime(v,t+d-r);gn.gain.linearRampToValueAtTime(0,t+d);
 let n=os;if(o.lp){const fl=c.createBiquadFilter();fl.type='lowpass';fl.frequency.value=o.lp;os.connect(fl);n=fl}n.connect(gn);gn.connect(o.dest||AU.fx);os.start(t);os.stop(t+d+.05)}
function noise(t,d,o){o=o||{};const c=AU.ctx,s=c.createBufferSource();s.buffer=AU.noise;const f=c.createBiquadFilter();f.type=o.ft||'bandpass';f.frequency.setValueAtTime(o.f||1000,t);if(o.fto)f.frequency.exponentialRampToValueAtTime(o.fto,t+d);f.Q.value=o.q||1;
 const gn=c.createGain();gn.gain.setValueAtTime(o.v||.2,t);gn.gain.exponentialRampToValueAtTime(.0001,t+d);s.connect(f);f.connect(gn);gn.connect(o.dest||AU.fx);s.start(t,Math.random()*.5);s.stop(t+d+.02)}
let sfxW=0,sfxN=0;
function sfx(k,vol){const c=AU.ctx;if(!c||AU.mute||!AU.vol.sfx||c.state!=='running')return;const w=now();if(w>sfxW){sfxW=w+60;sfxN=0}if(++sfxN>6)return;const T=c.currentTime+.005,v=vol==null?1:vol;
 switch(k){
 case'swing':noise(T,.12,{f:1800,fto:500,q:.8,v:.22*v});break;
 case'hit':noise(T,.09,{f:900,q:1.2,v:.32*v});tone(140,T,.1,{to:60,v:.32*v});break;
 case'crit':noise(T,.12,{f:2500,v:.35*v});tone(180,T,.12,{to:60,v:.4*v});tone(1760,T,.16,{v:.08*v,type:'triangle'});break;
 case'miss':noise(T,.08,{ft:'highpass',f:3000,v:.12*v});break;
 case'arrow':tone(700,T,.12,{to:250,type:'triangle',v:.16*v});noise(T,.1,{ft:'highpass',f:2500,v:.08*v});break;
 case'cast':tone(330,T,.5,{to:880,v:.06*v,a:.1});tone(495,T,.5,{to:1320,v:.04*v,a:.1});break;
 case'fire':noise(T,.45,{ft:'lowpass',f:1500,fto:200,v:.4*v});tone(220,T,.35,{to:70,v:.22*v,type:'sawtooth',lp:600});break;
 case'ice':[1568,2093,2637].forEach((f,i)=>tone(f,T+i*.04,.25,{type:'triangle',v:.08*v}));noise(T,.2,{ft:'highpass',f:4000,v:.08*v});break;
 case'zap':for(let i=0;i<5;i++)tone(200+Math.random()*900,T+i*.025,.05,{type:'sawtooth',v:.07*v,lp:3000});noise(T,.25,{f:3000,q:.5,v:.18*v});break;
 case'heal':[1047,1319,1568,2093].forEach((f,i)=>tone(f,T+i*.06,.35,{v:.09*v}));break;
 case'buff':[784,1175,1568].forEach((f,i)=>tone(f,T+i*.08,.3,{type:'triangle',v:.08*v}));break;
 case'lvl':[523,659,784,1047].forEach((f,i)=>tone(f,T+i*.11,i===3?.6:.14,{type:'square',v:.06*v,lp:3500}));tone(1568,T+.44,.6,{type:'triangle',v:.05*v});break;
 case'gdB':case'gdJ':{const J=k==='gdJ',bell=J?[880,1047,1319,1760]:[1047,1319,1568,2093],pad=J?[220,262,330,440]:[262,330,392,523];
  noise(T,.5,{ft:'bandpass',f:900,q:.7,v:.05*v});tone(J?330:392,T,.5,{type:'sine',to:J?1320:1568,v:.05*v,a:.2});
  bell.forEach((f,i)=>{const t=T+.32+i*.12;tone(f,t,1.1,{v:.07*v,a:.004,r:1});tone(f*2.76,t,.35,{v:.018*v,a:.004,r:.3});tone(f*5.4,t,.15,{v:.008*v,a:.002,r:.12})});
  pad.forEach((f,i)=>{for(const dt of[-7,7])tone(f,T+.45,1.9,{type:i%2?'triangle':'sine',det:dt,v:.028*v,a:.5,r:1.1,lp:2200})});break}
 case'jlvl':[784,988,1175,1568].forEach((f,i)=>tone(f,T+i*.1,i===3?.55:.13,{type:'triangle',v:.1*v}));break;
 case'pick':tone(880,T,.08,{to:1400,type:'square',v:.05*v,lp:3000});break;
 case'card':for(let i=0;i<7;i++)tone(1500+Math.random()*1500,T+i*.06,.18,{v:.07*v});break;
 case'die':tone(300,T,.25,{to:90,type:'triangle',v:.12*v});noise(T,.2,{ft:'lowpass',f:800,v:.08*v});break;
 case'hurt':tone(110,T,.15,{to:55,type:'square',v:.11*v,lp:500});noise(T,.1,{f:600,v:.2*v});break;
 case'warp':noise(T,.7,{f:300,fto:4000,q:2,v:.2*v});tone(200,T,.7,{to:1200,v:.08*v,a:.2});break;
 case'anvil':tone(2300,T,.16,{type:'triangle',v:.1*v});tone(3450,T,.1,{v:.05*v});noise(T,.07,{f:5200,q:2,v:.14*v});break;
 case'rfPerf':tone(2300,T,.2,{type:'triangle',v:.12*v});[2637,3136,3951].forEach((f,i)=>tone(f,T+.05+i*.05,.18,{v:.06*v}));noise(T,.07,{f:5200,q:2,v:.14*v});break;
 case'drum':noise(T,.08,{ft:'lowpass',f:260,v:.4*v});tone(75,T,.1,{to:48,v:.16*v});break;
 case'refOk':[1319,1760,2637].forEach((f,i)=>tone(f,T+i*.12,.45,{type:'triangle',v:.12*v}));break;
 case'refFail':tone(90,T,.4,{type:'square',v:.12*v,lp:400});noise(T,.35,{f:400,v:.28*v});break;
 case'ui':tone(1200,T,.03,{v:.035*v});break;
 case'potion':tone(300,T,.12,{to:600,v:.12*v});tone(500,T+.1,.1,{to:900,v:.08*v});break;
 case'block':case'equip':noise(T,.08,{f:3000,q:3,v:.15*v});tone(600,T,.06,{type:'square',v:.04*v,lp:2000});break;
 case'mvp':[523,659,784,1047,784,1047,1319].forEach((f,i)=>tone(f,T+i*.12,i===6?.9:.15,{type:'square',v:.06*v,lp:4000}));break}}
const LVSND={};
function sfxAt(k,x,y,v){if(!me)return;const d=dist(me.x,me.y,x,y);if(d>750)return;sfx(k,(v||1)*(1-d/950))}
/* original tunes, 8 bars of eighth notes; '-' holds, '.' rests */
const SONGS={
 field:{bpm:118,lead:'square',lv:.045,mel:'E5 - G5 - C6 - B5 A5|G5 - E5 - D5 - - -|F5 - A5 - C6 - B5 A5|G5 - - - - - . .|E5 F5 G5 - A5 G5 E5 C5|D5 - E5 - F5 - E5 D5|C5 - E5 - G5 - A5 B5|C6 - - - . . . .',ch:'C G F C Am Dm G C',drum:'field',arp:1},
 forest:{bpm:92,lead:'triangle',lv:.09,mel:'D5 - - F5 E5 - D5 C5|A4 - - - - - . .|D5 - - F5 G5 - A5 -|C6 - B5 - A5 - - -|G5 - F5 - E5 - D5 -|C5 - D5 - E5 - - -|F5 - E5 - D5 - C5 A4|D5 - - - - - . .',ch:'Dm Am Dm F G C F Dm',arp:1},
 desert:{bpm:104,lead:'sawtooth',lv:.03,mel:'E5 - F5 - G#5 - A5 -|B5 - A5 G#5 F5 - E5 -|E5 - F5 - G#5 - B5 -|C6 - B5 A5 G#5 - - -|A5 - G#5 - F5 - E5 -|D5 - E5 - F5 - - -|E5 F5 E5 D5 C5 - B4 -|E5 - - - - - . .',ch:'E F E Am Dm Am F E',drum:'desert'},
 icecastle:{bpm:138,bl:6,lead:'triangle',lv:.085,mel:'E5 - - - B4 -|G5 - - - F#5 E5|F#5 - - - D5 -|B4 - - - - -|C5 - - - E5 -|A5 - - - G5 F#5|G5 - E5 - D#5 -|E5 - - - - -',ch:'Em Em D Bm C Am B Em',drum:'waltz',bell:1},
 abyss:{bpm:72,lead:'triangle',lv:.06,mel:'D5 - - F5 A5 - - -|G5 - F5 - E5 - - -|C5 - - D5 E5 - - -|A4 - - - - - . .|D5 - - F5 A5 - C6 -|B5 - A5 - G5 - - -|F5 - E5 - D5 - C5 -|D5 - - - - - . .',ch:'Dm C Am Dm Dm G Dm Dm',drum:'dungeon',bell:1},
 volcano:{bpm:128,lead:'sawtooth',lv:.035,mel:'D5 - F5 - A5 - G5 F5|E5 - - - C5 - - -|D5 - F5 - A5 - C6 A5|G5 - - - - - . .|A5 - G5 - F5 - E5 D5|C#5 - E5 - A4 - - -|D5 - F5 - E5 - C#5 -|D5 - - - . . . .',ch:'Dm C Dm C Dm A Bb Dm',drum:'dungeon',bell:1},
 tower:{bpm:112,lead:'square',lv:.05,mel:'E5 - D5 - C5 - B4 -|A4 - - - E4 - - -|F4 - A4 - C5 - E5 -|D5 - - - - - - -|E5 - D5 - C5 - B4 -|A4 - - - C5 - E5 -|F5 - E5 - D5 - B4 -|A4 - - - - - - -',ch:'Am Am F G Am Am Dm E',drum:'dungeon',bell:1},
 cathedral:{bpm:76,lead:'triangle',lv:.08,mel:'A4 - C5 - E5 - - -|D5 - C5 - B4 - - -|C5 - D5 - E5 - A5 -|G#5 - - - - - . .|F5 - E5 - D5 - C5 -|B4 - C5 - D5 - - -|C5 - B4 - A4 - G#4 -|A4 - - - - - . .',ch:'Am G Am E F G E Am',drum:'dungeon',bell:1},
 starfall:{bpm:132,bl:6,lead:'triangle',lv:.08,mel:'B4 - E5 - G#5 -|F#5 - - - E5 -|C#5 - E5 - A5 -|G#5 - - - - -|A5 - G#5 - F#5 -|E5 - F#5 - G#5 -|F#5 - - - D#5 -|E5 - - - - -',ch:'E B A E A E B E',drum:'waltz',bell:1,arp:1},
 mushwood:{bpm:84,lead:'triangle',lv:.08,mel:'E5 - G5 - B5 - A5 G5|E5 - - - D5 - . .|C5 - E5 - G5 - A5 -|B5 - - - - - . .|A5 - G5 - E5 - D5 -|C5 - D5 - E5 - G5 -|F#5 - E5 - D5 - B4 -|E5 - - - - - . .',ch:'Em C G D Am C D Em',arp:1},
 mfactory:{bpm:132,lead:'square',lv:.04,mel:'D5 D5 . D5 F5 - D5 .|C5 C5 . C5 E5 - C5 .|A#4 A#4 . A#4 D5 - F5 -|A5 - G5 - F5 - E5 -|D5 D5 . D5 F5 - A5 .|G5 G5 . F5 E5 - C5 .|D5 - F5 - A5 - C6 -|D6 - - - . . . .',ch:'Dm C Bb A Dm Gm Dm Dm',drum:'factory'},
 canyon:{bpm:100,lead:'triangle',lv:.08,mel:'D5 - A4 - D5 E5 F#5 -|E5 - D5 - C5 - A4 -|G4 - A4 - C5 - D5 E5|D5 - - - - - . .|A5 - G5 - F#5 - E5 D5|C5 - D5 - E5 - G5 -|F#5 - E5 - D5 - C5 A4|D5 - - - - - . .',ch:'D C G D D C Am D',drum:'canyon',arp:1},
 dungeon:{bpm:70,lead:'triangle',lv:.075,mel:'A4 - - - C5 - - -|B4 - - - E4 - - -|A4 - - - C5 - D5 -|E5 - - - - - - -|F5 - - - E5 - - -|D5 - - - C5 - - -|B4 - - - G#4 - - -|A4 - - - - - - -',ch:'Am E Am Am F Dm E Am',drum:'dungeon',bell:1}};
SONGS.arena=SONGS.etower=SONGS.tower;
function parseSong(S){if(S._p)return S._p;const tk=S.mel.replace(/\|/g,' ').trim().split(/\s+/),ev=[];
 for(let i=0;i<tk.length;i++){const k=tk[i];if(k==='-'||k==='.')continue;let n=1;while(tk[i+n]==='-')n++;ev[i]={f:hz(k),n}}
 return S._p={ev,len:tk.length,ch:S.ch.split(' ').map(x=>{const m=/^([A-G][#b]?)(m?)$/.exec(x);return{r:NT[m[1]],mi:!!m[2]}})}}
function auTick(){const c=AU.ctx;if(!c||c.state!=='running')return;const now2=c.currentTime;
 if(AU.cur!==AU.want){if(!AU.sw){AU.sw=now2+.5;AU.bgIn.gain.cancelScheduledValues(now2);AU.bgIn.gain.setValueAtTime(AU.bgIn.gain.value,now2);AU.bgIn.gain.linearRampToValueAtTime(0,now2+.45);return}
  if(now2<AU.sw)return;AU.sw=0;AU.cur=AU.want;AU.step=0;AU.next=now2+.05;AU.bgIn.gain.cancelScheduledValues(now2);AU.bgIn.gain.setValueAtTime(0,now2);AU.bgIn.gain.linearRampToValueAtTime(1,now2+.8)}
 const S=SONGS[AU.cur];if(!S)return;if(AU.mute||!AU.vol.bgm){AU.next=Math.max(AU.next,now2);return}if(AU.next<now2-.5)AU.next=now2+.02;
 const P=parseSong(S),e8=60/S.bpm/2,D=AU.bgIn;
 while(AU.next<now2+.15){const i=AU.step%P.len,T=AU.next,BL=S.bl||8,bar=Math.floor(i/BL),bt=i%BL,ch=P.ch[bar%P.ch.length],e=P.ev[i];
  if(e)tone(e.f,T,e.n*e8*.95,{type:S.lead,v:S.lv,a:.012,r:.07,dest:D,lp:S.lead==='sawtooth'?1700:3200});
  if(bt%2===0)tone(m2h(36+ch.r+(bt===4?7:0)),T,e8*1.8,{type:'triangle',v:.15,dest:D,r:.05});
  if(bt===0)[0,ch.mi?3:4,7].forEach((iv,k)=>tone(m2h(60+ch.r+iv),T,e8*8,{v:.032,a:.3,r:.6,dest:D,det:k*5-5}));
  if(S.arp)tone(m2h(72+ch.r+[0,ch.mi?3:4,7,12][bt%4]),T+e8/2,e8*.4,{v:.018,dest:D});
  if(S.drum==='field'){if(bt===0||bt===4)tone(120,T,.12,{to:45,v:.2,dest:D});noise(T,.04,{ft:'highpass',f:7000,v:.03,dest:D});if(bt===2||bt===6)noise(T,.1,{f:1800,v:.05,dest:D})}
  else if(S.drum==='desert'){if(bt===0||bt===3||bt===6)tone(bt===0?110:180,T,.15,{to:70,v:.16,dest:D});if(bt===2||bt===5||bt===7)noise(T,.06,{f:2500,q:3,v:.06,dest:D})}
  else if(S.drum==='waltz'){if(bt===2||bt===4)[0,ch.mi?3:4,7].forEach(iv=>tone(m2h(60+ch.r+iv),T,e8*.8,{type:'triangle',v:.02,dest:D}));if(bt===0)noise(T,.05,{ft:'highpass',f:6000,v:.03,dest:D})}
  else if(S.drum==='factory'){if(bt%2===0)tone(110,T,.12,{to:45,v:.18,dest:D});if(bt===2||bt===6){noise(T,.07,{ft:'highpass',f:3800,q:6,v:.05,dest:D});tone(1760,T,.05,{type:'square',v:.012,dest:D,lp:3000})}noise(T,.025,{ft:'highpass',f:8000,v:.016,dest:D})}
  else if(S.drum==='canyon'){if(bt===0||bt===5)tone(95,T,.22,{to:60,v:.2,dest:D});if(bt===3||bt===7)tone(170,T,.12,{to:120,v:.12,dest:D});if(bt%2)noise(T,.03,{ft:'highpass',f:6500,v:.022,dest:D});if(i%16===8)noise(T,.45,{f:600,fto:1600,q:.7,v:.03,dest:D})}
  else if(S.drum==='dungeon'){if(i%16===0)tone(60,T,.7,{to:40,v:.22,dest:D})}
  if(S.bell&&bt===0&&bar%2===1)tone(m2h(84+ch.r),T,1.6,{v:.025,dest:D,r:1.3});
  AU.step++;AU.next+=e8}}
document.addEventListener('click',e=>{if(e.target.closest&&e.target.closest('#dB button,#bar button,#selBox button,#slots button'))sfx('ui',.7)},true);

/* ---------- ui helpers ---------- */
const setH=(el,h)=>{if(el&&el._h!==h){el._h=h;el.innerHTML=h}};const logL=[];const logAll=[];function logAdd(h){logL.push({h,t:now()});if(logL.length>3)logL.shift();logAll.push(h);if(logAll.length>80)logAll.shift();logDraw()}
function logDraw(){const t=now();$('#log').innerHTML=logL.map(x=>`<div class="${t-x.t>3500?'old':''}">${x.h}</div>`).join('')}
setInterval(()=>{if(logL.some(x=>now()-x.t>5000&&now()-x.t<6200))logDraw()},500);
function logUI(){if(!me)return;openDlg('ประวัติข้อความ',`<div class="lgh">${logAll.slice().reverse().map(x=>`<div>${x}</div>`).join('')||'<p class="note">ยังไม่มีข้อความ</p>'}</div>`,null,'log')}
const sys=t=>logAdd(`<span class="s">${esc(t)}</span>`);
let toT=0;function toast(t){const e=$('#toast');if(!e)return;e.textContent=t;e.classList.add('on');clearTimeout(toT);toT=setTimeout(()=>e.classList.remove('on'),2400)}
const DNO=(()=>{let o={k:1,o:1};try{Object.assign(o,JSON.parse(localStorage.getItem('lumina-dn')||'{}'))}catch(e){}return o})();
const fmtD=v=>DNO.k&&v>=10000?(v>=100000?Math.round(v/1000):(v/1000).toFixed(1))+'k':String(v);
let lastEK=null,dAvg=0,cmb=null,numLn=0;
const GLS=[124,149,134,145,252,251,202,242];
function num(x,y,s,c,big,delay,op){op=op||{};const t0=now()+(delay||0);let k=0;if(!op.tot&&!op.hl)for(const n of nums)if(!n.tot&&!n.hl&&t0-n.t0<650&&n.t0-t0<650&&Math.abs(n.x-x)<50&&Math.abs(n.y-y)<90)k++;
 numLn=(numLn+1)%2;if(!op.tot&&!op.hl)for(const n of nums)if(!n.tot&&!n.hl&&n.t0<=t0+60&&t0-n.t0<(n.life||1000)&&Math.abs(n.x-x)<64&&Math.abs(n.y-y)<110){n.offT=(n.offT||0)+(n.big>1.15?27:22)*TXK;if(n.offT>90*TXK){n.offT=Math.min(n.offT,112*TXK);n.life=Math.min(n.life||1000,Math.max(0,t0-n.t0)+260)}}const e={x:x+(k?(numLn?9:-9):0),y,s:String(s),c,big:big||1,t0,vx:op.tot?0:(numLn?1:-1)*(6+R()*16),b:op.b||0,tag:k&&!op.tot&&op.tag!=='พิษ'?'':op.tag||'',tc:op.tc||'#fff',tot:op.tot||0,hl:op.hl||0,life:op.tot?1300:1000};
 nums.push(e);if(nums.length>40)nums.splice(0,nums.length-40);return e}
function comboAdd(x,y,d,delay){const t=now()+(delay||0);if(cmb&&t-cmb.t<650&&t>=cmb.t-50&&dist(x,y,cmb.x,cmb.y)<70){cmb.sum+=d;cmb.n++;cmb.t=t;cmb.x=x;cmb.y=y;
 if(cmb.e&&nums.includes(cmb.e)){cmb.e.s=fmtD(cmb.sum);cmb.e.t0=t;cmb.e.x=x;cmb.e.y=y-104-(TXK-1)*22}else cmb.e=num(x,y-104-(TXK-1)*22,fmtD(cmb.sum),'#ffb43a',1.35,delay,{tot:1,tag:'รวม',tc:'#ffe3a8'})}else cmb={x,y,t,sum:d,n:1,e:null}}

