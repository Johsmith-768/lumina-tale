/* ===== v0.9.9915 owner's gift tab, also for giving lost things back: up to 5 kinds in one letter, upgrade level, search, a filter with only the items the storage could lose (ITLATE), players seen lately (not only who is online now), or straight into the owner's own bag.
   A gift to one player can be claimed once per player, not once per character (STOR.gc). GF = the form, kept while the window redraws. */
const GF={cart:[],to:'all',z:0,msg:'',days:'7',s:'',f:0,id:'',q:1,r:0},GFK='lumina-gmppl';let gfPL={};try{const o=JSON.parse(localStorage.getItem(GFK)||'{}');if(o&&typeof o==='object')gfPL=o}catch(e){}
const ITLATE=id=>!!IT[id]&&!IT05.has(id),gfRf=id=>IT[id].k==='eq'&&!RFX.includes(IT[id].sl);
const gfN=([id,q,r])=>`${IT[id].n}${r?' +'+r:''}${q>1?' x'+q:''}`;
const gfIt=e=>{const id=e[0],q=cl(+e[1]|0,1,9999),r=gfRf(id)?cl(+e[2]|0,0,10):0;return r?[id,q,r]:[id,q]};
function gfSeen(){if(!cloud.gm)return;const t=gmNow();let c=0;for(const p of gmOnline())if(p.by&&p.by!=='all'){const o=gfPL[p.by];if(!o||o.n!==p.n||o.lv!==p.lv||t-o.at>6e5){gfPL[p.by]={n:p.n,lv:p.lv,at:t};c=1}}
 if(c){gfPL=Object.fromEntries(Object.entries(gfPL).sort((a,b)=>b[1].at-a[1].at).slice(0,40));try{localStorage.setItem(GFK,JSON.stringify(gfPL))}catch(e){}}}
setInterval(()=>{try{gfSeen()}catch(e){}},10000);
function gfOpts(){const s=GF.s.trim().toLowerCase(),L=Object.keys(IT).filter(id=>IT[id].k!=='quest'&&!IT[id].mp&&(!GF.f||ITLATE(id))&&(!s||IT[id].n.toLowerCase().includes(s)));if(!L.includes(GF.id))GF.id=L[0]||'';return L.map(id=>`<option value="${id}" ${id===GF.id?'selected':''}>${esc(IT[id].n)}</option>`).join('')||'<option value="">ไม่พบไอเทม</option>'}
function gfRead(){const v=(k,d)=>{const e=$(k);return e?e.value:d};GF.id=v('#gmGi',GF.id);GF.q=cl(+v('#gmGq',GF.q)|0,1,9999);GF.r=cl(+v('#gmGr',GF.r)|0,0,10);GF.z=cl(+v('#gmGz',GF.z)|0,0,1e8);GF.to=v('#gmGto',GF.to)||'all';GF.days=v('#gmGd',GF.days);GF.msg=v('#gmGm',GF.msg);GF.s=v('#gmGs',GF.s)}
function gfHtml(H,inp,sel){gfSeen();const on=gmOnline(),O=new Set(on.map(p=>p.by)),old=Object.entries(gfPL).filter(([by])=>!O.has(by)&&by!==cloud.uid);if(GF.to!=='all'&&GF.to!==cloud.uid&&!O.has(GF.to)&&!gfPL[GF.to])GF.to='all';const op=(v,l)=>`<option value="${esc(v)}" ${v===GF.to?'selected':''}>${l}</option>`;
 return H('🧪 ยาวิเศษสำหรับทดสอบ (เข้ากระเป๋าตัวละครนี้)')+mpRow()+H('แจกของ / คืนของ (ส่งเข้ากล่องจดหมาย)')+
 `<div class="ia" style="gap:6px"><input id="gmGs" maxlength="30" value="${esc(GF.s)}" placeholder="ค้นหาชื่อไอเทม" ${inp.replace('width:100%','flex:1;min-width:0')}><button data-gmcf="1" class="${GF.f?'sel':''}" style="flex:none">🧰 ของที่เคยหาย</button></div>
 <div class="ia" style="gap:6px;margin-top:6px"><select id="gmGi" style="flex:1;min-width:0;font:13px Mitr,sans-serif">${gfOpts()}</select>x<input id="gmGq" type="number" min="1" max="9999" value="${GF.q}" style="width:54px"></div>
 <div class="ia" style="gap:6px;margin-top:6px">ตีบวก <select id="gmGr" ${sel}>${Array.from({length:11},(_,i)=>`<option value="${i}" ${i===GF.r?'selected':''}>+${i}</option>`).join('')}</select><button data-gmcadd="1" style="flex:1" ${GF.cart.length>4?'disabled':''}>➕ ใส่ในห่อ (${GF.cart.length}/5)</button></div>`+
 (GF.cart.length?`<div class="mlA" style="margin:6px 0">${GF.cart.map((e,i)=>`<button data-gmcdel="${i}" style="display:inline-flex;align-items:center;gap:4px;padding:2px 8px"><img src="${iconURL(e[0])}" alt="" style="width:26px;height:26px">${esc(gfN(e))} ✕</button>`).join('')}</div>`:'')+
 `<div class="ia" style="gap:6px;margin-top:6px;flex-wrap:wrap">เงิน <input id="gmGz" type="number" min="0" max="100000000" value="${GF.z}" style="width:96px"><select id="gmGd" ${sel}>${[['1','รับได้ 1 วัน'],['3','3 วัน'],['7','7 วัน'],['30','30 วัน']].map(([v,l])=>`<option value="${v}" ${v===GF.days?'selected':''}>${l}</option>`).join('')}</select></div>
 <div class="ia" style="gap:6px;margin-top:6px">ถึง <select id="gmGto" ${sel.replace('style="','style="flex:1;min-width:0;')}>${op('all','ทุกคน')}${cloud.uid?op(cloud.uid,'ตัวละครปกติของฉัน'):''}${on.map(p=>op(p.by,`🟢 ${esc(p.n)} Lv${p.lv}`)).join('')}${old.map(([by,p])=>op(by,`${esc(clip(String(p.n),14))} Lv${p.lv|0} · ${mlTime(+p.at||0)}`)).join('')}</select></div>
 <div class="ia" style="gap:6px;margin-top:6px"><input id="gmGm" maxlength="60" ${inp.replace('width:100%','flex:1;min-width:0')} value="${esc(GF.msg)}" placeholder="ข้อความ เช่น สุขสันต์วันคริสต์มาส!"><button data-gmcmsg="1" style="flex:none">คืนของ</button></div>
 <div class="ia" style="gap:6px;margin-top:8px"><button class="pri" data-gmgift="1" style="flex:2">📬 ส่งจดหมาย</button><button data-gmcself="1" style="flex:1">ใส่กระเป๋าตัวนี้</button></div>`+
 (GMS.gifts.length?GMS.gifts.slice().reverse().map(g=>`<div class="vrow"><span class="vn">${g.to==='all'?'ทุกคน':esc(g.n||'ผู้เล่น')} · ${esc(g.it.map(gfN).concat(g.z?[g.z.toLocaleString()+' z']:[]).join(', '))}<br><small>${g.until?'ถึง '+new Date(g.until).toLocaleDateString():''} ${esc(g.msg)}</small></span><button data-gmgdel="${esc(g.id)}">ลบ</button></div>`).join(''):'<p class="note">ยังไม่มีของขวัญ</p>')+`<p class="note">ส่งถึงคนเดียว: รับได้ครั้งเดียวต่อผู้เล่น · ส่งถึงทุกคน: รับได้ตัวละครละครั้ง · รายชื่อรวมคนที่เคยเจอในเครื่องนี้ 40 คนล่าสุด</p>`}
const gfList=()=>GF.cart.length?GF.cart.slice(0,5):IT[GF.id]?[gfIt([GF.id,GF.q,GF.r])]:[];
async function gfClick(d){gfRead();const t=gmNow();
 if(d.gmcf){GF.f=GF.f?0:1;gmUI2();return true}
 if(d.gmcadd){if(IT[GF.id]&&GF.cart.length<5){GF.cart.push(gfIt([GF.id,GF.q,GF.r]));GF.q=1;GF.r=0}gmUI2();return true}
 if(d.gmcdel!=null){GF.cart.splice(+d.gmcdel,1);gmUI2();return true}
 if(d.gmcmsg){GF.msg='คืนของที่หายจากคลัง ขอโทษด้วยนะ';GF.days='30';gmUI2();return true}
 const it=gfList();if(!it.length&&!GF.z){gmUI2('เลือกไอเทม');return true}
 if(d.gmcself){const add=it.reduce((a,[id,q])=>a+IT[id].w*q,0);if(weight(me)+add>der(me).maxw){gmUI2('กระเป๋าหนักเกินไป');return true}gfGive(it);me.z+=GF.z;gxOlog('self',{it,z:GF.z});me._eb=null;renderBar();save(true);GF.cart=[];GF.z=0;gmUI2('ใส่กระเป๋าตัวละครนี้แล้ว');return true}
 const to=GF.to,P=gmOnline().find(p=>p.by===to)||gfPL[to],n=to==='all'?'':to===cloud.uid?'ตัวละครของฉัน':P?P.n:'ผู้เล่น',g={id:uid(),to,n,it,z:GF.z,msg:clip(GF.msg.trim(),60),until:t+(+GF.days||7)*864e5,t};
 if(await gmPut({gifts:GMS.gifts.concat([g]).slice(-30)})){GF.cart=[];GF.z=0;gmUI2(`ส่งของขวัญถึง ${to==='all'?'ทุกคน':n} แล้ว`)}else gmUI2('ส่งไม่สำเร็จ ของยังอยู่ในห่อ ลองใหม่อีกครั้ง');return true}
/* items of a letter into the bag, with their level */
function gfGive(it){for(const[id,q,r]of it){if(r&&gfRf(id))for(let i=0;i<Math.min(q,50);i++)addItem(id,1,{r:cl(r|0,0,10)});else addItem(id,q)}}
document.addEventListener('input',e=>{if(e.target.id!=='gmGs')return;GF.s=e.target.value;const s=$('#gmGi');if(s){GF.id=s.value;s.innerHTML=gfOpts()}});
