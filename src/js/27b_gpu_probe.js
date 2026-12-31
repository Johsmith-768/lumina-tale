/* ---------- v0.9.66 GM device test (v0.9.69: paired A/B) — what fills the "การ์ดจอ/อื่น" part of a frame ----------
   Each setup is measured right after a "ปกติ" run (1 s settle + 3 s measure each), and the table shows the setup's FPS,
   the neighbouring normal FPS and the difference, so a phone that heats up during the test still compares fairly.
   While it runs, auto 30-fps lock, auto glow-off and dynamic resolution are paused. Setups switch things off for the
   test only: canvas shadow glow, additive light blending, atmosphere passes, the HTML HUD, full resolution. */
const GP={on:0,dr:0,dn:0,fr:0,ok:0,lt:0,last:0,res:[],cfg:null,el:null,lr:0};
const GPO={atmo,darkness,emiPass};
const GPD={sb:Object.getOwnPropertyDescriptor(CanvasRenderingContext2D.prototype,'shadowBlur'),gc:Object.getOwnPropertyDescriptor(CanvasRenderingContext2D.prototype,'globalCompositeOperation')};
let CVOP=0;
{const _pf=perfFrame;perfFrame=function(ms){if(GP.on){GP.dr+=ms;GP.dn++}return _pf(ms)}}
try{new PerformanceObserver(l=>{if(GP.on)for(const e of l.getEntries())GP.lt+=e.duration}).observe({entryTypes:['longtask']})}catch(e){}
function gpSet(c){const P=CanvasRenderingContext2D.prototype;
 Object.defineProperty(P,'shadowBlur',c.ns?{configurable:true,get(){return 0},set(v){GPD.sb.set.call(this,0)}}:GPD.sb);
 Object.defineProperty(P,'globalCompositeOperation',c.nl?{configurable:true,get(){return GPD.gc.get.call(this)},set(v){GPD.gc.set.call(this,v==='lighter'||v==='screen'?'source-over':v)}}:GPD.gc);
 {const B=document.body.classList;B.toggle('gpNoHud',!!c.nh);B.toggle('gpNoR',!!c.nr);B.toggle('gpNoL',!!c.nL);B.toggle('gpNoB',!!c.nb)}MMOFF=c.mf||c.nr||c.nh?1:0;if(!GP.lb)GP.lb=[label,npcTag];label=c.nt?()=>40:GP.lb[0];npcTag=c.nt?()=>{}:GP.lb[1];
 atmo=c.na?()=>{}:GPO.atmo;darkness=c.na?()=>{}:GPO.darkness;emiPass=c.na?()=>{EMQ.length=0}:GPO.emiPass;{const a=document.getElementById('atmo');if(a)a.style.visibility=c.na?'hidden':''}
 if(!GP.fx0)GP.fx0=[addFx,VFX,num];addFx=c.nx?()=>{}:GP.fx0[0];VFX=c.nx?()=>{}:GP.fx0[1];num=c.nu?()=>{}:GP.fx0[2];if(GP.on){if(c.rc){SMOD=smoNew();SMOON=1}else SMOON=0;SMOF.l=0;smoDot()}GP.lr=GPLR=c.lr||0;EDO=c.eo?1:0;resize()}
/* v0.9.9953: each piece of the screen on its own, and long frames (over 40 ms) counted per minute */
const GPW=[['ยืนนิ่ง',{st:1}],['เปิดตัวบันทึก',{rc:1}],['หยุดวาดแผนที่',{mf:1}],['ซ่อน HUD',{nh:1}],['ไม่มีป้ายชื่อ',{nt:1}],['ไม่มีแสงบวก',{nl:1}],['ไม่มีบรรยากาศ',{na:1}],['ความละเอียด 1x',{lr:1}],['ปิดทั้งหมด',{ns:1,nl:1,na:1,nh:1,nt:1,lr:1}]];
/* v0.9.9954 the character walks round the spot by itself: a walk moves the whole picture, standing still hides that cost */
/* v0.9.9958 the same in a fight: the character goes for the nearest monster and uses the blows of page 1 in turn; HP and SP stay full meanwhile. What is switched off is different: buttons, numbers, effects */
/* v0.9.9959: buttons, HUD, numbers and atmosphere made no difference on the phone; resolution did, so it is asked in steps */
const GPF=[['ความละเอียด 1.44x',{lr:1.44}],['ความละเอียด 1x',{lr:1}],['ไม่มีเอฟเฟกต์',{nx:1}],['ซ่อน HUD',{nh:1}],['ลืมท่า ขอบใหม่',{cl:1}],['ลืมท่า ขอบเดิม',{cl:1,eo:1}],['ลืมท่า 1x',{cl:1,lr:1}],['ปิดทั้งหมด',{ns:1,nl:1,na:1,nh:1,nu:1,nx:1,lr:1}]];
function gpFight(){const D=der(me),t=now();me.hp=D.mhp;me.sp=D.msp;let m=me.at&&mobs.get(me.at);if(!m||m.dead){m=nearestMob(900);if(m)me.at=m.id}if(!m)return false;if(t-(GP.ct||0)>900&&!me.cast&&!me.pend){GP.ct=t;const L=me.hot.slice(0,8).filter(h=>SKL[h]&&skCat(h)==='atk');if(L.length)try{useSk(L[GP.ci=((GP.ci||0)+1)%L.length])}catch(e){}}return true}
/* cl: all kept poses are thrown away every second, so the cost of making them shows */
function gpWalk(){if(!me||me.dead||!GP.p0)return;if(GP.cfg&&GP.cfg.cl&&now()-(GP.cl||0)>1000){GP.cl=now();for(const[k,F]of HFS)hDrop(HFS,k,F);HFB=0;HLD.clear();HMF=null}if(GP.ft&&gpFight())return;const[x,y]=GP.p0;if(GP.cfg&&GP.cfg.st){me.tx=me.x;me.ty=me.y;return}if(me.at)me.at=null;const a=Math.hypot(me.x-x,me.y-y)<60?0:Math.atan2(me.y-y,me.x-x)+.8;me.tx=cl(x+Math.cos(a)*230,80,WS-80);me.ty=cl(y+Math.sin(a)*230,80,WS-80)}
const gpText=()=>'LUMINA-AB v'+VER+' | '+innerWidth+'x'+innerHeight+'@'+devicePixelRatio+' | gfx'+GFX+' | '+(MAP?MAP.id:'')+(GP.ft?' fight '+me.c:' walk')+' | '+smoGpu()+' | shelf '+Math.round(HFB/1048576)+'/'+Math.round(HFMAX/1048576)+' MB '+HFS.size+' mem '+(navigator.deviceMemory||'?')+' '+(me&&me.eq.wing?'wings':'no wings')+' '+(me&&der(me).wt||'')+' '+poseTxt()+'\nnew/min '+(GP.bn||[]).join(' ')+'\nbase '+GP.base.map((b,i)=>b.toFixed(1)+'/'+(GP.bst[i]||0).toFixed(0)).join(' ')+'\n'+GP.res.map(r=>[r[0],'fps '+r[1].toFixed(1)+' ('+r[2].toFixed(1)+')','long/min '+r[7].toFixed(0)+' ('+r[8].toFixed(0)+')','draw '+r[4].toFixed(1),'new '+(r[9]||0).toFixed(0)].join(' | ')).join('\n');
function gpuProbe(ft){if(GP.on||!me)return;GP.ft=ft===1?1:0;const GPC=GP.ft?GPF:GPW,MS=GP.ft?4000:3000;smoSave();GP.sm=[SMOD,SMOON];GP.p0=[me.x,me.y];GP.on=1;GP.ng=NOGLW;NOGLW=0;GP.fc=FPSC;FPSC=0;GP.res=[];GP.base=[];GP.bst=[];GP.lc=0;const CE=document.createElement;document.createElement=function(n){if(n==='canvas')GP.lc=performance.now();return CE.apply(this,arguments)};gpPanel(GP.ft?'กำลังทดสอบ… ตัวละครจะสู้เอง ไม่ต้องแตะจอ (~2 นาที)':'กำลังทดสอบ… ตัวละครจะเดินวนเอง ไม่ต้องแตะจอ (~2 นาที)');
 const seq=[];for(let i=0;i<GPC.length;i++){seq.push([-1,{}]);seq.push([i,GPC[i][1]])}
 let s=-1,t0=0,phase=0,cur=null;
 const fin=()=>{document.createElement=CE;gpSet({});[SMOD,SMOON]=GP.sm;SMOF.l=0;smoDot();if(me){me.tx=GP.p0[0];me.ty=GP.p0[1]}NOGLW=GP.ng||0;FPSC=GP.fc||0;GP.on=0;GP.tst=null;GW.cb=t=>{GP.tst=t;if(GP.el)gpPanel()};GW.ask=1;gpPanel();try{localStorage.setItem('lumina-gpuprobe',JSON.stringify({t:Date.now(),ua:navigator.userAgent,ver:VER,gfx:GFX,res:GP.res}))}catch(e){}};
 const tick=ts=>{if(!GP.on)return;FPSC=0;if(ts-(GP.wt||0)>150){GP.wt=ts;gpWalk()}
  if(s<0||(phase?ts-t0>MS:ts-t0>1000&&(ts-GP.lc>700||ts-t0>6000))){
   if(phase&&cur){const sec=(ts-t0)/1000,fps=GP.fr/sec,dr=GP.dn?GP.dr/GP.dn:0,ok=GP.fr?GP.ok*100/GP.fr:0;
    const st=GP.st*60/sec;if(cur[0]<0){GP.base.push(fps);(GP.bn=GP.base.length<2?[]:GP.bn).push(Math.round((HFN-GP.hn)*60/sec));GP.bst.push(st)}else{const b=GP.base[GP.base.length-1]||fps;GP.res.push([GPC[cur[0]][0],fps,b,fps-b,dr,ok,GP.lt/sec,st,GP.bst[GP.bst.length-1]||0,(HFN-GP.hn)*60/sec])}gpPanel()}
   if(phase||s<0){s++;phase=0;if(s>=seq.length){fin();return}cur=seq[s];GP.cfg=cur[1];gpSet(GP.cfg)}else phase=1;
   t0=ts;GP.hn=HFN;GP.st=GP.fr=GP.ok=GP.dr=GP.dn=GP.lt=0;GP.last=ts}
  else{const d=ts-GP.last;GP.last=ts;if(phase){GP.fr++;if(d<20)GP.ok++;if(d>40)GP.st++}}
  requestAnimationFrame(tick)};
 requestAnimationFrame(tick)}
function gpPanel(msg){let e=GP.el;if(!e){e=GP.el=document.createElement('div');e.id='gpP';e.style.cssText='position:fixed;left:8px;right:8px;top:calc(env(safe-area-inset-top,0px) + 70px);z-index:99;background:rgba(8,10,24,.92);color:#e8ecff;font:11px/1.5 ui-monospace,monospace;padding:10px 12px;border-radius:12px;border:1px solid rgba(255,255,255,.2);white-space:pre-wrap';document.body.appendChild(e)}
 const c=(v,a,b)=>v>=a?'#7dffa0':v>=b?'#ffd36a':'#ff7a7a',sg=v=>(v>=0?'+':'')+v.toFixed(0),
  rows=GP.res.map(r=>`${r[0].padEnd(14,' ')} ${r[1].toFixed(0).padStart(3)}  ${r[2].toFixed(0).padStart(3)}  <span style="color:${c(r[3],5,-2)}">${sg(r[3]).padStart(4)}</span>  ${r[7].toFixed(0).padStart(4)} ${r[8].toFixed(0).padStart(4)}  ${r[4].toFixed(1).padStart(4)}`).join('\n'),
  bs=GP.base.length?`ปกติ ${GP.base[0].toFixed(0)} → ${GP.base[GP.base.length-1].toFixed(0)} fps (ตกลง = เครื่องร้อน)`:'';
 e.innerHTML=`<b>🧪 ทดสอบการ์ดจอ</b> v${VER} · กราฟิก ${['ต่ำ','กลาง','สูง'][GFX]} · ${innerWidth}x${innerHeight} @${devicePixelRatio}\n${msg||(GP.on?'กำลังทดสอบ…':'เสร็จแล้ว · กดคัดลอกแล้ววางในแชทได้เลย')}\n${bs}\n<span style="color:#9aa6c8">ชุดทดสอบ       FPS ปกติ ต่าง  สะดุด/น. ปกติ  วาด</span>\n${rows}${GP.on?'':(GP.tst?`\nคำสั่งเดี่ยว ms · สี ${GP.tst.fill} · ลาย ${GP.tst.pat} · ภาพ ${GP.tst.cpu}/${GP.tst.gpu}\n${esc(smoGpu())}`:'')+(gwLog.length?'\n⚠️ '+esc(gwLine()):'')}${GP.on?'':'\n<span style="display:flex;gap:6px;margin-top:8px"><button id="gpC" style="flex:2;padding:9px">คัดลอกผล</button><button id="gpX" style="flex:1;padding:9px">ปิด</button></span>'}`;
 const x=e.querySelector('#gpX');if(x)x.onclick=()=>{e.remove();GP.el=null};const y=e.querySelector('#gpC');if(y)y.onclick=async()=>{try{await navigator.clipboard.writeText(gpText());toast('คัดลอกแล้ว วางในแชทได้เลย')}catch(er){toast('คัดลอกไม่ได้ ใช้ภาพหน้าจอแทน')}}}
