(()=>{const bc=new BroadcastChannel('fdb'),subs={};const K=p=>'fdb:'+p;
 const get=p=>{try{return JSON.parse(localStorage.getItem(K(p))||'null')}catch(e){return null}};
 const fire=p=>{for(const f of subs[p]||[]){const v=get(p);f({exists:v!=null,data:()=>v})}};
 bc.onmessage=e=>fire(e.data);
 const doc=p=>({id:p.split('/').pop(),get:async()=>{const v=get(p);return{exists:v!=null,id:p.split('/').pop(),data:()=>v}},set:async v=>{localStorage.setItem(K(p),JSON.stringify(v));bc.postMessage(p);fire(p)},update:async v=>{const o=Object.assign({},get(p)||{},v);localStorage.setItem(K(p),JSON.stringify(o));bc.postMessage(p);fire(p)},delete:async()=>{localStorage.removeItem(K(p));bc.postMessage(p);fire(p)},
  onSnapshot:(f,er)=>{(subs[p]=subs[p]||[]).push(f);setTimeout(()=>{const v=get(p);f({exists:v!=null,data:()=>v})},0);return()=>{}}});
 const db={doc,collection:c=>({doc:k=>doc(c+'/'+k),get:async()=>{const docs=[];for(let i=0;i<localStorage.length;i++){const k=localStorage.key(i);if(k.startsWith('fdb:'+c+'/')){const id=k.slice(('fdb:'+c+'/').length);if(!id.includes('/'))docs.push({id,data:()=>JSON.parse(localStorage.getItem(k))})}}return{docs}}})};
 const user={id:async()=>window.__fakeBy||'u_anon',isOwner:async()=>!!window.__fakeOwner,can:async()=>true};
 const prev=window.claude.use;window.claude={use:async n=>n==='db'?db:n==='user'?user:prev(n)};})();
