/* ===== v0.9.9958 item icons are kept on this device =====
   An icon is drawn and packed once per game version; after that it comes from the browser's own store, so the first look into the bag after opening the game is quick.
   Only pictures of items are kept (key: version|item); without a store everything works as before. */
const ICS={db:null,q:[],w:0,n:0};
function icKeep(id){if(!ICS.db)return;ICS.q.push(id);if(!ICS.w){ICS.w=1;setTimeout(icFlush,1500)}}
/* a few at a time, in a quiet moment */
function icFlush(){ICS.w=0;if(!ICS.db||!ICS.q.length)return;if(!document.hidden&&me&&me.atkA&&now()-me.atkA<2500){ICS.w=1;setTimeout(icFlush,1500);return}
 try{const s=ICS.db.transaction('i','readwrite').objectStore('i');for(const id of ICS.q.splice(0,12))s.put(iconU[id],VER+'|'+id)}catch(e){ICS.db=null;return}if(ICS.q.length){ICS.w=1;setTimeout(icFlush,300)}}
try{const r=indexedDB.open('lumina-icons',1);r.onupgradeneeded=()=>{r.result.createObjectStore('i')};r.onerror=e=>{e.preventDefault&&e.preventDefault()};
 r.onsuccess=()=>{const db=r.result;db.onversionchange=()=>{db.close();ICS.db=null};try{const R=IDBKeyRange.bound(VER+'|',VER+'|\uffff'),s=db.transaction('i','readwrite').objectStore('i'),a=s.getAllKeys(R),b=s.getAll(R);
  b.onsuccess=()=>{const K=a.result,V=b.result;K.forEach((k,i)=>{const id=k.slice(VER.length+1),u=V[i];if(IT[id]&&!iconU[id]&&typeof u==='string'&&u.startsWith('data:image/png;base64,')){iconU[id]=u;ICS.n++}});ICS.db=db;
   const o=s.openKeyCursor();o.onsuccess=()=>{const c=o.result;if(!c)return;if(!String(c.key).startsWith(VER+'|'))s.delete(c.key);c.continue()}}}catch(e){}}}catch(e){}
