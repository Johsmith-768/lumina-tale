/* Lumina Tale — Firebase bridge.
   The game was written against the Claude artifact capabilities (window.claude.use('room'|'db'|'user'|'downloads')).
   On the public site there is no window.claude, so this file provides the same small API on top of Firebase:
     room  -> Realtime Database /rooms/<room>/<peer>  (presence kept as one JSON string per top-level key, only changed keys are sent)
     db    -> Realtime Database docs stored as {v: JSON string, t: time}   (paths: data/users/<uid>/<doc>, gm/state, bans/list)
     user  -> Firebase Auth (Guest = anonymous, or Google)
   Needs window.FBCFG (firebase config incl. databaseURL) and the compat SDKs (app, auth, database) loaded before it. */
(function(){
 if(window.claude&&window.claude.use)return;            // inside Claude: keep the real capabilities
 const F=window.firebase;if(!F||!window.FBCFG){console.warn('firebase missing');return}
 const app=F.initializeApp(window.FBCFG),auth=F.auth(),rtdb=F.database();
 const TS=F.database.ServerValue.TIMESTAMP;
 const safe=k=>String(k).replace(/[.#$\[\]]/g,'_');
 const path=p=>String(p).split('/').filter(Boolean).map(safe).join('/');

 /* ---------- sign-in gate ---------- */
 let authUser=null,ownerUid=null,gone=false;
 const authReady=new Promise(res=>{
  auth.onAuthStateChanged(u=>{if(u){authUser=u;hideGate();res(u)}else if(!gone)showGate()});
 });
 let gate=null;
 function showGate(msg){if(!gate){gate=document.createElement('div');gate.id='fbGate';
   gate.style.cssText='position:fixed;inset:0;z-index:99;display:grid;place-items:center;background:radial-gradient(circle at 50% 30%,#2a2f6a,#0b0d22);font:15px Mitr,system-ui,sans-serif;color:#fff';
   gate.innerHTML=`<div style="width:min(340px,88vw);text-align:center">
    <div style="font-size:30px;font-weight:600;letter-spacing:.5px;margin-bottom:4px">✨ Lumina Tale</div>
    <div style="opacity:.75;margin-bottom:22px">เลือกวิธีเข้าเล่น</div>
    <button id="fbG" style="width:100%;padding:13px;border-radius:12px;border:0;background:#fff;color:#222;font:600 15px Mitr,sans-serif;margin-bottom:10px">เข้าด้วยบัญชี Google</button>
    <button id="fbA" style="width:100%;padding:13px;border-radius:12px;border:1px solid #8a94d8;background:transparent;color:#fff;font:600 15px Mitr,sans-serif">เล่นแบบ Guest</button>
    <div style="opacity:.6;font-size:12px;margin-top:12px;line-height:1.5">Guest: ตัวละครผูกกับเครื่อง/เบราว์เซอร์นี้<br>Google: เล่นต่อได้ทุกเครื่อง</div>
    <div id="fbMsg" style="color:#ffb0b0;font-size:13px;margin-top:10px;min-height:18px"></div></div>`;
   document.body.appendChild(gate);
   gate.querySelector('#fbG').onclick=()=>signGoogle();
   gate.querySelector('#fbA').onclick=()=>auth.signInAnonymously().catch(e=>say(e))}
  gate.hidden=false;if(msg)say(msg)}
 function hideGate(){if(gate)gate.hidden=true}
 function say(e){const m=gate&&gate.querySelector('#fbMsg');if(m)m.textContent=typeof e==='string'?e:'เข้าไม่สำเร็จ ('+(e&&e.code||e)+')'}
 async function signGoogle(){const pv=new F.auth.GoogleAuthProvider();
  try{if(auth.currentUser&&auth.currentUser.isAnonymous){try{await auth.currentUser.linkWithPopup(pv);location.reload();return}
     catch(e){if(e&&e.code==='auth/credential-already-in-use'&&e.credential){if(!confirm('บัญชี Google นี้มีตัวละครอยู่แล้ว\nสลับไปใช้บัญชีนั้น? (ตัวละคร Guest ในเครื่องนี้จะไม่ถูกย้ายไป)'))return;await auth.signInWithCredential(e.credential);location.reload();return}throw e}}
   await auth.signInWithPopup(pv)}
  catch(e){if(e&&(e.code==='auth/popup-blocked'||e.code==='auth/operation-not-supported-in-this-environment'))return auth.signInWithRedirect(pv);if(e&&e.code==='auth/popup-closed-by-user')return;say(e)}}
 window.LuminaAuth={signGoogle,signOut:()=>auth.signOut().then(()=>location.reload()),get user(){return authUser},isGuest:()=>!!(authUser&&authUser.isAnonymous),
  // account deletion (v0.9.990). Firebase deletes a Google sign-in only shortly after a fresh login, so ask for it before any data is removed
  confirmUser:async()=>{const u=auth.currentUser;if(!u)throw{code:'auth/no-user'};if(u.isAnonymous)return;const t=Date.parse(u.metadata&&u.metadata.lastSignInTime||'')||0;if(Date.now()-t<120000)return;await u.reauthenticateWithPopup(new F.auth.GoogleAuthProvider())},
  remove:async()=>{const u=auth.currentUser;if(!u)return;gone=true;try{await u.delete()}catch(e){if(u.isAnonymous&&e&&e.code==='auth/requires-recent-login'){await auth.signOut();return}gone=false;throw e}}};
 // small corner button on the title/select screens: link a guest to Google, or show who is signed in
 // character screen: sit in the button row (next to GM), placed again after every re-render of the row (v0.9.53)
 const FBACC='position:fixed;left:50%;transform:translateX(-50%);bottom:calc(10px + env(safe-area-inset-bottom));z-index:60;padding:5px 12px;border-radius:999px;border:1px solid rgba(255,255,255,.22);background:rgba(10,16,38,.6);color:#dfe6ff;font:500 11.5px Mitr,sans-serif;backdrop-filter:blur(4px);overflow:hidden;text-overflow:ellipsis;white-space:nowrap;max-width:92vw';
 window.__accPlace=()=>{const b=document.getElementById('fbAcc'),L=document.querySelector('#selBox .sxLinks');if(!b||!L||!authUser)return;if(b.parentElement!==L)L.appendChild(b);if(b.dataset.m!=='i'){b.dataset.m='i';b.style.cssText=''}b.hidden=false};
 setInterval(()=>{let b=document.getElementById('fbAcc');const st=document.getElementById('start'),show=authUser&&st&&!st.hidden&&getComputedStyle(st).display!=='none';
  if(!show){if(b)b.hidden=true;return}
  if(!b){b=document.createElement('button');b.id='fbAcc';b.style.cssText=FBACC;b.hidden=true;document.body.appendChild(b);
   b.onclick=()=>{if(window.LuminaAuth.isGuest())signGoogle();else if(confirm('ออกจากระบบบัญชีนี้?'))window.LuminaAuth.signOut()}}
  // on the character screen sit inline under the buttons (a fixed corner chip covered the GM button); elsewhere stay in the corner
  const sb=document.getElementById('selBox'),inl=!!(sb&&sb.offsetParent&&sb.childElementCount);
  if(inl){window.__accPlace();if(!b.parentElement||!b.parentElement.closest('#selBox'))sb.insertAdjacentElement('afterend',b)}
  else{b.hidden=true;return} // other start screens have their own buttons at the bottom (v0.9.988)
  b.hidden=false;b.textContent=authUser.isAnonymous?'🔗 ผูกบัญชี Google (Guest)':'👤 '+(b.dataset.m==='f'?String(authUser.email||'Google').split('@')[0]:(authUser.email||'Google'))+' · ออกจากระบบ'},1000);

 /* ---------- user ---------- */
 const user={id:async()=>(await authReady).uid,
  isOwner:async()=>{await authReady;if(ownerUid===null){try{const s=await rtdb.ref('config/owner').once('value');ownerUid=s.val()||''}catch(e){throw e}}return!!ownerUid&&ownerUid===authUser.uid},
  can:async()=>true};

 /* ---------- db (documents) ---------- */
 const unpack=s=>{const v=s.val();if(v==null)return null;if(v&&typeof v.v==='string'){try{return JSON.parse(v.v)}catch(e){return null}}return v};
 const doc=p=>{const ref=()=>rtdb.ref(path(p)),id=String(p).split('/').pop();
  return{id,
   get:async()=>{await authReady;const s=await ref().once('value');const v=unpack(s);return{exists:v!=null,id,data:()=>v}},
   set:async v=>{await authReady;await ref().set({v:JSON.stringify(v),t:TS})},
   update:async v=>{await authReady;const s=await ref().once('value');await ref().set({v:JSON.stringify(Object.assign({},unpack(s)||{},v)),t:TS})},
   delete:async()=>{await authReady;await ref().remove()},
   onSnapshot:(f,er)=>{let r=null,off=false;authReady.then(()=>{if(off)return;r=ref();r.on('value',s=>{const v=unpack(s);f({exists:v!=null,id,data:()=>v})},e=>{if(er)er(e)})});return()=>{off=true;if(r)r.off()}}}};
 const db={doc,collection:c=>({doc:k=>doc(c+'/'+k),get:async()=>{await authReady;const s=await rtdb.ref(path(c)).once('value');const docs=[];s.forEach(ch=>{const v=unpack(ch);if(v!=null)docs.push({id:ch.key,data:()=>v})});return{docs}}})};

 /* ---------- rooms (live presence) ---------- */
 const MAXB=6000;let TABID=null;const ACT={};
 function join(name){return authReady.then(()=>new Promise((resolve,reject)=>{
  // one peer id per tab in every room (the game matches chat in the lobby room to players in the map room by peer id)
  if(!TABID)TABID=rtdb.ref('rooms').push().key;const rn=safe(name),base=rtdb.ref('rooms/'+rn),me=base.child(TABID),myId=TABID,uid=authUser.uid,tok={};ACT[rn]=tok;
  let mine={},sent={},alive=true,pend=null,lastW=0,wt=0;const peers=new Map(),subs=[],errs=[],cons=[];let emitQ=0;
  const parseP=o=>{const p={};if(o)for(const k in o){try{p[k]=JSON.parse(o[k])}catch(e){}}return Object.freeze(p)};
  const snapList=()=>[{peer:myId,by:uid,isMe:true,sameTab:true,kind:'viewer',guest:authUser.isAnonymous,presence:Object.freeze(Object.assign({},mine)),updatedAt:Date.now()},...peers.values()];
  const emit=()=>{if(emitQ||!alive)return;emitQ=1;Promise.resolve().then(()=>{emitQ=0;if(!alive)return;const l=snapList();for(const f of subs)try{f({peers:l,joined:[],left:[],updated:[]})}catch(e){console.error(e)}})};
  const fail=e=>{if(!alive)return;alive=false;for(const f of errs)try{f({code:'upstream_error',message:String(e&&e.message||e)})}catch(_){}};
  const upd=s=>{if(!alive||s.key===myId)return;const v=s.val()||{};peers.set(s.key,{peer:s.key,by:v.by||null,isMe:false,sameTab:false,kind:'viewer',guest:!!v.g,presence:parseP(v.p),updatedAt:Date.now()});emit()};
  // flush only the keys that changed since the last write, at most ~7 times a second
  // the server drops our entry when the line breaks (phone asleep, tunnel): write all of it again, not only the changes,
  // otherwise it would come back without 'by' and the database rules refuse it (v0.9.979)
  let up=false,lost=false;const full=()=>{const o={};pend=null;sent={};for(const k in mine){const j=JSON.stringify(mine[k]);if(j!==undefined){o[safe(k)]=j;sent[k]=j}}lastW=Date.now();return me.set({by:uid,g:authUser.isAnonymous?1:0,t:TS,p:o})};
  const flush=()=>{wt=0;if(!alive||!pend||lost)return;const d={};for(const k in pend){const j=pend[k]===null?null:JSON.stringify(pend[k]);if(sent[k]!==j){d['p/'+safe(k)]=j;sent[k]=j}}pend=null;lastW=Date.now();
   if(Object.keys(d).length){const t0=performance.now();me.update(d).then(()=>{window.__netRtt=performance.now()-t0},()=>{if(alive&&!lost)full().catch(fail)})}};
  // leaving the page: take our entry away at once, so nobody sees a leftover copy; back from the page cache: write it again (v0.9.9921)
  addEventListener('pagehide',()=>{if(alive&&ACT[rn]===tok)me.remove().catch(()=>{})});addEventListener('pageshow',e=>{if(e.persisted&&alive&&!lost&&ACT[rn]===tok){me.onDisconnect().remove();full().catch(fail)}});
  me.onDisconnect().remove();
  me.set({by:uid,g:authUser.isAnonymous?1:0,t:TS,p:{}}).then(()=>{
   const rmv=s=>{if(alive&&peers.delete(s.key))emit()};base.on('child_added',upd,fail);base.on('child_changed',upd);base.on('child_removed',rmv);
   const cref=rtdb.ref('.info/connected');const conH=s=>{const c=!!s.val();for(const f of cons)try{f(c)}catch(_){}if(!c){if(up)lost=true;return}up=true;if(alive&&ACT[rn]===tok){me.onDisconnect().remove();if(lost){lost=false;full().catch(fail)}}};cref.on('value',conH);
   resolve({name,
    presence:async patch=>{if(!alive)throw{code:'invalid_argument'};const nx=Object.assign({},mine);for(const k in patch){if(patch[k]===null)delete nx[k];else nx[k]=patch[k]}
     if(JSON.stringify(nx).length>MAXB)throw{code:'invalid_argument'};mine=nx;pend=Object.assign(pend||{},patch);
     const wait=Math.max(0,140-(Date.now()-lastW));if(!wt)wt=setTimeout(flush,wait)},
    onPeers:(f,er)=>{subs.push(f);if(er)errs.push(er);emit();return()=>{const i=subs.indexOf(f);if(i>=0)subs.splice(i,1)}},
    onConnection:f=>{cons.push(f);return()=>{}},
    leave:async()=>{alive=false;try{base.off('child_added',upd);base.off('child_changed',upd);base.off('child_removed',rmv);cref.off('value',conH)}catch(_){}if(ACT[rn]!==tok)return;delete ACT[rn];try{me.onDisconnect().cancel();await me.remove()}catch(_){}}})
  }).catch(e=>reject({code:'not_granted',message:String(e&&e.message||e)}))}))}
 const room={join};

 /* ---------- guild data (v0.9.9917): plain values, several places in one write; '@now' = server time. The rules decide what is allowed ---------- */
 const GOK=/^(guilds|glist|gname|guser|tlog|tday|grow|ban|uniq|uday|purse|mkt|mbuy|msold|gwk|gst|gbank|glog|gtake|rep|err|olog)(\/|$)/,gp=p=>{p=path(p);if(!GOK.test(p))throw{code:'invalid_argument'};return p},gv=v=>v==='@now'?TS:v&&typeof v==='object'?Object.fromEntries(Object.entries(v).map(([k,x])=>[k,gv(x)])):v;
 /* v0.9.9945: without a line nothing of trade, market or guild is sent: Firebase would keep it and send it whenever the line is back, long after the player was told it failed */
 let lineUp=false;const lineW=new Set();authReady.then(()=>{try{rtdb.ref('.info/connected').on('value',s=>{lineUp=!!s.val();if(lineUp){for(const f of lineW)f();lineW.clear()}})}catch(e){lineUp=true}});
 const line=()=>lineUp?Promise.resolve():new Promise((ok,no)=>{const f=()=>{clearTimeout(t);ok()},t=setTimeout(()=>{lineW.delete(f);no({code:'unavailable',message:'no line'})},6000);lineW.add(f)});
 window.LuminaNet={retry:()=>{rtdb.goOffline();rtdb.goOnline()}};
 let skew=0;authReady.then(()=>{try{rtdb.ref('.info/serverTimeOffset').on('value',s=>{skew=+s.val()||0})}catch(e){}});
 const pick=async(p,c,n,f)=>{await authReady;const o={};(await f(rtdb.ref(gp(p)).orderByChild(c)).once('value')).forEach(ch=>{o[ch.key]=ch.val()});return o};
 const guild={now:()=>Date.now()+skew,last:(p,c,n)=>pick(p,c,n,q=>q.limitToLast(n)),first:(p,c,n,t)=>pick(p,c,n,q=>q.endAt(t).limitToFirst(n)),
  eq:(p,c,v)=>pick(p,c,0,q=>q.equalTo(v)),
  id:async()=>(await authReady).uid,
  get:async p=>{await authReady;return(await rtdb.ref(gp(p)).once('value')).val()},
  upd:async o=>{await authReady;await line();const u={};for(const k in o)u[gp(k)]=gv(o[k]);await rtdb.ref().update(u)},
  watch:(p,f,er)=>{let r=null,off=false,h=null;authReady.then(()=>{if(off)return;r=rtdb.ref(gp(p));h=r.on('value',s=>f(s.val()),e=>{if(er)er(e)})});return()=>{off=true;if(r)r.off('value',h)}}};

 window.claude={use:async n=>{await authReady;return n==='room'?room:n==='db'?db:n==='user'?user:n==='guild'?guild:null}};
})();
