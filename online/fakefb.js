/* test double for the Firebase compat SDK subset used by fbshim.js (one shared tree in localStorage, BroadcastChannel for live updates) */
(()=>{const KEY='fakefb-tree',bc=new BroadcastChannel('fakefb');
 /* each player's place in a room has its own entry, so two pages writing at the same moment cannot undo each other (v0.9.9918) */
 const RK='fakefb-r:',load=()=>{let t={};try{t=JSON.parse(localStorage.getItem(KEY)||'{}')||{}}catch(e){}for(let i=0;i<localStorage.length;i++){const k=localStorage.key(i);if(!k||!k.startsWith(RK))continue;const v=localStorage.getItem(k);if(!v)continue;t=setAt(t,k.slice(RK.length),JSON.parse(v))}return t};
 /* saves (data/users/<uid>/<doc>) likewise; the rest changes only inside a lock */
 const SH=q=>q[0]==='rooms'?3:q[0]==='data'?4:0;
 const store=t=>{t=Object.assign({},t||{});delete t.rooms;delete t.data;localStorage.setItem(KEY,JSON.stringify(t))};
 const parts=p=>String(p||'').split('/').filter(Boolean);
 const getAt=(t,p)=>{let o=t;for(const k of parts(p)){if(o==null||typeof o!=='object')return null;o=o[k]}return o===undefined?null:o};
 const setAt=(t,p,v)=>{const ks=parts(p);if(!ks.length)return v;let o=t;for(let i=0;i<ks.length-1;i++){if(o[ks[i]]==null||typeof o[ks[i]]!=='object')o[ks[i]]={};o=o[ks[i]]}if(v==null)delete o[ks.at(-1)];else o[ks.at(-1)]=v;return t};
 const TSV={'.sv':'timestamp'};const fix=v=>{if(v&&typeof v==='object'){if(v['.sv']==='timestamp')return Date.now();const o={};for(const k in v){const x=fix(v[k]);if(x!=null)o[k]=x}return Object.keys(o).length?o:null}return v};
 const listeners=new Set();
 const snap=(key,v)=>({key,val:()=>v==null?null:JSON.parse(JSON.stringify(v)),exists:()=>v!=null,forEach(f){if(v&&typeof v==='object')for(const k of Object.keys(v))f(snap(k,v[k]))}});
 function notify(){const t=load();for(const L of listeners)L.check(t)}
 bc.onmessage=()=>notify();
 const write=(p,v)=>{const q=parts(p);const n=SH(q);if(n&&q.length>=n){const k=RK+q.slice(0,n).join('/');let o={};try{o=JSON.parse(localStorage.getItem(k)||'{}')}catch(e){}o=q.length===n?fix(v):setAt(o,q.slice(n).join('/'),fix(v));if(o==null||!Object.keys(o).length)localStorage.removeItem(k);else localStorage.setItem(k,JSON.stringify(o))}else if(n&&v==null){for(const k of Object.keys(localStorage))if((k+'/').startsWith(RK+p+'/'))localStorage.removeItem(k)}else store(setAt(load(),p,fix(v)));bc.postMessage(1);notify()};
 const conn=[];/* tests: __fakefbNet(false) = line lost, the server runs onDisconnect; (true) = back */window.__fakefbNet=on=>{if(!on)for(const p of myDisc.splice(0))write(p,null);for(const f of conn)f(snap('connected',!!on))};
 const myDisc=[];addEventListener('beforeunload',()=>{for(const p of myDisc)write(p,null)});
 let uidN=window.__fakeUid||('u'+Math.random().toString(36).slice(2,8));
 function ref(p){p=parts(p).join('/');return{key:parts(p).at(-1)||null,path:p,
  child:c=>ref(p+'/'+c),push(){return ref(p+'/'+'k'+Date.now().toString(36)+Math.random().toString(36).slice(2,7))},
  set:async v=>write(p,v),update:async o=>{if(!p)return navigator.locks.request('fakefb',async()=>{if(window.__fb69&&/^(rep|err|olog)/m.test(Object.keys(o).join('\n')))throw{code:'PERMISSION_DENIED'};await new Promise(r=>setTimeout(r,12));/* several places at once, all or nothing; __fbRules = the real rules checked outside (t360) */if(window.__fbNoGuild||(window.__fbNoLog&&/tlog|tday|grow/.test(Object.keys(o).join())))throw{code:'PERMISSION_DENIED'};if(window.__fbRules&&!await window.__fbRules(uidN,JSON.stringify(load()),JSON.stringify(o)))throw{code:'PERMISSION_DENIED'};let t=load();for(const k in o)t=setAt(t,k,fix(o[k]));const pr=v=>{if(v&&typeof v==='object'){for(const k in v)if(pr(v[k])==null)delete v[k];return Object.keys(v).length?v:null}return v};t=pr(t);store(t);bc.postMessage(1);notify();await new Promise(r=>setTimeout(r,12))});if(p.startsWith('rooms/')&&!(getAt(load(),p)||{}).by)throw{code:'PERMISSION_DENIED'};for(const k in o)write(p+'/'+k,o[k])},remove:async()=>write(p,null),
  orderByChild(c){let hi=Infinity,n=0,last=0,eq;const q={equalTo:v=>(eq=v,q),endAt:v=>(hi=v,q),limitToLast:v=>(n=v,last=1,q),limitToFirst:v=>(n=v,q),once:async()=>{let L=Object.entries(getAt(load(),p)||{}).filter(([,v])=>v&&(eq!==undefined?v[c]===eq:(v[c]||0)<=hi)).sort((a,b)=>a[1][c]-b[1][c]);L=!n?L:last?L.slice(-n):L.slice(0,n);return snap('q',L.length?Object.fromEntries(L):null)}};return q},
  once:async ev=>{if(window.__fb69&&/^(rep|err|olog)/.test(p))throw{code:'PERMISSION_DENIED'};if(window.__fb1G&&p==='guser/_v')throw{code:'PERMISSION_DENIED'};if(window.__fbNoGuild&&/^(guilds|glist|gname|guser|tlog|tday|grow|ban|uniq|mkt)/.test(p))throw{code:'PERMISSION_DENIED'};if(window.__fb19&&/^(gst|gwk|glog|gbank|gtake)/.test(p))throw{code:'PERMISSION_DENIED'};if((window.__fbNoLog||window.__fb18)&&/^(uniq|uday|purse|mkt|mbuy|msold|gst|gwk|glog|gbank|gtake)/.test(p))throw{code:'PERMISSION_DENIED'};if(window.__fbNoLog&&/^(tlog|tday|grow|ban)/.test(p))throw{code:'PERMISSION_DENIED'};return snap(parts(p).at(-1),getAt(load(),p))},
  onDisconnect:()=>({remove:()=>{if(!myDisc.includes(p))myDisc.push(p)},cancel:()=>{const i=myDisc.indexOf(p);if(i>=0)myDisc.splice(i,1)}}),
  on(ev,cb,er){if(p==='.info/connected'){conn.push(cb);setTimeout(()=>cb(snap('connected',true)),0);return cb}
   if(p.startsWith('rooms')||p.startsWith('data')||p.startsWith('gm')||p.startsWith('bans')||p.startsWith('config')){}
   let prev=ev==='value'?undefined:{};const L={ev,cb,check(t){const v=getAt(t,p);if(ev==='value'){const j=JSON.stringify(v);if(j!==prev){prev=j;cb(snap(parts(p).at(-1),v))}return}
     const cur=(v&&typeof v==='object')?v:{};for(const k in cur){const j=JSON.stringify(cur[k]);if(!(k in prev)){if(ev==='child_added')cb(snap(k,cur[k]))}else if(prev[k]!==j){if(ev==='child_changed')cb(snap(k,cur[k]))}}
     for(const k in prev)if(!(k in cur)&&ev==='child_removed')cb(snap(k,null));const n={};for(const k in cur)n[k]=JSON.stringify(cur[k]);prev=n}};
   L.p=p;L.ev=ev;listeners.add(L);setTimeout(()=>L.check(load()),0);return cb},
  off(ev,cb){for(const L of [...listeners])if(L.p===p&&(!ev||L.ev===ev)&&(!cb||L.cb===cb))listeners.delete(L)}}}
 let cur=null;const authSubs=[];window.__fakeAuth=[];
 // __fakeDelErr / __fakeReErr: make the next delete / fresh login fail with this code; __fakeOld: signed in long ago
 const mkU=an=>({uid:uidN,isAnonymous:an,email:an?null:'player@gmail.com',metadata:{get lastSignInTime(){return new Date(Date.now()-(window.__fakeOld?9e6:0)).toUTCString()}},
  delete:async()=>{window.__fakeAuth.push('delete');const c=window.__fakeDelErr;window.__fakeDelErr=0;if(c)throw{code:c};cur=null;authSubs.forEach(f=>f(null))},
  reauthenticateWithPopup:async()=>{window.__fakeAuth.push('reauth');const c=window.__fakeReErr;window.__fakeReErr=0;if(c)throw{code:c}}});
 const auth={get currentUser(){return cur},onAuthStateChanged(f){authSubs.push(f);setTimeout(()=>f(cur),0)},
  signInWithPopup:async()=>{cur=mkU(false);authSubs.forEach(f=>f(cur))},signInAnonymously:async()=>{cur=mkU(true);authSubs.forEach(f=>f(cur))},signOut:async()=>{cur=null;authSubs.forEach(f=>f(null))}};
 if(window.__fakeAutoLogin){cur=mkU(true)}
 const db={ref:p=>ref(p||''),goOffline(){window.__fbGo=(window.__fbGo||0)+1;window.__fakefbNet(false)},goOnline(){if(!window.__fbDown)window.__fakefbNet(true)}};
 const firebase={initializeApp:()=>({}),auth:Object.assign(()=>auth,{GoogleAuthProvider:function(){}}),database:Object.assign(()=>db,{ServerValue:{TIMESTAMP:TSV}})};
 window.firebase=firebase;window.__fakefbWrite=write;window.__fakefbLoad=load;})();
