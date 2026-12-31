# v0.99634: every character chooses its own guild. 1) in the game only: on / off per character; 2) with the new rules (guser g, g2, g3 + guser/_v): up to 3 guilds per account
import os,json
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
def ed(f,L,root='src/'):
    p=D+root+f;s=open(p,encoding='utf8',newline='').read()
    for x in L:
        a,b=x[:2];n=x[2] if len(x)>2 else 1
        assert s.count(a)==n,(f,s.count(a),a[:110]);s=s.replace(a,b)
    open(p,'w',encoding='utf8',newline='').write(s)
G='js/38zk_guild.js'
ed(G,[
("One guild per player, shared by all of the player's characters.","A member is an account, not a character: several characters of one player in one guild take one seat and share rank and points. Since v0.99634 every character says for itself where it belongs (me.gx = guild id or '-'; nothing = a save from before, follows guser g). guser/<uid> {g,g2,g3,a}: up to 3 guilds per account when the rules have guser/_v (GU.mx=1), otherwise 1. Points a day, storage limits and the weekly chest are counted per account. After leaving, a character waits a day before another guild (me.gl)."),
("const GU={on:null,","const GU={s:{},mx:null,k:'g',pm:null,on:null,"),
("GU.api=api;GU.on=1;GU.g=u&&typeof u.g==='string'?u.g:'';GU.a=u&&typeof u.a==='string'?u.a:'';guWatch();guAsk();guDraw()}","GU.api=api;guSlots(u);GU.on=1;guMx();guPick();guDraw()}"),
("function guWatch(){",r"""/* ---------- which guild does this character wear ---------- */
const guKeys=()=>GU.mx===1?['g','g2','g3']:['g'],guKeyOf=id=>id?['g','g2','g3'].find(k=>GU.s[k]===id)||'':'',guIds=()=>['g','g2','g3'].map(k=>GU.s[k]).filter(Boolean);
function guSlots(u){u=u||{};const f=x=>typeof x==='string'?x:'';GU.s={g:f(u.g),g2:f(u.g2),g3:f(u.g3)};GU.a=f(u.a)}
async function guMx(){if(GU.mb)return;GU.mb=1;try{await GU.api.get('guser/_v');GU.mx=1;guDraw()}catch(e){if(/PERMISSION|denied/i.test(String(e&&(e.code||e.message)||e)))GU.mx=0}GU.mb=0}
/* my other characters in this guild */
const guMine=id=>slots.filter((s,i)=>valid(s)&&!s.gm&&!(me&&!me.gm&&i===me.slot)&&(s.gx===undefined?GU.s.g:s.gx)===id);
/* the request was sent by one character; saves from before do not say which */
const guA=()=>GU.a&&(me.gap===GU.a||!slots.some((s,i)=>valid(s)&&i!==me.slot&&s.gap===GU.a))?GU.a:'';
const guWait=id=>{const l=me.gl,t=l&&l.g!==id&&!guKeyOf(id)?+l.t+864e5-Date.now():0;return t>0&&t<=864e5?t:0},guWaitS=t=>`ตัวนี้เพิ่งออกจากกิลด์ เข้ากิลด์ใหม่ได้ในอีก ${Math.max(1,Math.ceil(t/36e5))} ชั่วโมง`;
const guFull=()=>GU.mx===1?'บัญชีนี้อยู่ครบ 3 กิลด์แล้ว':'ตอนนี้ 1 บัญชีอยู่ได้ 1 กิลด์ ตัวนี้เลือกเข้ากิลด์เดียวกับตัวอื่น หรือไม่มีกิลด์ก็ได้';
/* a free place on the account; a place whose guild put us out meanwhile counts as free */
async function guFree(){const K=guKeys();for(const k of K)if(!GU.s[k])return k;for(const k of K)if(!await GU.api.get('guilds/'+GU.s[k]+'/m/'+GU.uid)){GU.s[k]='';return k}return''}
function guPick(){if(!me||!guOn())return;let w=me.gx;if(w===undefined){w=GU.s.g||'-';if(!me.gm){me.gx=w;save()}}
 if(w!=='-'&&!guKeyOf(w)){if(GU.rf!==w){if(!GU.rb){GU.rb=1;GU.api.get('guser/'+GU.uid).then(u=>{guSlots(u);GU.rf=w}).catch(()=>{}).finally(()=>{GU.rb=0})}return}GU.rf='';w=me.gx='-';save()}
 const id=w==='-'?'':w;if(id===GU.g&&GU.pm===me)return;if(GU.pm!==me)GU.hb=0;const ch=id!==GU.g||!GU.off&&!!id;GU.pm=me;GU.g=id;GU.k=guKeyOf(id)||'g';if(ch){GU.pr=0;GU.sel='';G2.cl=0;guWatch()}guAsk()}
/* put on a guild the account is in / take it off; the member stays because another character is still there */
function guWear(id){me.gx=id;me.gap='';guPick();guSync();save(true);sfx('mvp');toast('ตัวนี้เข้ากิลด์เดียวกับตัวอื่นของคุณแล้ว');guDraw()}
function guOff(){me.gl={g:me.gx&&me.gx!=='-'?me.gx:GU.g,t:Date.now()};me.gx='-';me.gd=null;GU.arm='';guPick();save(true)}
function guWatch(){"""),
("GU.g='';GU.d=null;if(GU.off){GU.off();GU.off=null}GU.api.upd({['guser/'+GU.uid+'/g']:null}).catch(()=>{});","GU.g='';GU.d=null;if(GU.off){GU.off();GU.off=null}{const k=guKeyOf(id);if(k){GU.s[k]='';GU.api.upd({['guser/'+GU.uid+'/'+k]:null}).catch(()=>{})}}if(me&&me.gx===id){me.gx='-';save()}"),
("if(!GU.a||GU.g)return;const id=GU.a;","if(!me||!guA()||GU.g)return;const id=GU.a;"),
("function guSync(){if(!me||!guOn())return;const d=GU.d;","function guSync(){if(!me||!guOn())return;guPick();const d=GU.pm===me?GU.d:null;"),
("else if(!GU.g&&me.gd&&me.gd.o){me.gd=null;save()}}","else if(!GU.g&&GU.pm===me&&me.gx==='-'&&me.gd&&me.gd.o){me.gd=null;save()}}"),
("GPT={d:String(o.d||''),n:o.n|0,q:cl(o.q|0,0,1000)}","GPT={d:String(o.d||''),n:o.n|0,q:cl(o.q|0,0,1000),g:typeof o.g==='string'?o.g:undefined,o:o.o&&typeof o.o==='object'?o.o:{}}"),
("function gpAdd(n){if(!guOn()||!guMe()||!me||me.gm)return;","/* points not sent yet belong to the guild they were earned for */function gpFor(){if(GPT.g===GU.g)return;const o=GPT.o=GPT.o||{};if(GPT.g){if(GPT.q)o[GPT.g]=GPT.q;GPT.q=cl(o[GU.g]|0,0,1000)}delete o[GU.g];GPT.g=GU.g;gpSave()}\nfunction gpAdd(n){if(!guOn()||!guMe()||!me||me.gm)return;gpFor();"),
("async function gpSend(){const m=guMe();if(!m||!GPT.q","async function gpSend(){const m=guMe();if(m)gpFor();if(!m||!GPT.q"),
("async function guJoin(id){if(GU.g||GU.busy||!me||me.gm)return false;GU.busy=1;GU.join=id;try{","async function guJoin(id,sw){if(GU.g||GU.busy||!me||me.gm)return false;if(guKeyOf(id)){guWear(id);return true}const w8=sw?0:guWait(id);if(w8){toast(guWaitS(w8));return false}GU.busy=1;GU.join=id;try{const own=me,key=await guFree();if(!key){toast(guFull());return false}"),
("[p+'a/'+U]:null,['guser/'+U]:{g:id},['glist/'+id]:guList(d)});GU.g=id;GU.a='';GPT.q=0;gpSave();guAsk();guWatch();","[p+'a/'+U]:null,['guser/'+U+'/'+key]:id,...(GU.a===id?{['guser/'+U+'/a']:null}:{}),['glist/'+id]:guList(d)});GU.s[key]=id;if(GU.a===id)GU.a='';if(me!==own)return false;me.gx=id;me.gap='';guPick();save();"),
("await guDo(async()=>{const t=await GU.api.get('gname/'+k);","await guDo(async()=>{const key=await guFree();if(!key)throw{msg:guFull()};const t=await GU.api.get('gname/'+k);"),
("['gname/'+k]:id,['guser/'+U]:{g:id}};if(GU.a)o['guilds/'+GU.a+'/a/'+U]=null;","['gname/'+k]:id,['guser/'+U+'/'+key]:id},a=guA();if(a){o['guilds/'+a+'/a/'+U]=null;o['guser/'+U+'/a']=null}"),
("if(!old)me.z-=5000;GU.g=id;GU.a='';GPT.q=0;gpSave();me.gd={id,n:nm,e:0,cr,o:1};guAsk();guWatch();guMade(nm)}","if(!old)me.z-=5000;GU.s[key]=id;if(a)GU.a='';me.gx=id;me.gap='';me.gd={id,n:nm,e:0,cr,o:1};guPick();guMade(nm)}"),
("const d=GU.d,U=GU.uid,id=GU.g;if(!d)return false;GU.lv=1;","const d=GU.d,U=GU.uid,id=GU.g,key=GU.k,out=()=>{GU.s[key]='';return true};if(!d)return false;GU.lv=1;"),
("['guser/'+U+'/g']:null},g2End(id)));return true}\n const m=","['guser/'+U+'/'+key]:null},g2End(id)));return out()}\n const m="),
("guList({info:d.info,m,x:d.x}),['guser/'+U+'/g']:null});return true}","guList({info:d.info,m,x:d.x}),['guser/'+U+'/'+key]:null});return out()}"),
(" if(u.g){const d=await api.get('guilds/'+u.g),q="," const gone=[u.g,u.g2,u.g3].filter(Boolean);for(const g0 of gone){u.g=g0;const d=await api.get('guilds/'+u.g),q="),
(" if(u.g&&G2.on===1){await api.upd({['gwk/'+u.g+'/'+U]:null}).catch(()=>{});"," if(gone.length&&G2.on===1){for(const g0 of gone)await api.upd({['gwk/'+g0+'/'+U]:null}).catch(()=>{});"),
("await api.upd({['guser/'+U]:null});GU.g='';GU.a='';","await api.upd({['guser/'+U]:null});GU.s={};GU.g='';GU.a='';"),
("else if(guOn()){guSync();guBeat()}","else if(guOn()){if(GU.mx===null)guMx();guSync();guBeat()}"),
# windows
("A=GU.a&&(GU.list||[]).find(e=>e.id===GU.a);\n","A=GU.a&&(GU.list||[]).find(e=>e.id===GU.a),mA=guA(),own=guIds(),w8=guWait(''),full=guKeys().every(k=>GU.s[k]),nmOf=id=>(GU.list||[]).find(e=>e.id===id)||(s=>s&&{id,n:s.gd.n,cr:crFix(s.gd.cr,s.gd.e)})(slots.find(s=>valid(s)&&s.gd&&s.gd.id===id));\n const mine=own.map(id=>{const e=nmOf(id),c=guMine(id);return e?`<div class=\"gdr new\">${crImg(e.cr,38)}<div><b>${esc(e.n)}</b><small>${c.length?'ตัวของคุณที่อยู่: '+esc(c.slice(0,3).map(s=>clip(s.n,10)).join(', '))+(c.length>3?` +${c.length-3}`:''):'บัญชีของคุณเป็นสมาชิกอยู่'}</small></div><button class=\"kgo g2 nwgo\" data-guwear=\"${esc(id)}\">เข้าเลย</button></div>`:''}).join('');\n"),
("${GU.a===e.id?'<button class=\"nwgo w\" data-guax=\"1\">ยกเลิก</button>'","${own.includes(e.id)?'<em>กิลด์ของคุณ</em>':mA===e.id?'<button class=\"nwgo w\" data-guax=\"1\">ยกเลิก</button>'"),
("${GU.a||me.lv<15?'disabled':''}>ขอเข้า</button>","${GU.a||me.lv<15||full||w8?'disabled':''}>ขอเข้า</button>"),
("${GU.a?`<div class=\"gdn\">ส่งคำขอเข้า ${esc(A?A.n:'กิลด์')} แล้ว<small>พอเขารับ คุณจะเข้ากิลด์ให้เองทันทีที่ออนไลน์</small></div>`:''}","${mA?`<div class=\"gdn\">ส่งคำขอเข้า ${esc(A?A.n:'กิลด์')} แล้ว<small>พอเขารับ คุณจะเข้ากิลด์ให้เองทันทีที่ออนไลน์</small></div>`:GU.a?`<div class=\"gdn\">ตัวอื่นของคุณส่งคำขอเข้า ${esc(A?A.n:'กิลด์')} ค้างไว้<small>ขอได้ทีละกิลด์ รอตัวนั้นเข้าก่อน หรือไปยกเลิกที่ตัวนั้น</small></div>`:''}${mine?`<span class=\"nwt\">กิลด์ของตัวละครอื่นของคุณ</span>${mine}`:''}${w8?`<div class=\"gdn\">${guWaitS(w8)}</div>`:full?`<div class=\"gdn\">${guFull()}</div>`:''}${guOwn()}"),
("function guFind(n,msg){","const guOwn=()=>cloud.gm&&window.LuminaAuth&&GU.mx===0?'<div class=\"gdn\">⚠️ ยังไม่ได้วางกฎ Firebase ชุดใหม่<small>วางแล้ว แต่ละตัวละครจะอยู่คนละกิลด์ได้ (เห็นเฉพาะเจ้าของเกม)</small></div>':'';\nfunction guFind(n,msg){"),
("f:`<button class=\"kgo w\" data-gleave=\"1\">${GU.arm==='lv'?(r===4?'แตะอีกครั้งเพื่อยุบกิลด์ถาวร':'แตะอีกครั้งเพื่อออก'):r===4?'ยุบกิลด์':'ออกจากกิลด์'}</button>","f:`${mc?`<button class=\"kgo\" data-guoff=\"1\">${GU.arm==='off'?'แตะอีกครั้งเพื่อยืนยัน':`ให้ ${esc(clip(me.n,12))} ออกจากกิลด์ (ตัวเดียว)`}</button><p class=\"kft\">ตัวอื่นของคุณอีก ${mc} ตัวยังอยู่ ยศและแต้มไม่หาย</p>`:''}<button class=\"kgo w\" data-gleave=\"1\">${GU.arm==='lv'?(r===4?'แตะอีกครั้งเพื่อยุบกิลด์ถาวร':'แตะอีกครั้งเพื่อออก'):r===4?'ยุบกิลด์':mc?`ออกทั้งบัญชี (${mc+1} ตัว)`:'ออกจากกิลด์'}</button>"),
(" if(GU.ed===1){return Object.assign("," if(GU.ed===1){const mc=me.gm?0:guMine(GU.g).length;return Object.assign("),
# taps
("me.gd=null;save(true);closeDlg();toast(`ออกจากกิลด์ ${n0||''} แล้ว`)};","if(guOn()&&me.gx&&me.gx!=='-')guOff();me.gd=null;save(true);closeDlg();toast(`ออกจากกิลด์ ${n0||''} แล้ว`)};"),
(" else if(d.guap){const id=d.guap;"," else if(d.guwear){if(guKeyOf(d.guwear)&&!GU.g&&!me.gm)guWear(d.guwear)}\n else if(d.guoff){if(!arm('off')||!guMine(GU.g).length)return;const n0=me.gd&&me.gd.n;guOff();closeDlg();toast(`ออกจากกิลด์ ${n0||''} แล้ว`)}\n else if(d.guap){const id=d.guap;if(me.gm||GU.a||guWait(id))return;"),
("GU.a=id;guAsk()},'ส่งคำขอแล้ว')","GU.a=id;me.gap=id;save();guAsk()},'ส่งคำขอแล้ว')"),
("GU.a='';guAsk()},'ยกเลิกคำขอแล้ว')","GU.a='';me.gap='';save();guAsk()},'ยกเลิกคำขอแล้ว')"),
("if(GU.g){if(guR()===4){toast('คุณเป็นหัวหน้ากิลด์ ต้องโอนตำแหน่งหรือยุบกิลด์ก่อน');return}try{await guLeave();GU.g='';GU.d=null;if(GU.off){GU.off();GU.off=null}GU.lv=0}catch(e){toast(guErr(e));return}}await guJoin(G.id);guSync();return}","if(me.gm)return;if(GU.g){const old=GU.g,w8=guWait(G.id);if(w8){toast(guWaitS(w8));return}try{if(guMine(old).length){if(!guKeyOf(G.id)&&!await guFree()){toast(guFull());return}}else{if(guR()===4){toast('คุณเป็นหัวหน้ากิลด์ ต้องโอนตำแหน่งหรือยุบกิลด์ก่อน');return}await guLeave()}guOff();GU.lv=0}catch(e){toast(guErr(e));return}await guJoin(G.id,1)}else await guJoin(G.id);guSync();return}"),
])

ed('js/38zo_guild2.js',[
("if(o.c||me.gwc===w)msg='สัปดาห์นี้รับหีบไปแล้ว'","if(o.c||gwGot())msg='สัปดาห์นี้รับหีบไปแล้ว'"),
("const gwGift=()=>","/* one chest a week for the whole account, whichever guild it came from */\nconst gwGot=()=>{const w=gwW();return me.gwc===w||slots.some(s=>valid(s)&&!s.gm&&+s.gwc===w)};\nconst gwGift=()=>"),
("got=!!me0.c||me.gwc===gwW();","got=!!me0.c||gwGot();"),
("ผลงานส่งขึ้นทุก 1 นาที</p>","ผลงานส่งขึ้นทุก 1 นาที · หีบรับได้บัญชีละ 1 ครั้งต่อสัปดาห์</p>"),
])
ed('js/05_state_maps_save.js',[("gd:me.gd||null,gm:me.gm?1:0,","gd:me.gd||null,gx:typeof me.gx==='string'?me.gx.slice(0,12):undefined,gap:me.gap?String(me.gap).slice(0,12):undefined,gl:me.gl&&+me.gl.t>Date.now()-864e5?{g:String(me.gl.g||'').slice(0,12),t:+me.gl.t}:undefined,gm:me.gm?1:0,"),
("`<p class=\"note\">ถ้ารับ จะออกจากกิลด์ ${esc(me.gd.n)} เดิม</p>`","`<p class=\"note\">ถ้ารับ ตัวนี้จะออกจากกิลด์ ${esc(me.gd.n)} เดิม</p>`")])
ed('js/09_player_drops_fx.js',[("return Object.assign(newChar0(n,hr,code),{tut:1})","return Object.assign(newChar0(n,hr,code),{tut:1,gx:'-'})")])
ed('js/39_start_news.js',[("VER='0.99633'","VER='0.99634'"),("NEWSN=289","NEWSN=290"),
("พร้อมการ์ด 4 ใบ'];","พร้อมการ์ด 4 ใบ','🛡️ ตัวละครแต่ละตัวเลือกกิลด์เองได้แล้ว ตัวใหม่เริ่มแบบไม่มีกิลด์ และให้ตัวเดียวออกจากกิลด์ได้โดยยศกับแต้มไม่หาย'];"),
("s.ts?ago(s.ts):''].filter(Boolean).join(' · ')}</div>","s.ts?ago(s.ts):''].filter(Boolean).join(' · ')}</div>${s.gd&&s.gd.n&&s.gx!=='-'?`<div class=\"m\">${gemI(s.gd)}${esc(clip(s.gd.n,16))}</div>`:''}")])
# rules: g, g2, g3 and the mark guser/_v
for rp in('online/database.rules.json',):
    J=json.load(open(D+rp,encoding='utf8'));R=J['rules'];g=R['guilds']['$g'];U1="newData.parent().parent().child('guser').child(auth.uid)";U2="newData.parent().parent().parent().parent().child('guser').child(auth.uid)"
    one=lambda u:f"{u}.child('g').val()===$g";three=lambda u:"("+"||".join(f"{u}.child('{k}').val()===$g" for k in('g','g2','g3'))+")"
    assert g['.write'].count(one(U1))==1;g['.write']=g['.write'].replace(one(U1),three(U1))
    w=g['m']['$u']['.write'];assert w.count(one(U2))==1;g['m']['$u']['.write']=w.replace(one(U2),three(U2))
    u=R['guser']['$u'];keep="&&".join(f"(!data.child('{k}').exists()||newData.child('{k}').val()===data.child('{k}').val()||!newData.parent().parent().child('guilds').child(data.child('{k}').val()).child('m').child(auth.uid).exists())" for k in('g','g2','g3'))
    u['.write']=u['.write']+"&&"+keep
    # no guild twice
    base=u['g']['.validate']
    for k,o in(('g',('g2','g3')),('g2',('g','g3')),('g3',('g','g2'))):u[k]={'.validate':base+''.join(f"&&newData.parent().child('{x}').val()!==newData.val()" for x in o)}
    oth=u.pop('$other');u['$other']=oth
    R['guser']={'_v':{'.read':'auth!=null','.write':False},**R['guser']}
    open(D+rp,'w',encoding='utf8').write(json.dumps(J,indent=2,ensure_ascii=False))
