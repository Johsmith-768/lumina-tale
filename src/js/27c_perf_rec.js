/* ---------- v0.9.9938 owner's smoothness log: notes every frame while on (kept on this device only, nothing is sent), then one page to photograph ----------
   A bucket = place | moment. dt of a frame = until the next one starts, so it holds the frame's own work and everything after it. */
const SMOK='lumina-prec',SMOSN=['ลอจิก','พื้น','วัตถุ','เอฟเฟกต์','UI','เตรียมภาพ'],SMOGPU='การ์ดจอ/อื่น',SMOMAX=3600;
const SMOM={st:'หน้าเริ่ม',cv:'ใต้ม่าน',in:'เข้าแมพ',ui:'เปิดหน้าต่าง',pp:'คนเยอะ',ft:'สู้',no:'ปกติ'},SMOT={title:'หน้าแรก',sel:'เลือกตัวละคร',new:'สร้างตัว',lobby:'ห้องรวม'};
const smoNew=()=>({v:VER,t0:Date.now(),T:0,b:{},h:[],m:[],mem0:0,mem1:0});
let SMOD=null;
function smoLoad(){try{const o=JSON.parse(localStorage.getItem(SMOK)||'null');return o&&o.d&&o.d.b&&Array.isArray(o.d.h)&&Array.isArray(o.d.m)?o:null}catch(e){return null}}
function smoSave(){if(!SMOD||GP.on)return;try{localStorage.setItem(SMOK,JSON.stringify({on:SMOON,d:SMOD}))}catch(e){}}
function smoStart(){SMOD=smoNew();SMOON=1;SMOF.l=0;smoSave();smoDot()}
function smoStop(){SMOON=0;SMOF.l=0;smoSave();smoDot()}
/* where and when this frame belongs */
function smoKey(n){if(!$('#start').hidden)return sxScr+'|st';if(!me||!MAP)return'?|no';const t=now();
 if(SMOF.map!==MAP.id){SMOF.map=MAP.id;SMOF.mt=n}if(ENT.on)return MAP.id+'|cv';if(n-SMOF.mt<5000)return MAP.id+'|in';if(!$('#dlg').hidden)return MAP.id+'|ui';if(others.size>=3)return MAP.id+'|pp';
 return MAP.id+(t-(me.atkA||-1e9)<3000||t-(me.huT||-1e9)<3000||me.cast?'|ft':'|no')}
function smoBegin(n){const dt=n-SMOF.l;if(SMOF.l&&SMOF.k&&dt>0&&dt<4000)smoAdd(dt);SMOF.l=n;SMOF.k='';SMOF.f.fill(0)}
function smoEnd(){SMOF.gm=gmTop();const n=performance.now();SMOF.f[5]+=n-PF.p;SMOF.ms=n-SMOF.l;SMOF.k=smoKey(n)}
function smoAdd(dt){const D=SMOD;if(!D)return;let b=D.b[SMOF.k];if(!b)b=D.b[SMOF.k]={n:0,T:0,D:0,s:[0,0,0,0,0,0],lg:0,mx:0,q:0,lk:0,mo:0,pl:0,h:{},c:{}};
 b.n++;b.T+=dt;b.D+=SMOF.ms;for(let i=0;i<6;i++)b.s[i]+=SMOF.f[i];b.q+=DRS;if(FPSC)b.lk++;if(dt>b.mx)b.mx=dt;const q=Math.min(200,Math.round(dt));b.h[q]=(b.h[q]||0)+1;
 if(!(b.n&63)){let m=0;if(me)for(const x of mobs.values())if(!x.dead)m++;b.mo=Math.max(b.mo,m);b.pl=Math.max(b.pl,others.size)}
 if(DRS!==SMOF.dq||!D.q){SMOF.dq=DRS;const Q=D.q||(D.q=[]);if(Q.length<60)Q.push([Math.round(D.T/1000),Math.round(DRS*100),SG.on?SG.m:0])}/* v0.99620: when the sharpness moved (second, %, trial) */
 if(SMOF.k.endsWith('|ui')){const W=D.w||(D.w={}),k=dlgKind||'?',w=W[k]||(W[k]=[0,0]);w[0]+=dt/1000;if(dt>50)w[1]++}
 D.T+=dt;const mi=Math.floor(D.T/6e4),M=D.m[mi]||(D.m[mi]=[0,0]);M[0]++;M[1]+=dt;
 if(dt>50){b.lg++;let c=SMOGPU;if(SMOF.ms>=dt*.5){let j=0;for(let i=1;i<6;i++)if(SMOF.f[i]>SMOF.f[j])j=i;c=SMOSN[j];if(j===1){const w=SMOF.gm;if(w)c+=':'+w.split(' ')[0]}}b.c[c]=(b.c[c]||0)+1;
  const H={d:Math.round(dt),w:Math.round(SMOF.ms),k:SMOF.k,c,s:Math.round(D.T/1000)};SMOF.rc.push([SMOF.l,SMOF.l+dt,H]);if(SMOF.rc.length>40)SMOF.rc.shift();D.h.push(H);if(D.h.length>24){D.h.sort((x,y)=>y.d-x.d);D.h.length=16}}
 if(D.T/1000>SMOMAX){smoStop();toast('บันทึกความลื่นครบ 60 นาทีแล้ว ดูผลได้ในเมนู GM')}}
/* the browser can say which script held a long frame (other than the frame's own drawing): the cause is then named */
try{if(typeof PerformanceObserver==='function'&&(PerformanceObserver.supportedEntryTypes||[]).includes('long-animation-frame'))new PerformanceObserver(L=>{if(!SMOON||!SMOD)return;for(const e of L.getEntries()){let x=null;for(const s of e.scripts||[])if(s.sourceFunctionName!=='draw'&&(!x||s.duration>x.duration))x=s;if(!x||x.duration<e.duration*.5)continue;
 for(const[a,z,H]of SMOF.rc)if(H.c===SMOGPU&&e.startTime<z&&e.startTime+e.duration>a){const nm='สคริปต์ '+(x.sourceFunctionName?String(x.sourceFunctionName):String(x.invoker||'?').replace('TimerHandler:','')+(x.sourceCharPosition>0?'@'+x.sourceCharPosition:'')).slice(0,28),b=SMOD.b[H.k];H.c=nm;if(b){b.c[SMOGPU]--;b.c[nm]=(b.c[nm]||0)+1}break}}}).observe({type:'long-animation-frame'})}catch(e){}
document.addEventListener('visibilitychange',()=>{SMOF.l=0;if(SMOON)smoSave()});addEventListener('pagehide',()=>{if(SMOON)smoSave()});
function smoTime(s){return Math.floor(s/60)+':'+String(Math.floor(s%60)).padStart(2,'0')}
function smoDot(){let e=SMOF.el;if(!SMOON){if(e)e.hidden=true;return}if(!e){e=SMOF.el=document.createElement('div');e.id='smodot';e.style.cssText='position:fixed;left:50%;top:calc(env(safe-area-inset-top,0px) + 1px);transform:translateX(-50%);z-index:60;pointer-events:none;font:600 9.5px/1.3 ui-monospace,Menlo,Consolas,monospace;color:#fff;background:rgba(150,20,30,.75);padding:0 6px;border-radius:7px';document.body.appendChild(e)}e.hidden=false;e.textContent='● '+smoTime((SMOD?SMOD.T:0)/1000)}
setInterval(()=>{if(!SMOON)return;smoDot();if(performance.memory&&SMOD){const m=Math.round(performance.memory.usedJSHeapSize/1048576);if(!SMOD.mem0)SMOD.mem0=m;SMOD.mem1=m}if(++SMOF.sv%10===0)smoSave()},1000);
/* --- sums --- */
function smoPct(h,p){const K=Object.keys(h).map(Number).sort((a,b)=>a-b);let n=0;for(const k of K)n+=h[k];let c=0;for(const k of K){c+=h[k];if(c>=n*p)return k}return 0}
function smoName(k){const[a,b]=k.split('|');return b==='st'?(SMOT[a]||a):(MAPS[a]?MAPS[a].n:a)+' · '+(SMOM[b]||b)}
function smoSum(D){const R=[],A={n:0,T:0,lg:0,mx:0,h:{},c:{}};for(const[k,b]of Object.entries(D.b)){A.n+=b.n;A.T+=b.T;A.lg+=b.lg;A.mx=Math.max(A.mx,b.mx);for(const q in b.h)A.h[q]=(A.h[q]||0)+b.h[q];for(const q in b.c)if(b.c[q]>0)A.c[q]=(A.c[q]||0)+b.c[q];
  if(b.T<3000)continue;const top=Object.entries(b.c).filter(x=>x[1]>0).sort((x,y)=>y[1]-x[1])[0];R.push({k,sec:b.T/1000,fps:b.n*1000/b.T,p99:smoPct(b.h,.99),lgm:b.lg*6e4/b.T,mx:b.mx,dr:b.D/b.n,gp:Math.max(0,(b.T-b.D)/b.n),s:b.s.map(v=>v/b.n),q:b.q/b.n,lk:b.lk/b.n,mo:b.mo,pl:b.pl,top:top?top[0]:''})}
 R.sort((x,y)=>x.fps-y.fps-(x.lgm-y.lgm)*.6);return{A,R}}
let SMOG=null;function smoGpu(){if(SMOG!==null)return SMOG;SMOG='';try{const x=document.createElement('canvas').getContext('webgl'),e=x&&x.getExtension('WEBGL_debug_renderer_info');if(x)SMOG=String(x.getParameter(e?e.UNMASKED_RENDERER_WEBGL:x.RENDERER)||'').replace(/^ANGLE \((.*)\)$/,'$1').split(',').slice(0,2).join(' ').slice(0,44);const l=x&&x.getExtension('WEBGL_lose_context');if(l)l.loseContext()}catch(e){}return SMOG}
const smoChr=()=>(navigator.userAgent.match(/Chrome\/(\d+)/)||[])[1]||'?';
function smoShow(){if(SMOON)smoSave();const D=SMOD;if(!D||!(D.T>0)){toast('ยังไม่มีผลที่บันทึกไว้');return}const{A,R}=smoSum(D),c=(v,a,b)=>v<=a?'#7dffa0':v<=b?'#ffd36a':'#ff8a8a',sp=(v,a,b,s)=>`<span style="color:${c(v,a,b)}">${s}</span>`,fps=A.n*1000/A.T,p99=smoPct(A.h,.99),H=D.h.slice().sort((x,y)=>y.d-x.d).slice(0,4),C=Object.entries(A.c).sort((x,y)=>y[1]-x[1]).slice(0,5),mn=D.m.filter(Boolean).map(m=>m[0]*1000/m[1]).slice(-60);
 const bw=Math.min(14,Math.floor(320/Math.max(1,mn.length))-1),bars=mn.map(v=>`<i style="width:${bw}px;height:${Math.max(2,Math.min(60,v)*.4).toFixed(0)}px;margin-right:1px;background:${c(-v,-55,-40)}"></i>`).join('');
 const td='padding:2px 3px;border-top:1px solid rgba(255,255,255,.1);text-align:right;white-space:nowrap',tl='padding:2px 3px;border-top:1px solid rgba(255,255,255,.1);text-align:left',th='text-align:right';
 let e=$('#smosum');if(!e){e=document.createElement('div');e.id='smosum';document.body.appendChild(e)}e.style.cssText='position:fixed;inset:0;z-index:95;background:#0d1326;color:#e8eeff;overflow:auto;padding:calc(env(safe-area-inset-top,0px) + 10px) 10px calc(env(safe-area-inset-bottom,0px) + 10px);font:400 11px/1.35 Mitr,sans-serif';
 const bt=(k,l,f)=>`<button data-smo="${k}" style="flex:${f};padding:9px 4px;font:500 12px Mitr,sans-serif;color:#fff;background:#2c3a6a;border:1px solid #5a6cab;border-radius:9px">${l}</button>`;
 e.innerHTML=`<div style="max-width:560px;margin:0 auto"><div style="font:600 15px Mitr,sans-serif;color:#ffe08a">📋 ผลความลื่น <span style="font-size:11px;color:#a8b4d8">v${esc(D.v)} · ${smoTime(D.T/1000)} นาที</span></div>
 <div style="color:#9aa6c8;font-size:9.5px">${innerWidth}×${innerHeight} @${+devicePixelRatio.toFixed(2)} · CPU ${navigator.hardwareConcurrency||'?'} · RAM ${navigator.deviceMemory||'?'}GB · ${esc(smoGpu())} · Chrome ${esc(smoChr())} · ${['ต่ำ','กลาง','สูง'][GFX]||''}${D.mem1?` · ${D.mem0}→${D.mem1}MB`:''}</div>
 <div style="margin:5px 0;font-size:13px">FPS ${sp(-fps,-55,-40,`<b>${fps.toFixed(0)}</b>`)} · 1% ช้าสุด ${sp(p99,25,50,`<b>${p99}</b>`)}ms · ค้าง ${sp(A.lg*6e4/A.T,1,6,`<b>${A.lg}</b>`)} ครั้ง · นานสุด ${sp(A.mx,50,120,`<b>${A.mx.toFixed(0)}</b>`)}ms</div>
 <table style="width:100%;border-collapse:collapse;font-size:10.5px"><tr style="color:#9aa6c8"><td>ช่วง (แย่สุดอยู่บน)</td><td style="${th}">FPS</td><td style="${th}">1%</td><td style="${th}">ค้าง/น.</td><td style="${th}">วาด</td><td style="${th}">จอ</td></tr>
 ${R.slice(0,14).map(r=>`<tr><td style="${tl}">${esc(smoName(r.k))}<span style="color:#8a96b8"> ${smoTime(r.sec)}${r.pl>2?` · ${r.pl+1} คน`:''}${r.lk>.3?' · ล็อก30':''}${r.q<.95?` · ภาพ ${Math.round(r.q*100)}%`:''}${r.top?` · ${esc(r.top)}`:''}</span></td><td style="${td}">${sp(-r.fps,-55,-40,`<b>${r.fps.toFixed(0)}</b>`)}</td><td style="${td}">${sp(r.p99,25,50,r.p99)}</td><td style="${td}">${sp(r.lgm,1,6,r.lgm.toFixed(r.lgm<10?1:0))}</td><td style="${td}">${sp(r.dr,8,16,r.dr.toFixed(1))}</td><td style="${td}">${r.gp.toFixed(0)}</td></tr>`).join('')||`<tr><td colspan="6" style="${tl}">ข้อมูลยังน้อยเกินไป เล่นต่ออีกนิด</td></tr>`}</table>
 ${gwLog.length?`<div style="margin-top:6px;color:#ffb0a0">⚠️ ${esc(gwLine())}</div>`:''}
 ${C.length?`<div style="margin-top:6px"><b style="color:#ffe08a">สาเหตุที่ค้าง</b> ${C.map(x=>`${esc(x[0])} ${x[1]}`).join(' · ')}</div>`:''}
 ${H.length?`<div style="margin-top:3px"><b style="color:#ffe08a">ค้างนานสุด</b> ${H.map(h=>`${h.d}ms ${esc(smoName(h.k))} (${esc(h.c)}, ${smoTime(h.s)})`).join(' · ')}</div>`:''}
 ${D.snd?`<div style="margin-top:6px"><b style="color:#ffe08a">เสียง</b> ${esc(smoSnd(D.snd))}</div>`:''}
 ${mn.length>1?`<div style="margin-top:6px"><b style="color:#ffe08a">FPS ทีละนาที</b><div style="height:26px;display:flex;align-items:flex-end">${bars}</div></div>`:''}
 <div style="display:flex;gap:6px;margin-top:9px">${bt('x','ปิด',1)}${bt('copy','คัดลอกรายละเอียด',1.6)}${SMOON?bt('stop','หยุดบันทึก',1.2):''}</div></div>`;
 e.onclick=async ev=>{ev.stopPropagation();const b=ev.target.closest('[data-smo]');if(!b)return;const k=b.dataset.smo;if(k==='x')e.remove();else if(k==='stop'){smoStop();smoShow()}else if(k==='copy'){try{await navigator.clipboard.writeText(smoText(D));toast('คัดลอกแล้ว วางในแชทได้เลย')}catch(er){toast('คัดลอกไม่ได้ ใช้ภาพหน้าจอแทน')}}}}
/* the same as text, with the parts of a frame, for a closer look */
function smoSnd(S){const L=Object.entries(S.s).filter(x=>x[1][0]).sort((x,y)=>y[1][1]-x[1][1]),T=L.filter(x=>/_/.test(x[0])&&!/_[dn]$/.test(x[0])),E=Object.entries(S.e),w=x=>x?`${(x[1][1]/1000).toFixed(1)} วิ (${x[0]})`:'-';return`เพลงเล่นได้ ${T.length} · เริ่มช้าสุด ${w(T[0])} · บรรยากาศ ${L.length-T.length} · ช้าสุด ${w(L.find(x=>!T.includes(x)))} · โหลดพลาด ${E.reduce((a,x)=>a+x[1],0)}${E.length?' ('+E.map(x=>x[0]).join(' ')+')':''} · ใช้สูงสุด ${S.mb}MB`}
function smoText(D){const{A,R}=smoSum(D),f=v=>+v.toFixed(1);return'LUMINA-PERF v'+D.v+' '+smoTime(D.T/1000)+' | '+[innerWidth+'x'+innerHeight+'@'+f(devicePixelRatio),'cpu'+navigator.hardwareConcurrency,'ram'+navigator.deviceMemory,smoGpu(),'Chrome '+smoChr(),'gfx'+GFX,'fps'+FPM,D.mem0+'>'+D.mem1].join(' | ')+'\nall '+JSON.stringify({fps:f(A.n*1000/A.T),p99:smoPct(A.h,.99),lg:A.lg,mx:f(A.mx),c:A.c})+'\n'+R.map(r=>[r.k,Math.round(r.sec)+'s','fps'+f(r.fps),'p99 '+r.p99,'lg/m '+f(r.lgm),'mx '+Math.round(r.mx),'draw '+f(r.dr),'rest '+f(r.gp),'parts '+r.s.map(f).join('/'),'q'+f(r.q*100),'lock'+f(r.lk),'mob'+r.mo,'pl'+r.pl,JSON.stringify(D.b[r.k].c)].join(' ')).join('\n')+'\nworst '+D.h.slice().sort((x,y)=>y.d-x.d).slice(0,12).map(h=>[h.d,h.w,h.k,h.c,h.s].join(',')).join(' ; ')+(gwLog.length?'\ngpu '+JSON.stringify(gwLog):'')+(D.w?'\nwin '+JSON.stringify(Object.fromEntries(Object.entries(D.w).map(([k,v])=>[k,[Math.round(v[0]),v[1]]]))):'')+(D.q?'\nsharp '+JSON.stringify(D.q):'')+'\n'+poseTxt()+(D.snd?'\nsnd '+JSON.stringify(D.snd):'')+'\nmin '+D.m.map(m=>m?Math.round(m[0]*1000/m[1]):0).join(',')}
/* go on after a reload */
{const o=smoLoad();if(o){SMOD=o.d;if(o.on&&SMOD.T/1000<SMOMAX){SMOON=1;setTimeout(smoDot,0)}}}
