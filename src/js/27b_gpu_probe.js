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
 document.body.classList.toggle('gpNoHud',!!c.nh);
 atmo=c.na?()=>{}:GPO.atmo;darkness=c.na?()=>{}:GPO.darkness;emiPass=c.na?()=>{EMQ.length=0}:GPO.emiPass;{const a=document.getElementById('atmo');if(a)a.style.visibility=c.na?'hidden':''}
 GP.lr=GPLR=c.lr?1:0;resize()}
const GPC=[['ไม่มีเงาเรือง',{ns:1}],['ไม่มีแสงบวก',{nl:1}],['ไม่มีบรรยากาศ',{na:1}],['ซ่อน HUD',{nh:1}],['ความละเอียด 1x',{lr:1}],['ปิดทั้งหมด',{ns:1,nl:1,na:1,nh:1,lr:1}]];
function gpuProbe(){if(GP.on)return;GP.on=1;GP.ng=NOGLW;NOGLW=0;GP.fc=FPSC;FPSC=0;GP.res=[];GP.base=[];GP.lc=0;const CE=document.createElement;document.createElement=function(n){if(n==='canvas')GP.lc=performance.now();return CE.apply(this,arguments)};gpPanel('กำลังทดสอบ… อยู่นิ่งๆ ไม่ต้องแตะจอ (~1-2 นาที)');
 const seq=[];for(let i=0;i<GPC.length;i++){seq.push([-1,{}]);seq.push([i,GPC[i][1]])}
 let s=-1,t0=0,phase=0,cur=null;
 const fin=()=>{document.createElement=CE;gpSet({});NOGLW=GP.ng||0;FPSC=GP.fc||0;GP.on=0;GP.tst=null;GW.cb=t=>{GP.tst=t;if(GP.el)gpPanel()};GW.ask=1;gpPanel();try{localStorage.setItem('lumina-gpuprobe',JSON.stringify({t:Date.now(),ua:navigator.userAgent,ver:VER,gfx:GFX,res:GP.res}))}catch(e){}};
 const tick=ts=>{if(!GP.on)return;FPSC=0;
  if(s<0||(phase?ts-t0>3000:ts-t0>1000&&(ts-GP.lc>700||ts-t0>6000))){
   if(phase&&cur){const sec=(ts-t0)/1000,fps=GP.fr/sec,dr=GP.dn?GP.dr/GP.dn:0,ok=GP.fr?GP.ok*100/GP.fr:0;
    if(cur[0]<0)GP.base.push(fps);else{const b=GP.base[GP.base.length-1]||fps;GP.res.push([GPC[cur[0]][0],fps,b,fps-b,dr,ok,GP.lt/sec])}gpPanel()}
   if(phase||s<0){s++;phase=0;if(s>=seq.length){fin();return}cur=seq[s];GP.cfg=cur[1];gpSet(GP.cfg)}else phase=1;
   t0=ts;GP.fr=GP.ok=GP.dr=GP.dn=GP.lt=0;GP.last=ts}
  else{const d=ts-GP.last;GP.last=ts;if(phase){GP.fr++;if(d<20)GP.ok++}}
  requestAnimationFrame(tick)};
 requestAnimationFrame(tick)}
function gpPanel(msg){let e=GP.el;if(!e){e=GP.el=document.createElement('div');e.id='gpP';e.style.cssText='position:fixed;left:8px;right:8px;top:calc(env(safe-area-inset-top,0px) + 70px);z-index:99;background:rgba(8,10,24,.92);color:#e8ecff;font:12px/1.45 ui-monospace,monospace;padding:10px 12px;border-radius:12px;border:1px solid rgba(255,255,255,.2);white-space:pre-wrap';document.body.appendChild(e)}
 const c=(v,a,b)=>v>=a?'#7dffa0':v>=b?'#ffd36a':'#ff7a7a',sg=v=>(v>=0?'+':'')+v.toFixed(0),
  rows=GP.res.map(r=>`${r[0].padEnd(14,' ')} ${r[1].toFixed(0).padStart(3)}  ${r[2].toFixed(0).padStart(3)}  <span style="color:${c(r[3],5,-2)}">${sg(r[3]).padStart(4)}</span>  ${r[4].toFixed(1).padStart(5)}  ${r[5].toFixed(0).padStart(3)}%`).join('\n'),
  bs=GP.base.length?`ปกติ ${GP.base[0].toFixed(0)} → ${GP.base[GP.base.length-1].toFixed(0)} fps (ตกลง = เครื่องร้อน)`:'';
 e.innerHTML=`<b>🧪 ทดสอบการ์ดจอ</b> v${VER} · กราฟิก ${['ต่ำ','กลาง','สูง'][GFX]} · ${innerWidth}x${innerHeight} @${devicePixelRatio}\n${msg||(GP.on?'กำลังทดสอบ…':'เสร็จแล้ว · แคปจอส่งให้ทีมได้เลย')}\n${bs}\n<span style="color:#9aa6c8">ชุดทดสอบ        FPS ปกติ  ต่าง   วาด ทันเวลา</span>\n${rows}${GP.on?'':(GP.tst?`\nคำสั่งเดี่ยว ms · สี ${GP.tst.fill} · ลาย ${GP.tst.pat} · ภาพ ${GP.tst.cpu}/${GP.tst.gpu}\n${esc(smoGpu())}`:'')+(gwLog.length?'\n⚠️ '+esc(gwLine()):'')}${GP.on?'':'\n<button id="gpX" style="margin-top:8px;width:100%">ปิด</button>'}`;
 const x=e.querySelector('#gpX');if(x)x.onclick=()=>{e.remove();GP.el=null}}
