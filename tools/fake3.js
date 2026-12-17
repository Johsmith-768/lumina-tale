(()=>{const me=Math.random().toString(36).slice(2,14);window.__perr=[];
function mk(name){const bc=new BroadcastChannel('fr-'+name);let mine={},alive=true;const peers=new Map(),subs=[],errs=[];
 const snap=()=>[{peer:me,by:null,isMe:true,sameTab:true,kind:'viewer',guest:false,presence:mine,updatedAt:Date.now()},...peers.values()];
 const emit=()=>{if(!alive)return;const p=snap();subs.forEach(f=>f({peers:p,joined:[],left:[],updated:[]}))};
 bc.onmessage=e=>{if(!alive)return;const d=e.data;if(d.t==='p'){peers.set(d.peer,{peer:d.peer,by:d.by||null,isMe:false,sameTab:false,kind:'viewer',guest:false,presence:Object.freeze(d.p),updatedAt:Date.now()});emit()}else if(d.t==='leave'){peers.delete(d.peer);emit()}else if(d.t==='hello'){bc.postMessage({t:'p',peer:me,p:mine,by:window.__fakeBy||null})}};
 addEventListener('beforeunload',()=>{if(alive)bc.postMessage({t:'leave',peer:me})});bc.postMessage({t:'hello'});
 return{name,presence:async patch=>{if(!alive)throw{code:'invalid_argument'};const nx=Object.assign({},mine);for(const k in patch){if(patch[k]===null)delete nx[k];else nx[k]=patch[k]}
   const js=JSON.stringify(nx),n=new TextEncoder().encode(js).length;if(n>4096){window.__perr.push(name+' size '+n);throw{code:'invalid_argument'}}
   if(/NaN|Infinity/.test(JSON.stringify(Object.values(patch).map(v=>typeof v==='number'&&!isFinite(v)?'NaN':0))))window.__perr.push(name+' nonfinite '+Object.keys(patch).filter(k=>typeof patch[k]==='number'&&!isFinite(patch[k])));
   mine=nx;bc.postMessage({t:'p',peer:me,p:mine,by:window.__fakeBy||null})},
  onPeers:(f,er)=>{subs.push(f);if(er)errs.push(er);setTimeout(emit,0);return()=>{}},__drop:()=>{bc.postMessage({t:'leave',peer:me});alive=false;bc.close();errs.forEach(e=>e({code:'upstream_error',message:'drop'}))},onConnection:f=>{setTimeout(()=>f(true),0);return()=>{}},leave:async()=>{bc.postMessage({t:'leave',peer:me});alive=false;bc.close()}}}
const rooms={};const room={join:async n=>{if(rooms[n])return rooms[n];const r=mk(n);const lv=r.leave;r.leave=async()=>{delete rooms[n];return lv()};return rooms[n]=r}};
window.__fakeDrop=n=>{const r=rooms[n];if(r){delete rooms[n];r.__drop();return true}return false};window.claude={use:async n=>n==='room'?room:null};})();
if(window.__nosane===undefined)window.__nosane=1;
