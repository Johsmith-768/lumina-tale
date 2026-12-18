/* ---------- v0.9.66 GM device test: finds what fills the "การ์ดจอ/อื่น" part of a frame ----------
   Runs 6 setups for 5 s each (1 s settle + 4 s measure) and shows FPS, draw ms, other ms, % of frames on time (<20 ms)
   and long tasks. Setups switch things off for the test only: canvas shadow glow, additive light blending,
   the HTML HUD, full resolution. The opaque-canvas option (alpha:false) needs a reload, so it is a separate toggle. */
const GP={on:0,dr:0,dn:0,fr:0,ok:0,lt:0,last:0,res:[],cfg:null,el:null};
const GPO={atmo,darkness,emiPass};
const GPD={sb:Object.getOwnPropertyDescriptor(CanvasRenderingContext2D.prototype,'shadowBlur'),gc:Object.getOwnPropertyDescriptor(CanvasRenderingContext2D.prototype,'globalCompositeOperation')};
let CVOP=0;try{CVOP=localStorage.getItem('lumina-cvop')==='1'?1:0}catch(e){}
{const _pf=perfFrame;perfFrame=function(ms){if(GP.on){GP.dr+=ms;GP.dn++}return _pf(ms)}}
try{new PerformanceObserver(l=>{if(GP.on)for(const e of l.getEntries())GP.lt+=e.duration}).observe({entryTypes:['longtask']})}catch(e){}
function gpSet(c){const P=CanvasRenderingContext2D.prototype;
 Object.defineProperty(P,'shadowBlur',c.ns?{configurable:true,get(){return 0},set(v){GPD.sb.set.call(this,0)}}:GPD.sb);
 Object.defineProperty(P,'globalCompositeOperation',c.nl?{configurable:true,get(){return GPD.gc.get.call(this)},set(v){GPD.gc.set.call(this,v==='lighter'||v==='screen'?'source-over':v)}}:GPD.gc);
 GBOFF=c.gb?0:1;document.body.classList.toggle('gpNoHud',!!c.nh);
 atmo=c.na?()=>{}:GPO.atmo;darkness=c.na?()=>{}:GPO.darkness;emiPass=c.na?()=>{EMQ.length=0}:GPO.emiPass;{const a=document.getElementById('atmo');if(a)a.style.visibility=c.na?'hidden':''}
 if(c.lr){DPR=1;if(cv.width!==W)cv.width=W;if(cv.height!==H)cv.height=H}else resize()}
const GPC=[['ปกติ',{}],['เงาแบบรวม',{gb:1}],['ไม่มีเงาเรือง',{ns:1}],['ไม่มีแสงบวก',{nl:1}],['ไม่มีบรรยากาศ',{na:1}],['ซ่อน HUD',{nh:1}],['ความละเอียด 1x',{lr:1}],['ปิดทั้งหมด',{ns:1,nl:1,na:1,nh:1,lr:1}],['ปกติ (ซ้ำ)',{}]];
function gpuProbe(){if(GP.on)return;GP.on=1;GP.ng=NOGLW;NOGLW=0;GP.res=[];gpPanel('กำลังทดสอบ… อยู่นิ่งๆ ไม่ต้องแตะจอ (~45 วินาที)');let i=-1,t0=0,phase=0;
 const tick=ts=>{if(!GP.on)return;
  if(i<0||ts-t0>(phase?4000:1000)){
   if(phase&&i>=0){const s=(ts-t0)/1000,fps=GP.fr/s,dr=GP.dn?GP.dr/GP.dn:0;GP.res.push([GPC[i][0],fps,dr,Math.max(0,1000/Math.max(fps,1)-dr),GP.fr?GP.ok*100/GP.fr:0,GP.lt/s]);gpPanel()}
   if(phase||i<0){i++;phase=0;if(i>=GPC.length){gpSet({});NOGLW=GP.ng||0;GP.on=0;gpPanel();try{localStorage.setItem('lumina-gpuprobe',JSON.stringify({t:Date.now(),ua:navigator.userAgent,cvop:CVOP,gfx:GFX,res:GP.res}))}catch(e){}return}GP.cfg=GPC[i][1];gpSet(GP.cfg)}else phase=1;
   t0=ts;GP.fr=GP.ok=GP.dr=GP.dn=GP.lt=0;GP.last=ts}
  else{if(GP.cfg&&GP.cfg.lr&&cv.width!==W)gpSet(GP.cfg);const d=ts-GP.last;GP.last=ts;if(phase){GP.fr++;if(d<20)GP.ok++}}
  requestAnimationFrame(tick)};
 requestAnimationFrame(tick)}
function gpPanel(msg){let e=GP.el;if(!e){e=GP.el=document.createElement('div');e.id='gpP';e.style.cssText='position:fixed;left:8px;right:8px;top:calc(env(safe-area-inset-top,0px) + 70px);z-index:99;background:rgba(8,10,24,.92);color:#e8ecff;font:12px/1.45 ui-monospace,monospace;padding:10px 12px;border-radius:12px;border:1px solid rgba(255,255,255,.2);white-space:pre-wrap';document.body.appendChild(e)}
 const c=(v,a,b)=>v<=a?'#7dffa0':v<=b?'#ffd36a':'#ff7a7a',rows=GP.res.map(r=>`${r[0].padEnd(14,' ')} <span style="color:${c(-r[1],-55,-40)}">${r[1].toFixed(0).padStart(3)}</span>  ${r[2].toFixed(1).padStart(5)}  <span style="color:${c(r[3],8,20)}">${r[3].toFixed(1).padStart(5)}</span>  ${r[4].toFixed(0).padStart(3)}%  ${r[5].toFixed(0).padStart(3)}`).join('\n');
 e.innerHTML=`<b>🧪 ทดสอบการ์ดจอ</b> v${VER} · กราฟิก ${['ต่ำ','กลาง','สูง'][GFX]} · ${innerWidth}x${innerHeight} @${devicePixelRatio}\n${msg||(GP.on?'กำลังทดสอบ…':'เสร็จแล้ว · แคปจอส่งให้ทีมได้เลย')}\n<span style="color:#9aa6c8">ชุดทดสอบ        FPS  วาด  อื่นๆ  ทันเวลา งานยาว</span>\n${rows}${GP.on?'':'\n<button id="gpX" style="margin-top:8px;width:100%">ปิด</button>'}`;
 const x=e.querySelector('#gpX');if(x)x.onclick=()=>{e.remove();GP.el=null}}
