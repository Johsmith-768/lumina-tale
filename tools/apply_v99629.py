# v0.99629: no line at the start -> the game keeps trying to reach the cloud, joins by itself, and never writes over progress made on another device
import os,glob
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
def ed(f,L,root='src/'):
    p=D+root+f;s=open(p,encoding='utf8',newline='').read()
    for a,b in L:
        assert s.count(a)==1,(f,s.count(a),a[:90]);s=s.replace(a,b)
    open(p,'w',encoding='utf8',newline='').write(s)
p=D+'src/js/05_state_maps_save.js';s=open(p,encoding='utf8',newline='').read();i=s.index('async function cloudLoad(){');j=s.index("const HOTDEF=[",i);s=s[:i]+s[j:];open(p,'w',encoding='utf8',newline='').write(s)
open(D+'src/js/05b_cloud.js','w',encoding='utf8').write(r'''/* ---------- v0.99629 the cloud: first load, trying again when there was no line, and joining late ----------
   Until v0.99628 the cloud was asked once at the start; without an answer in time the whole visit was saved in this browser only.
   CLB = the save times this browser had when it started without the cloud. With them a later meeting can tell "only this device went on" (send it up),
   "only the cloud went on" (take it) and "both went on" (ask the player; nothing is written to the cloud before the answer). */
const CLB='lumina-b0',LATE={late:1},lateT=ms=>new Promise(r=>setTimeout(()=>r(LATE),ms));let clWake=null;
function clBase(){try{const o=JSON.parse(localStorage.getItem(CLB)||'null');return o&&Array.isArray(o.s)?o:null}catch(e){return null}}
function clKeep(){if(!clBase())try{localStorage.setItem(CLB,JSON.stringify(cloud.b1))}catch(e){}}
const gateOn=()=>{const g=document.getElementById('fbGate');return!!g&&!g.hidden};
const clOff=()=>!!(cloud.try||cloud.cf||cloud.sdk);
async function cloudTry(first){let db,user,id=null,pair;
 do pair=await Promise.race([Promise.all([dbP,userP]),lateT(first?8000:20000)]);while(pair===LATE&&gateOn());/* choosing how to sign in may take as long as it likes */if(pair===LATE)return'again';[db,user]=pair;if(!db||!user)return'no';
 try{do{id=await Promise.race([user.id(),lateT(first?5000:20000)])}while(id===LATE&&gateOn())}catch(e){return'again'}
 if(id===LATE)return'again';if(!id)return'no';
 if(!cloud.gmQ){cloud.gmQ=1;try{const w=await Promise.race([user.can('data.write'),lateT(5000)]);if(w===false)cloud.ro=true}catch(e){}const q=gmAsk(user,5000);if(first)await q}
 let snap;try{snap=await Promise.race([db.collection('data/users/'+id).get(),lateT(first?8000:25000)])}catch(e){cloud.ec=(cloud.ec|0)+1;return cloud.ec>20?'no':'again'}
 if(snap===LATE)return'again';if(!snap)return'no';if(KICKED)return'again';
 cloudMeet(db,id,snap.docs);return'ok'}
async function cloudLoad(){cloud.b1={s:slots.map(s=>s?+s.ts||0:0),st:+STOR.ts||0};let r='again';try{r=await cloudTry(true)}catch(e){}
 cloud.ready=true;if(r==='again'){clKeep();cloud.try=1;cloudAgain()}else if(r==='no'&&window.LUMI_PUB&&!window.firebase){clKeep();cloud.sdk=1;clSdk()}
 banWatch();clSel();renderSlots()}
function clSel(){if(!valid(slots[selSlot])){const i=slots.findIndex(valid);if(i>=0)selSlot=i}}
async function cloudAgain(){for(let n=0;cloud.try;n++){await Promise.race([new Promise(r=>setTimeout(r,Math.min(30000,2000+3000*n))),new Promise(r=>{clWake=r})]);if(KICKED)continue;
  const had=slots.some(valid);let r='again';try{r=await cloudTry()}catch(e){}
  if(r==='again')continue;cloud.try=0;hudT=0;banWatch();if(me)continue;clSel();
  if(r==='ok'&&!had&&slots.some(valid)&&sxScr==='new'){sxShow('sel');toast('☁️ พบตัวละครที่เซฟออนไลน์ไว้')}else renderSlots()}}
addEventListener('online',()=>{if(clWake)clWake()});document.addEventListener('visibilitychange',()=>{if(!document.hidden&&clWake)clWake()});
/* the sign-in files themselves did not come in: only a fresh start brings them */
function clSdk(){const f=()=>{if(!cloud.sdk)return;let q=0;try{q=+sessionStorage.clR||0}catch(e){}if(!me&&!document.querySelector('#start input:focus')&&Date.now()-q>120000){try{sessionStorage.clR=Date.now()}catch(e){}location.reload();return}if(me)toast('☁️ เน็ตกลับมาแล้ว ออกจากเกมแล้วเปิดใหม่ เพื่อเซฟขึ้นออนไลน์')};addEventListener('online',()=>setTimeout(f,1500))}
/* is it the same character? */
const clSame=(a,b)=>a.fid&&b.fid?a.fid===b.fid:a.n===b.n;
function cloudMeet(db,id,docs){const B=clBase(),C=Array(NSLOT).fill(null),push=new Set(),X=[];let st=null,stUp=false,dead=null;cloud.uid=id;
 for(const d of docs){const v=d.data();if(d.id==='gm'){if(v&&v.gm&&(+v.ts||0)>(gmSave?+gmSave.ts||0:0)){gmSave=v;try{localStorage.setItem(GMK,JSON.stringify(v))}catch(e){}}}
  else if(d.id==='dead')dead=v&&Array.isArray(v.l)?v.l.filter(f=>typeof f==='string'):null;else if(d.id==='stor')st=v;else{const m=/^s(\d{1,2})$/.exec(d.id);if(m&&+m[1]<NSLOT)C[+m[1]]=v}}
 if(dead){for(const f of dead)if(!DEAD.includes(f))DEAD.push(f);try{localStorage.setItem(DEADK,JSON.stringify(DEAD.slice(-200)))}catch(e){}}
 const act=i=>!!me&&!me.gm&&me.slot===i;
 for(let i=0;i<NSLOT;i++){const v=C[i],l=slots[i],ct=v?+v.ts||0:0,lt=l?+l.ts||0:0,b=B?+B.s[i]||0:0,went=!!B&&(lt>b||act(i));
  if(!v){if(went&&l)push.add(i);continue}
  if(went&&ct>b&&ct!==lt&&valid(v)&&valid(l)){/* both went on */
   if(clSame(v,l)){X.push({i,v});continue}
   const j=slots.findIndex((s,k)=>!valid(s)&&!valid(C[k]));if(j<0){X.push({i,v});continue}
   slots[j]=l;slots[i]=v;push.add(j);if(act(i))me.slot=j;if(selSlot===i)selSlot=j;setTimeout(()=>toast(`☁️ ช่องนี้มี ${clip(String(v.n||'?'),12)} อยู่แล้ว ย้าย ${clip(String(l.n||'?'),12)} ไปช่องที่ ${j+1}`),3800);continue}
  if(act(i)?!valid(v)&&ct>lt:ct>lt){slots[i]=v;continue}
  if(went&&lt>ct)push.add(i)}
 {const ct=st?+st.ts||0:0,b=B?+B.st||0:0,went=!!B&&STOR.ts>b,emp=!STOR.inv.length&&!STOR.z;
  if(st&&went&&!emp&&ct>b&&ct!==STOR.ts)X.push({st});
  else if(st&&(ct>STOR.ts||went&&emp&&ct>b)){STOR=storClean(st);try{localStorage.setItem(STK,JSON.stringify(STOR))}catch(e){}if(me&&dlgKind==='stor')closeDlg(true)}
  else if(went)stUp=true}
 writeLocal();const J={db,push,stUp,dead:DEAD.length>(dead?dead.length:0)&&!!B};if(X.length){cloud.cf=Object.assign(J,{X});clAskT=0;return}cloudJoin(J)}
/* from here on everything is saved online again */
function cloudJoin(J){const late=!!clBase();cloud.db=J.db;cloud.cf=null;cloud.last='';try{localStorage.removeItem(CLB)}catch(e){}hudT=0;banWatch();if(!late||cloud.ro)return;
 const put=(k,v)=>{try{Promise.resolve(J.db.doc(`data/users/${cloud.uid}/${k}`).set(v)).catch(()=>{})}catch(e){}};
 for(const i of J.push)if(slots[i]&&!(me&&!me.gm&&me.slot===i))put('s'+i,slots[i]);if(J.stUp)put('stor',STOR);if(J.dead)put('dead',{l:DEAD.slice(-200),ts:Date.now()});
 if(me){save(true);toast('☁️ ต่อออนไลน์ได้แล้ว เซฟขึ้นคลาวด์ให้แล้ว')}}
/* both went on: the player chooses, at a quiet moment; the other one goes to the restore points */
let clAskT=0;
setInterval(()=>{if(!cloud.cf||KICKED||Date.now()<clAskT||document.getElementById('cldUI'))return;if(me?dlgKind||me.at&&!me.lk||me.dead||now()-(me.atkA||0)<2500:$('#start').hidden||sxScr!=='sel')return;clAsk()},1000);
function clAsk(){const F=cloud.cf,ch=F.X.filter(x=>x.v),o=document.createElement('div');o.id='cldUI';
 const T=s=>`Lv ${s.lv|0} · ${(s.z|0).toLocaleString()} z<small>${esc(ago(+s.ts||0))}</small>`;
 const row=x=>{const l=slots[x.i];return`<div class="cr"><b>${esc(clip(String(l.n||'?'),14))}</b><div><span>เครื่องนี้</span>${T(l)}</div><div><span>ออนไลน์</span>${T(x.v)}</div></div>`},S=F.X.find(x=>x.st);
 o.innerHTML=`<div role="dialog" aria-modal="true"><header><b>เจอเซฟ 2 ชุด</b><button type="button" data-cu="later">ไว้ทีหลัง</button></header><section><p>ตอนเครื่องนี้ออฟไลน์ มีการเล่นจากอีกเครื่องด้วย เลือกชุดที่จะเล่นต่อ</p>${ch.map(row).join('')}${S?`<div class="cr"><b>คลังของ</b><div><span>เครื่องนี้</span>${STOR.inv.length} ช่อง · ${(STOR.z|0).toLocaleString()} z<small>${esc(ago(+STOR.ts||0))}</small></div><div><span>ออนไลน์</span>${(S.st.inv||[]).length} ช่อง · ${(S.st.z|0).toLocaleString()} z<small>${esc(ago(+S.st.ts||0))}</small></div></div>`:''}
 <p class="tip">${ch.length?'ตัวละครชุดที่ไม่เลือกจะเก็บไว้ในจุดสำรองของเครื่องนี้':''}${S?`${ch.length?' ':''}คลังของชุดที่ไม่เลือกจะถูกแทนที่`:''}</p><div class="bb"><button type="button" data-cu="loc">ใช้เครื่องนี้</button><button type="button" class="pri" data-cu="net">ใช้ออนไลน์</button></div></section></div>`;
 document.body.appendChild(o);let arm='';
 o.onclick=e=>{const b=e.target.closest('[data-cu]');if(!b)return;const k=b.dataset.cu;if(k==='later'){clAskT=Date.now()+300000;o.remove();return}
  if(arm!==k){arm=k;for(const x of o.querySelectorAll('.bb button'))x.textContent=x.dataset.cu==='loc'?'ใช้เครื่องนี้':'ใช้ออนไลน์';b.textContent='แตะอีกครั้งเพื่อยืนยัน';return}
  o.remove();if(cloud.cf===F)clPick(k)}}
function clPick(k){const F=cloud.cf;if(!F)return;if(k==='loc'){for(const x of F.X){if(x.v){snapTake(x.v,2);F.push.add(x.i)}else F.stUp=true}cloudJoin(F);if(!me)renderSlots();return}
 if(me)save();const mine=me&&!me.gm&&F.X.some(x=>x.i===me.slot);for(const x of F.X){if(x.v){snapTake(slots[x.i],2);slots[x.i]=x.v}else{STOR=storClean(x.st);try{localStorage.setItem(STK,JSON.stringify(STOR))}catch(e){}}}
 writeLocal();if(!mine){cloudJoin(F);if(!me)renderSlots();return}
 /* the character in play is replaced: start again with the online one */
 KICKED=true;cloudJoin(F);setTimeout(()=>location.reload(),500)}
''')
ed('order.txt',[('js/05_state_maps_save.js\n','js/05_state_maps_save.js\njs/05b_cloud.js\n')])
ed('js/05_state_maps_save.js',[("last&&(d.lv|0)<(last.lv|0))return false;","force!==2&&last&&(d.lv|0)<(last.lv|0))return false;")])
ed('js/39_start_news.js',[("return!cloud.ready?'กำลังโหลดเซฟ…':","return!cloud.ready?'กำลังโหลดเซฟ…':cloud.cf?'· เจอเซฟ 2 ชุด รอเลือก':clOff()?'· รอเน็ต เซฟในเครื่องก่อน':")])
ed('js/30_hotkey_exp.js',[("$('#sv').hidden=!(cloud.db&&cloud.ro);setH($('#sv'),'เซฟคลาวด์ไม่ได้ · เก็บในเครื่องแทน');","{const w=clOff();$('#sv').hidden=!(w||cloud.db&&cloud.ro);setH($('#sv'),cloud.cf?'☁️ เจอเซฟ 2 ชุด · รอเลือก':w?'☁️ รอเน็ต · เซฟในเครื่องก่อน':'เซฟคลาวด์ไม่ได้ · เก็บในเครื่องแทน')}")])
p=D+'src/page/start_css.html';s=open(p,encoding='utf8').read();a='#delUI{position:fixed';assert s.count(a)==1
s=s.replace(a,"#cldUI{position:fixed;inset:0;z-index:62;background:rgba(14,10,40,.68);display:flex;align-items:center;justify-content:center;padding:14px;font-family:Mitr,sans-serif}#cldUI>div{background:#fdf7ec;color:#4a2436;width:min(420px,100%);max-height:96%;overflow:auto;border-radius:22px;padding-bottom:16px}#cldUI header{display:flex;align-items:center;justify-content:space-between;padding:12px 16px;background:#2f4f8f;color:#fff;font-size:17px}#cldUI button{font:500 15px Mitr,sans-serif;border:0;border-radius:22px;height:44px;padding:0 14px;background:#f1e3ce;color:#5a3a2c}#cldUI header button{height:32px;font-size:13px;background:rgba(255,255,255,.2);color:#fff}#cldUI section{padding:12px 16px 0}#cldUI p{margin:0 0 10px;font-size:14px;line-height:1.5}#cldUI .tip{color:#7a5a4c;font-size:12.5px}#cldUI .cr{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-bottom:10px}#cldUI .cr>b{grid-column:1/3;font-size:15px}#cldUI .cr>div{background:#fff;border:1px solid #ead9bd;border-radius:12px;padding:8px 10px;font-size:13.5px}#cldUI .cr span,#cldUI .cr small{display:block;font-size:12px;color:#7a5a4c}#cldUI .bb{display:flex;gap:10px}#cldUI .bb button{flex:1;font-size:14px}#cldUI .bb .pri{background:linear-gradient(#fff3c4,#f6cd62 52%,#e6a93a);color:#5a2c10}\n"+a)
open(p,'w',encoding='utf8').write(s)
NEW=['☁️ เปิดเกมตอนเน็ตล่มก็เล่นได้ พอเน็ตกลับมา เกมต่อออนไลน์และเซฟขึ้นคลาวด์ให้เอง']
p=D+'src/js/39_start_news.js';s=open(p,encoding='utf8').read();i=s.find('const NEWS=[');j=s.find("'];",i);s=s[:j]+''.join("','"+n for n in NEW)+s[j:]
s=s.replace("VER='0.99628'","VER='0.99629'").replace('NEWSN=283','NEWSN=284');open(p,'w',encoding='utf8').write(s)
