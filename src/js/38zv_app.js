/* ===== v0.9.9945 the game as an app on the home screen + a sign when the line is lost =====
   Only the public page can be installed (build.py sets LUMI_PUB and keeps the browser's offer in LUMI_BIP). Files: online/manifest.webmanifest, sw.js, icons. */
const APK='lumina-app',AP={m:0,x:0,t:0};try{const v=JSON.parse(localStorage.getItem(APK)||'{}');AP.m=+v.m||0;AP.x=v.x?1:0}catch(e){}
const apSave=()=>{try{localStorage.setItem(APK,JSON.stringify({m:Math.round(AP.m*10)/10,x:AP.x}))}catch(e){}};
const apIn=()=>{try{return navigator.standalone===true||matchMedia('(display-mode: fullscreen)').matches&&!document.fullscreenElement||matchMedia('(display-mode: standalone)').matches}catch(e){return false}};
const apIos=()=>/iPhone|iPad|iPod/.test(navigator.userAgent)||/Macintosh/.test(navigator.userAgent)&&navigator.maxTouchPoints>1;
const apCan=()=>!!window.LUMI_PUB&&!apIn();
const AP_IC='<img src="icons/icon-192.png" alt="" width="54" height="54">';
function apHelp(){let o=document.getElementById('apHelp');if(o)o.remove();o=document.createElement('div');o.id='apHelp';const ios=apIos();
 o.innerHTML=`<div class="apw"><div class="aph">${AP_IC}<b>ติดตั้งเป็นแอป</b></div><ol>${ios?'<li>เปิดหน้านี้ใน <b>Safari</b></li><li>แตะปุ่ม <b>แชร์</b> <span class="apk">⬆</span></li><li>แตะคำว่า <b>เพิ่มไปยังหน้าจอโฮม</b></li>':'<li>แตะเมนู <b>⋮</b> ของเบราว์เซอร์</li><li>แตะคำว่า <b>ติดตั้งแอป</b> หรือ <b>เพิ่มลงในหน้าจอหลัก</b></li>'}</ol>${ios?'<p class="apn">⚠️ แอปบน iPhone เก็บเซฟแยกจาก Safari · สำรองเซฟหรือผูกบัญชี Google ไว้ก่อนติดตั้ง</p>':''}<div class="apb">${ios?'<button data-ap="bak">💾 สำรองเซฟ</button>':''}<button data-ap="hx">ปิด</button></div></div>`;document.body.appendChild(o)}
async function apGo(){const b=window.LUMI_BIP;if(!b){apHelp();return}window.LUMI_BIP=null;try{b.prompt();const r=await b.userChoice;if(r&&r.outcome==='accepted')toast('กำลังติดตั้ง · ดูไอคอนได้ที่หน้าจอหลัก')}catch(e){}apCard()}
/* the card on the first screen: after 10 minutes of play in all, until it is closed once */
function apCard(){let c=document.getElementById('apCard');const T=$('#sxTitle'),on=apCan()&&!AP.x&&AP.m>=10&&(window.LUMI_BIP||apIos())&&T&&!T.hidden&&!$('#start').hidden;if(!on){if(c)c.remove();return}if(c)return;
 c=document.createElement('div');c.id='apCard';c.innerHTML=`${AP_IC}<div class="t"><b>เล่นแบบเต็มจอ</b><span>วางไอคอนไว้ที่หน้าจอหลัก</span><span>เปิดครั้งหน้าแตะทีเดียว</span></div><button class="g" data-ap="go">ติดตั้ง</button><button class="x" data-ap="no" aria-label="ปิด">✕</button>`;T.appendChild(c);const r=$('#sxGo').getBoundingClientRect();if(r.top>0)c.style.setProperty('--apb',Math.round(innerHeight-r.top+14)+'px')}
document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('[data-ap]');if(!b)return;e.stopPropagation();const k=b.dataset.ap;
 if(k==='go')apGo();else if(k==='no'){AP.x=1;apSave();apCard()}else if(k==='hx')b.closest('#apHelp').remove();else if(k==='bak'){b.closest('#apHelp').remove();bakUI(!!me)}else if(k==='net'){if(b.dataset.r){try{save(true)}catch(x){}location.reload();return}NS.r=performance.now();try{window.LuminaNet.retry()}catch(x){}nsTick()}else if(k==='set')apGo()},true);
window.addEventListener('appinstalled',()=>{window.LUMI_BIP=null;AP.x=1;apSave();apCard()});
setInterval(()=>{if(me&&!document.hidden&&window.LUMI_PUB&&AP.m<10){AP.m+=1/6;apSave()}apCard()},10000);setInterval(apCard,1500);

/* --- the sign. up = the line was there once in this visit; t = lost since; st 0 fine, 1 lost, 2 lost for 30 s, 3 back, 4 started without a line and the internet is back --- */
const NS={up:0,t:0,st:0,bt:0,r:-1e9,el:null,h:0,solo:!!window.LUMI_PUB&&!window.claude};
function nsDraw(){const L=['',['🔄','เน็ตหลุด กำลังต่อใหม่…','เล่นต่อได้ · เพื่อนจะไม่ขยับชั่วคราว'],['📡','ยังต่อเน็ตไม่ได้','แลกของ ตลาด กิลด์ หยุดไว้ก่อน'],['✓','กลับมาออนไลน์แล้ว',''],['📶','เน็ตกลับมาแล้ว','โหลดเกมใหม่เพื่อเจอเพื่อน']][NS.st];if(NS.el){NS.el.remove();NS.el=null}if(!L)return;
 const e=NS.el=document.createElement('div');e.id='netS';e.className='s'+NS.st;e.setAttribute('role','status');e.innerHTML=`<i>${L[0]}</i><span><b>${L[1]}</b>${L[2]?`<small>${L[2]}</small>`:''}</span>${NS.st===2&&window.LuminaNet||NS.st===4?`<button data-ap="net"${NS.st===4?' data-r="1"':''}>${NS.st===4?'โหลดใหม่':'ลองใหม่'}</button>`:''}`;document.body.appendChild(e)}
function nsTick(){const n=performance.now(),go=s=>{if(NS.st!==s){NS.st=s;nsDraw()}};if(!me){NS.t=0;go(0);return}
 if(NS.solo){if(!navigator.onLine)NS.t=1;go(navigator.onLine&&(NS.t||NS.st===4)?4:0);if(NS.st===4)NS.t=1;return}
 if(!roomNS)return go(0);if(online)NS.up=1;
 /* a phone that slept closes the line itself and has it back in a moment: the time in the background does not count */
 if(document.hidden){NS.h=n;return}const off=!navigator.onLine||NS.up&&!online;
 if(!off){NS.t=0;if(NS.st===1||NS.st===2){go(3);NS.bt=n}else if(NS.st===3&&n-NS.bt>2000)go(0);return}
 if(!NS.t||NS.t<NS.h)NS.t=n;const d=n-NS.t;if(d>30000)go(2);else if(d>(navigator.onLine?2500:800))go(1)}
setInterval(nsTick,400);for(const k of['online','offline'])addEventListener(k,()=>setTimeout(nsTick,50));
