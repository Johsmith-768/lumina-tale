/* ===== v0.9.9944 feel of a hard hit, screen stays on, size of buttons and texts =====
   HS: the picture (only the picture, the game itself runs on) stands still for a moment on a hard hit of mine; never on a slow phone, at most once in 0.9 s */
const FEEL={hs:1,vb:1,wk:1,uz:1};try{const v=JSON.parse(localStorage.getItem('lumina-feel')||'{}');for(const k of['hs','vb','wk'])if(v[k]===0)FEEL[k]=0;if([0,1,2].includes(v.uz))FEEL.uz=v.uz;if(['r','l','row'].includes(v.bm))FEEL.bm=v.bm}catch(e){}
const feelSave=()=>{try{localStorage.setItem('lumina-feel',JSON.stringify(FEEL))}catch(e){}};
const HS={a:0,b:0,l:-1e9,n:0},FVB={l:-1e9};
function feelStop(ms,dl){if(!FEEL.hs||vPerf>24)return;const t=performance.now()+(dl||0);if(t-HS.l<900)return;HS.l=t;HS.a=t;HS.b=t+ms}
function feelBuzz(p,w){if(!FEEL.vb||!navigator.vibrate||document.hidden)return;const t=performance.now();if(!w&&t-FVB.l<350)return;FVB.l=t;try{navigator.vibrate(p)}catch(e){}}
/* my own hit lands after dl ms: hard = a critical above my usual damage, or far above it */
function feelHit(dmg,crit,dl){if(!(dAvg>0)||!(crit&&dmg>dAvg*1.5||dmg>dAvg*2.5))return;feelStop(50,dl);if(dl>30)setTimeout(()=>feelBuzz(12),dl);else feelBuzz(12)}
/* true = leave the last picture on the screen for this frame */
function feelHold(n){if(!(n>=HS.a&&n<HS.b))return false;HS.n++;return true}
/* the screen does not go dark while playing; after 10 minutes without a touch the phone may do as it likes (a player's own shop keeps it on) */
const WK={s:null,ask:0,t:performance.now()};const wkCan=()=>'wakeLock'in navigator;
async function wkTick(){const on=FEEL.wk&&me&&!document.hidden&&(me.vd||performance.now()-WK.t<6e5);if(!on){if(WK.s){const s=WK.s;WK.s=null;try{await s.release()}catch(e){}}return}
 if(WK.s||WK.ask||!wkCan())return;WK.ask=1;try{const s=await navigator.wakeLock.request('screen');WK.s=s;s.addEventListener('release',()=>{if(WK.s===s)WK.s=null})}catch(e){}WK.ask=0}
for(const ev of['pointerdown','keydown'])addEventListener(ev,()=>{const old=performance.now()-WK.t>6e5;WK.t=performance.now();if(old)wkTick()},{capture:true,passive:true});
document.addEventListener('visibilitychange',()=>{wkTick()});setInterval(wkTick,5000);
/* size of buttons, texts and windows: one number for the page's style (--uz) */
const UZS=[.88,1,1.15];let UZ=1;
function uzSet(i){FEEL.uz=i;UZ=UZS[i];TXK=[1,1.2,1.4][i];const r=document.documentElement;r.style.setProperty('--uz',UZ);r.classList.toggle('uzz',UZ!==1);r.classList.toggle('uzb',UZ>1);hudIH='';if(DLS){DLS.pin=0;DLS.h=0;dlgReset();dlgFit()}}
uzSet(FEEL.uz);
$('#dB').addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('[data-feel],[data-uiz]');if(!b)return;const d=b.dataset;if(d.uiz!=null)uzSet(+d.uiz);else{FEEL[d.feel]=FEEL[d.feel]?0:1;if(d.feel==='vb'&&FEEL.vb)feelBuzz(25,1);if(d.feel==='wk')wkTick()}feelSave();soundUI()});
