/* ===== v0.99605 sign "a new version is here, tap to update" (only the public page: LUMI_PUB).
   sw.js (3 kB) names the live release. Asked 40 s after the start, every 10 minutes, when the player comes back to the page, and when somebody in the room runs a newer one.
   The sign comes only when the page of the new release is really there, never in a fight, and never reloads by itself. × = quiet for 30 minutes. ===== */
const UPD={v:'',at:0,q:-1e9,busy:0,el:null,go:0};
const vNew=(a,b)=>{const x=String(a).split('.').map(Number),y=String(b).split('.').map(Number);for(let i=0;i<Math.max(x.length,y.length);i++){const d=(x[i]||0)-(y[i]||0);if(d)return d>0}return false};
async function updAsk(gap){const t=performance.now();if(!window.LUMI_PUB||UPD.busy||UPD.v||!navigator.onLine||t-UPD.q<gap)return;UPD.q=t;UPD.busy=1;
 try{const m=/VER='([\d.]{3,20})'/.exec(await(await fetch('sw.js',{cache:'no-cache'})).text());if(m&&vNew(m[1],VER)){const r=await fetch('./',{cache:'no-cache'});if(r.ok&&(await r.text()).includes('js/game-'+m[1]+'.js'))UPD.v=m[1]}}catch(e){}UPD.busy=0;updTick()}
function updOk(){if(!UPD.v||UPD.go||Date.now()<UPD.at||NS.st)return false;if(!me)return true;return!TR&&!me.vd&&!me.dead&&!inCombat()&&now()-bMyT>20000&&!dlgKind}
function updTick(){const on=updOk();if(!on){if(UPD.el&&!UPD.go){UPD.el.remove();UPD.el=null}return}if(UPD.el)return;
 const e=UPD.el=document.createElement('div');e.id='updS';e.setAttribute('role','status');e.innerHTML=`<i>✨</i><span><b>มีเวอร์ชันใหม่</b><small>v${esc(UPD.v)} · เซฟให้ก่อนเสมอ</small></span><button data-updb="go">อัปเดต</button><button data-updb="x" class="x" aria-label="ไว้ทีหลัง">✕</button>`;document.body.appendChild(e)}
function updGo(){if(UPD.go)return;UPD.go=1;const b=UPD.el&&UPD.el.querySelector('[data-updb=go]');if(b){b.textContent='กำลังโหลด…';b.disabled=true}try{if(me)save(true)}catch(e){}setTimeout(()=>location.reload(),me?900:50)}
document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('#updS [data-updb]');if(!b)return;e.preventDefault();e.stopPropagation();if(b.dataset.updb==='go')updGo();else{UPD.at=Date.now()+18e5;updTick()}},true);
if(window.LUMI_PUB){setTimeout(()=>updAsk(0),window.__upT||40000);setInterval(()=>{if(!document.hidden)updAsk(6e5)},30000);setInterval(updTick,1000);document.addEventListener('visibilitychange',()=>{if(!document.hidden)updAsk(12e4)})}
