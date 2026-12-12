/* ---------- inventory & equipment ---------- */
const stackable=id=>IT[id]&&IT[id].k!=='eq';
const invFind=u=>me&&me.inv.find(x=>x.u===u);
const invCount=id=>me?me.inv.reduce((n,x)=>n+(x.id===id?x.q:0),0):0;
const isEq=x=>!!me&&SLOTS.some(s=>me.eq[s]===x.u);
const canJob=(I,c)=>!I.jobs||I.jobs.split(' ').some(j=>j===c||j===baseOf(c)||j===(CLS[c]&&CLS[c].prev))||(I.wt==='bow'&&(c==='ro'||c==='sc'));
const csOf=x=>{const I=IT[x.id];return I?(I.cs||0)+(x.xs?1:0):0},CDIM=[1,.85,.7,.6];
const inm=x=>{const I=IT[x.id],cs=csOf(x);return`${x.r?'+'+x.r+' ':''}${I.n}${cs?` [${(x.c||[]).length}/${cs}]`:''}`};
const buyP=id=>Math.ceil((IT[id].b||0)*(1-(me?L(me,'dsc')*.02:0))),sellP=id=>Math.floor((IT[id].s||Math.floor((IT[id].b||0)/2))*(1+(me?L(me,'ovc')*.02:0)));
function weight(p){let w=0;for(const x of p.inv)w+=(IT[x.id]?IT[x.id].w:0)*x.q;return w}
function wep(p){const u=p.eq&&p.eq.weapon;return u?p.inv.find(x=>x.u===u):null}
function eqItems(p){const r=[];if(!p.eq)return r;for(const s of SLOTS){const u=p.eq[s];if(u){const x=p.inv.find(y=>y.u===u);if(x)r.push(x)}}return r}

/* ---------- equipment sets: bonuses stack by pieces worn ---------- */
/* v0.8.27: helmet + shield sets */
Object.assign(IT,{
 xh_abyss:{n:'หมวกเพชฌฆาตอเวจี',k:'eq',sl:'head',ic:'cap',hv:'abyss',c:'#3a3a44',def:14,mdef:8,str:5,vit:5,ls:2,cs:1,w:40,s:60000,lv:120,d:'แลกเหรียญหอคอย · เซ็ตอเวจี'},
 xs_abyss:{n:'โล่ปราการอเวจี',k:'eq',sl:'shield',ic:'shield',c:'#3a3a44',def:18,mdef:6,dr_demon:15,hpP:5,cs:1,w:100,s:60000,lv:120,d:'แลกเหรียญหอคอย · เซ็ตอเวจี'},
 xh_coni:{n:'หน้ากากไซเบอร์โอนิ',k:'eq',sl:'head',ic:'cap',hv:'coni',c:'#c8d0dc',def:10,mdef:6,agi:6,dex:4,crit:5,cs:1,w:40,s:60000,lv:115,d:'แลกเหรียญหอคอย · เซ็ตไซเบอร์โอนิ'},
 xs_coni:{n:'โล่ไซเบอร์อีจิส',k:'eq',sl:'shield',ic:'shield',c:'#c8d0dc',def:14,mdef:6,flee:8,mvs:5,cs:1,w:100,s:60000,lv:115,d:'แลกเหรียญหอคอย · เซ็ตไซเบอร์โอนิ'},
 xh_aseraph:{n:'หมวกเซราฟแห่งเอเธอร์',k:'eq',sl:'head',ic:'cap',hv:'aseraph',c:'#f2d36a',def:10,mdef:14,int:6,healP:10,cs:1,w:40,s:60000,lv:115,d:'คราฟต์จากเศษปริซึม · เซ็ตเซราฟ'},
 xs_aseraph:{n:'โล่ตราเซราฟ',k:'eq',sl:'shield',ic:'shield',c:'#f2d36a',def:14,mdef:12,elu:15,dr_undead:10,cs:1,w:100,s:60000,lv:115,d:'คราฟต์จากเศษปริซึม · เซ็ตเซราฟ'},
 xh_waste:{n:'หมวกจักรกลแดนร้าง',k:'eq',sl:'head',ic:'cap',hv:'waste',c:'#8a5232',def:12,mdef:8,vit:6,hpP:5,res_psn:30,cs:1,w:40,s:60000,lv:110,d:'แลกเหรียญนักผจญภัย · เซ็ตแดนร้าง'},
 xs_waste:{n:'โล่เศษเหล็กแดนร้าง',k:'eq',sl:'shield',ic:'shield',c:'#8a5232',def:17,mdef:6,res_stun:25,dr_brute:10,cs:1,w:100,s:60000,lv:110,d:'แลกเหรียญนักผจญภัย · เซ็ตแดนร้าง'},
 xh_void:{n:'หมวกผู้เดินในความว่าง',k:'eq',sl:'head',ic:'cap',hv:'void',c:'#5a4aa8',def:10,mdef:12,int:6,matkP:5,sp:150,cs:1,w:40,s:60000,lv:120,d:'คราฟต์จากเศษปริซึม · เซ็ตความว่าง'},
 xs_void:{n:'โล่หลุมดำ',k:'eq',sl:'shield',ic:'shield',c:'#5a4aa8',def:13,mdef:12,cst:8,sdr:2,cs:1,w:100,s:60000,lv:120,d:'คราฟต์จากเศษปริซึม · เซ็ตความว่าง'},
 xh_chrono:{n:'หมวกนาฬิกาโครนอส',k:'eq',sl:'head',ic:'cap',hv:'chrono',c:'#c9952e',def:10,mdef:10,dex:6,int:3,cst:6,cs:1,w:40,s:60000,lv:115,d:'คราฟต์จากเศษปริซึม · เซ็ตโครนอส'},
 xs_chrono:{n:'โล่เฟืองโครนอส',k:'eq',sl:'shield',ic:'shield',c:'#c9952e',def:14,mdef:10,hit:10,mvs:5,cs:1,w:100,s:60000,lv:115,d:'คราฟต์จากเศษปริซึม · เซ็ตโครนอส'},
 xh_bone:{n:'หมวกกระดูกบีฮีมอธ',k:'eq',sl:'head',ic:'cap',hv:'bone',c:'#e6d8b8',def:13,mdef:8,str:6,r_dragon:10,cs:1,w:40,s:60000,lv:125,d:'ดรอปจากมังกรดาราอนันต์ · เซ็ตบีฮีมอธ'},
 xs_bone:{n:'โล่กำแพงกระดูกมังกร',k:'eq',sl:'shield',ic:'shield',c:'#e6d8b8',def:18,mdef:8,dr_dragon:15,szl:5,cs:1,w:100,s:60000,lv:125,d:'ดรอปจากมังกรดาราอนันต์ · เซ็ตบีฮีมอธ'},
 xh_valk:{n:'หมวกวาลคิรี Mk.IV',k:'eq',sl:'head',ic:'cap',hv:'valk',c:'#28b8d6',def:11,mdef:9,dex:6,agi:3,hit:10,cs:1,w:40,s:60000,lv:115,d:'แลกเหรียญนักผจญภัย · เซ็ตวาลคิรี'},
 xs_valk:{n:'โล่ปราบจลาจลวาลคิรี',k:'eq',sl:'shield',ic:'shield',c:'#28b8d6',def:16,mdef:8,flee:6,res_frz:25,cs:1,w:100,s:60000,lv:115,d:'แลกเหรียญนักผจญภัย · เซ็ตวาลคิรี'},
 xh_plague:{n:'หน้ากากราชาโรคระบาด',k:'eq',sl:'head',ic:'cap',hv:'plague',c:'#4aff8a',def:10,mdef:10,int:4,luk:5,kh:50,cs:1,w:40,s:60000,lv:110,d:'แลกเหรียญนักผจญภัย · เซ็ตโรคระบาด'},
 xs_plague:{n:'โล่กระถางกำยานมรณะ',k:'eq',sl:'shield',ic:'shield',c:'#4aff8a',def:14,mdef:10,res_psn:40,r_insect:10,cs:1,w:100,s:60000,lv:110,d:'แลกเหรียญนักผจญภัย · เซ็ตโรคระบาด'},
 xh_shogun:{n:'หมวกโชกุนพิโรธ',k:'eq',sl:'head',ic:'cap',hv:'shogun',c:'#c22a26',def:13,mdef:8,str:6,dex:4,crit:3,cs:1,w:40,s:60000,lv:120,d:'แลกเหรียญหอคอย · เซ็ตโชกุน'},
 xs_shogun:{n:'โล่หน้ากากโอนิ',k:'eq',sl:'shield',ic:'shield',c:'#c22a26',def:17,mdef:7,atk:20,szm:5,cs:1,w:100,s:60000,lv:120,d:'แลกเหรียญหอคอย · เซ็ตโชกุน'}});
Object.assign(IT,{
 astcore:{n:'แก่นดารา',k:'etc',ic:'gem',c:'#7a5cff',w:1,s:500,d:'แก่นพลังจากมังกรดาราอนันต์ · ใช้คราฟต์อาวุธตำนานแอสทรัล'},
 lg_great:{n:'ดาบใหญ่ห้วงจักรวาล',k:'eq',sl:'weapon',wt:'sword',ic:'sword',c:'#7a5cff',atk:380,two:1,w:220,str:6,agi:6,vit:6,int:6,dex:6,luk:6,atkP:8,matkP:8,acM:8,cs:2,nt:1,uq:1,s:1,lv:120,jobs:'sw',d:'ไอเทมตำนาน · ผูกตัวละคร · ตีปกติ 8% เรียกดาวตกถล่มเป้าและรอบข้าง · คราฟต์ได้เมื่อผ่านหอคอยไร้ที่สิ้นสุดชั้น 100'},
 lg_staff:{n:'คทาเนบิวลา',k:'eq',sl:'weapon',wt:'staff',ic:'staff',c:'#7a5cff',atk:110,matkP:158,w:70,str:6,agi:6,vit:6,int:6,dex:6,luk:6,atkP:8,acM:8,cs:2,nt:1,uq:1,s:1,lv:120,jobs:'mg',d:'ไอเทมตำนาน · ผูกตัวละคร · ตีปกติ 8% เรียกดาวตกถล่มเป้าและรอบข้าง · คราฟต์ได้เมื่อผ่านหอคอยไร้ที่สิ้นสุดชั้น 100'},
 lg_bow:{n:'ธนูกลุ่มดาว',k:'eq',sl:'weapon',wt:'bow',ic:'bow',c:'#7a5cff',atk:250,two:1,w:80,str:6,agi:6,vit:6,int:6,dex:6,luk:6,atkP:8,matkP:8,acM:8,cs:2,nt:1,uq:1,s:1,lv:120,jobs:'ar',d:'ไอเทมตำนาน · ผูกตัวละคร · ตีปกติ 8% เรียกดาวตกถล่มเป้าและรอบข้าง · คราฟต์ได้เมื่อผ่านหอคอยไร้ที่สิ้นสุดชั้น 100'},
 lg_scep:{n:'คทาดาวศักดิ์สิทธิ์',k:'eq',sl:'weapon',wt:'mace',ic:'mace',c:'#7a5cff',atk:240,healP:15,w:110,str:6,agi:6,vit:6,int:6,dex:6,luk:6,atkP:8,matkP:8,acM:8,cs:2,nt:1,uq:1,s:1,lv:120,jobs:'ac',d:'ไอเทมตำนาน · ผูกตัวละคร · ตีปกติ 8% เรียกดาวตกถล่มเป้าและรอบข้าง · คราฟต์ได้เมื่อผ่านหอคอยไร้ที่สิ้นสุดชั้น 100'},
 lg_katar:{n:'คาทาร์สุริยคราส',k:'eq',sl:'weapon',wt:'katar',ic:'katar',c:'#7a5cff',atk:270,crit:8,two:1,w:140,str:6,agi:6,vit:6,int:6,dex:6,luk:6,atkP:8,matkP:8,acM:8,cs:2,nt:1,uq:1,s:1,lv:120,jobs:'as',d:'ไอเทมตำนาน · ผูกตัวละคร · ตีปกติ 8% เรียกดาวตกถล่มเป้าและรอบข้าง · คราฟต์ได้เมื่อผ่านหอคอยไร้ที่สิ้นสุดชั้น 100'},
 lg_dag:{n:'มีดดาวตก',k:'eq',sl:'weapon',wt:'dagger',ic:'dagger',c:'#7a5cff',atk:230,crit:12,w:60,str:6,agi:6,vit:6,int:6,dex:6,luk:6,atkP:8,matkP:8,acM:8,cs:2,nt:1,uq:1,s:1,lv:120,jobs:'th',d:'ไอเทมตำนาน · ผูกตัวละคร · ตีปกติ 8% เรียกดาวตกถล่มเป้าและรอบข้าง · คราฟต์ได้เมื่อผ่านหอคอยไร้ที่สิ้นสุดชั้น 100'},
 lg_ham:{n:'ค้อนดาวนิวตรอน',k:'eq',sl:'weapon',wt:'mace',ic:'mace',c:'#7a5cff',atk:260,w:120,str:6,agi:6,vit:6,int:6,dex:6,luk:6,atkP:8,matkP:8,acM:8,cs:2,nt:1,uq:1,s:1,lv:120,jobs:'mc',d:'ไอเทมตำนาน · ผูกตัวละคร · ตีปกติ 8% เรียกดาวตกถล่มเป้าและรอบข้าง · คราฟต์ได้เมื่อผ่านหอคอยไร้ที่สิ้นสุดชั้น 100'}});
const SETS=[
 {id:'dragon',n:'เซ็ตเกล็ดมังกร',it:['dhelm','darmor','dboots','dshield'],t:[[2,{atkP:3}],[4,{atkP:8,hpP:5}]]},
 {id:'star',n:'เซ็ตดารา',it:['stcrown','starmor','stcape','stboots','stglass'],t:[[2,{matkP:3,mdef:5}],[4,{atkP:6,matkP:6,flee:10}]]},
 {id:'ice',n:'เซ็ตน้ำแข็ง',it:['ftiara','fplate','srobe','scape','fboots'],t:[[2,{mdef:5}],[4,{hpP:8,flee:8}]]},
 {id:'adv',n:'เซ็ตนักผจญภัย',it:['qhat','adv','hood','boots'],t:[[2,{luk:2}],[4,{str:2,agi:2,vit:2,int:2,dex:2}]]},
 {id:'sage',n:'เซ็ตนักปราชญ์',it:['rglass','rose','mantle'],t:[[2,{int:2,dex:2,hit:5}],[3,{matkP:4,healP:5}]]},
 {id:'cute',n:'เซ็ตน่ารัก',it:['catband','hglass','bgum'],t:[[2,{flee:5}],[3,{luk:5,flee:8,crit:3}]]},
 {id:'gent',n:'เซ็ตสุภาพบุรุษ',it:['mstache','mmask','muffler'],t:[[2,{str:2,dex:2}],[3,{atkP:3,crit:4}]]}];
SETS.push({id:'xabyss',n:'เซ็ตอเวจี',it:['xh_abyss','xs_abyss'],t:[[2,{atkP:5,ls:3}]]},{id:'xconi',n:'เซ็ตไซเบอร์โอนิ',it:['xh_coni','xs_coni'],t:[[2,{atkP:4,crit:4}]]},{id:'xaseraph',n:'เซ็ตเซราฟ',it:['xh_aseraph','xs_aseraph'],t:[[2,{healP:10,matkP:4,res_stun:20}]]},{id:'xwaste',n:'เซ็ตแดนร้าง',it:['xh_waste','xs_waste'],t:[[2,{hpP:8,res_psn:20}]]},{id:'xvoid',n:'เซ็ตความว่าง',it:['xh_void','xs_void'],t:[[2,{matkP:6,cst:5}]]},{id:'xchrono',n:'เซ็ตโครนอส',it:['xh_chrono','xs_chrono'],t:[[2,{cst:6,mvs:5,expP:3}]]},{id:'xbone',n:'เซ็ตบีฮีมอธ',it:['xh_bone','xs_bone'],t:[[2,{atkP:5,szl:8}]]},{id:'xvalk',n:'เซ็ตวาลคิรี',it:['xh_valk','xs_valk'],t:[[2,{atkP:4,hit:10,crit:3}]]},{id:'xplague',n:'เซ็ตโรคระบาด',it:['xh_plague','xs_plague'],t:[[2,{kh:100,ks:20}]]},{id:'xshogun',n:'เซ็ตโชกุน',it:['xh_shogun','xs_shogun'],t:[[2,{atkP:6,crit:5}]]});
const SETOF={};for(const S of SETS)for(const id of S.it)SETOF[id]=S;
function setCnt(p,S){const ids=new Set(eqItems(p).map(x=>x.id));let n=S.it.filter(id=>ids.has(id)).length;if(S.id==='ice'&&ids.has('fplate')&&ids.has('srobe'))n--;return n}
const setTxt=o=>Object.entries(o).map(([k,v])=>{const N=(STK2.find(e=>e[0]===k)||[k,k])[1];return/ %$/.test(N)?`${N.replace(/ %$/,'')} +${v}%`:`${N} +${v}${/P$/.test(k)?'%':''}`}).join(', ');
function eqBonus(p){const b={};const add=(o,m)=>{for(const k of BK)if(o[k])b[k]=(b[k]||0)+(m&&m<1&&typeof o[k]==='number'?Math.round(o[k]*m):o[k])};for(const x of eqItems(p)){const I=IT[x.id];if(!I)continue;add(I);const cn={};for(const c of x.c||[])if(IT[c]){cn[c]=(cn[c]||0)+1;add(IT[c],CDIM[Math.min(3,cn[c]-1)])}}if(p.pet&&PETS[p.pet.d]){const k=petTier(p.pet);if(k)for(const[kk,v]of Object.entries(PETS[p.pet.d].b))b[kk]=(b[kk]||0)+Math.round(v*k)}if(p===me&&Array.isArray(p.cdx)&&p.cdx.length)for(const[mid,[o]]of Object.entries(ALBB))if(albDone(p,mid))for(const[kk,v]of Object.entries(o))b[kk]=(b[kk]||0)+v;if(Array.isArray(p.inv))for(const S of SETS){const n=setCnt(p,S);for(const[need,o]of S.t)if(n>=need)for(const[kk,v]of Object.entries(o))b[kk]=(b[kk]||0)+v}starBon(p,b);if(p.sq&&p.sq.c>SQN)for(const k of['str','agi','vit','int','dex','luk'])b[k]=(b[k]||0)+1;return b}
function addItem(id,q,extra){q=q||1;if(!IT[id])return null;if(IT[id].k==='card')cdAdd(id);if(stackable(id)){const x=me.inv.find(y=>y.id===id);if(x){x.q+=q;return x}}
 const x=Object.assign({u:uid(),id,q:stackable(id)?q:1},extra||{});me.inv.push(x);if(!stackable(id))for(let i=1;i<q;i++)me.inv.push({u:uid(),id,q:1});return x}
function delItem(x,q){x.q-=q;if(x.q<=0){me.inv.splice(me.inv.indexOf(x),1);for(const s of SLOTS)if(me.eq[s]===x.u)me.eq[s]=null;me._eb=null}}
function fixHp(){const D=der(me);me.hp=Math.min(me.hp,D.mhp);me.sp=Math.min(me.sp,D.msp)}
const WSDRAW=800,WSCD=3000,WSCB=3000;
let AUTORT=(()=>{try{return localStorage.getItem('lumina-autort')!=='0'}catch(e){return true}})();const RTCH=220,RTMEM=2000;
const meMoving=()=>dist(me.x,me.y,me.tx,me.ty)>6||keys.has('w')||keys.has('a')||keys.has('s')||keys.has('d')||keys.has('arrowup')||keys.has('arrowdown')||keys.has('arrowleft')||keys.has('arrowright');
function rtBusy(){return me.dead||me.cast||stunned(now())||me.wsD||me.vd||me.pick||me.npc||me.sweep||meMoving()||(!$('#dlg').hidden&&['shop','stor','trade','treq','jobc'].includes(dlgKind))}
function rtStart(m){me.at=m.id;me.pend='';me.lk=0;me.rt=m.id;me.rtX=me.x;me.rtY=me.y;me.rtD=Math.max(RTCH,dist(me.x,me.y,m.rx,m.ry)+120);if(isCaster())me.melee=1;if(me.sit)me.sit=false;num(me.x,me.y-62,'🛡 โต้กลับ!','#9ad8ff',.85)}
function rtHit(m){if(!m||!me||!AUTORT||me.dead)return;(me.hb||(me.hb={}))[m.id]=now();if(me.at&&!me.lk||rtBusy())return;rtStart(m)}
function rtUpd(){if(!me.rt)return;const t=now();
 if(!me.at){if(meMoving()||!AUTORT){me.rt=0;return}let best=null,bt=0;for(const id in me.hb){const q=mobs.get(+id||id);if(!q||q.hp<=0||t-me.hb[id]>RTMEM){delete me.hb[id];continue}if(me.hb[id]>bt&&dist(me.x,me.y,q.rx,q.ry)<Math.max(RTCH,me.rtD||0)){bt=me.hb[id];best=q}}if(best&&!rtBusy())rtStart(best);else me.rt=0;return}
 if(me.at!==me.rt){me.rt=0;return}const m=mobs.get(me.at);if(m&&dist(me.rtX,me.rtY,m.rx,m.ry)>(me.rtD||RTCH)){me.at=0;me.rt=0;me.melee=0;me.pend='';me.tx=me.x;me.ty=me.y}}
function wsGet(k){const S=me&&me.ws&&me.ws[k];if(!S)return null;const w=S.w&&me.inv.find(q=>q.u===S.w),sh=S.s&&me.inv.find(q=>q.u===S.s);return{w,s:sh,k}}
function wsCur(){if(!me||!me.ws)return null;for(const k of['a','b']){const S=me.ws[k];if(S&&S.w===(me.eq.weapon||null)&&(S.s||null)===(me.eq.shield||null))return k}return null}
function wsNext(){const c=wsCur();return c==='a'?'b':c==='b'?'a':(me.ws&&me.ws.a?'a':'b')}
function wsReady(){if(!me||!me.ws)return false;const A=wsGet('a'),B=wsGet('b');return!!(A&&B&&(A.w||A.s)&&(B.w||B.s))}
const wsNm=x=>(x.r?'+'+x.r+' ':'')+((IT[x.id]&&IT[x.id].n)||'');
function wsSave(k){if(!me||!['a','b'].includes(k))return;me.ws=me.ws||{};me.ws[k]={w:me.eq.weapon||null,s:me.eq.shield||null};save();toast(`บันทึกเป็นชุด ${k.toUpperCase()} แล้ว`)}
const inCombat=()=>{const t=now();return t-Math.max(me.atkA||0,me.huT||0)<WSCB};
function wsApply(k){const S=wsGet(k);if(!S)return false;const W=S.w&&IT[S.w.id],H=S.s&&IT[S.s.id];
 if(W&&!canJob(W,me.c)){toast(`${inm(S.w)} อาชีพนี้ใส่ไม่ได้`);return false}if(H&&!canJob(H,me.c)){toast(`${inm(S.s)} อาชีพนี้ใส่ไม่ได้`);return false}
 if(me.ws[k].w&&!S.w||me.ws[k].s&&!S.s){toast(`ของในชุด ${k.toUpperCase()} ไม่อยู่ในกระเป๋าแล้ว`);return false}
 me.eq.weapon=S.w?S.w.u:null;me.eq.shield=S.s&&!(W&&W.two)?S.s.u:null;me._eb=null;fixHp();renderBar();save();sfx('equip');me.wsT=now();
 logAdd(`<span class="j">⇄ สลับเป็นชุด ${k.toUpperCase()}${S.w?' · '+esc(wsNm(S.w)):''}</span>`);wsUI();return true}
function wsSwap(){if(!me||me.dead||!wsReady())return;const t=now();if(me.wsD)return;if(me.cast){toast('กำลังร่ายเวท สลับอาวุธไม่ได้');return}
 if(me.wsT&&t-me.wsT<WSCD){toast(`รออีก ${Math.ceil((WSCD-(t-me.wsT))/1000)} วิ`);return}const k=wsNext();
 if(inCombat()){me.wsD={t0:t,k};sfx('click');wsUI()}else wsApply(k)}
function wsTick(t){if(!me)return;if(me.wsD){if(me.dead||me.cast){me.wsD=null;wsUI();return}if(t-me.wsD.t0>=WSDRAW){const k=me.wsD.k;me.wsD=null;wsApply(k)}}}
function wsBetter(){if(!me||!me.at||!wsReady()||isSpellC(me.c))return null;const m=mobs.get(me.at),T=m&&MT[m.t];if(!T)return null;const k2=wsNext(),S=wsGet(k2);if(!S||!S.w)return null;const W=IT[S.w.id];if(!W||!canJob(W,me.c))return null;
 const D=der(me),cw=wep(me),eb=Object.assign({},D.eb),sub=cw?bonusOf(cw):{},add=bonusOf(S.w);for(const q in sub)if(/^(r_|el|sz)/.test(q))eb[q]=(eb[q]||0)-sub[q];for(const q in add)if(/^(r_|el|sz)/.test(q))eb[q]=(eb[q]||0)+add[q];
 const el=W.el||(S.w.c||[]).map(c=>IT[c]&&IT[c].el).find(Boolean)||'n',k=wpK(T,el,W.wt,eb),k0=tgInfo(T).k;return k>=k0*1.25&&k>1.04?{k,k2,n:wsNm(S.w)}:null}
let wsLast='';
function wsUI(){let b=document.getElementById('wsB');if(!me||!wsReady()||me.gm&&0){if(b)b.hidden=true;return}
 if(!b){b=document.createElement('button');b.id='wsB';b.type='button';b.setAttribute('aria-label','สลับชุดอาวุธ');b.addEventListener('pointerdown',e=>{e.preventDefault();e.stopPropagation();wsSwap()});document.body.appendChild(b)}
 const t=now(),k2=me.wsD?me.wsD.k:wsNext(),S=wsGet(k2),cd=me.wsT&&t-me.wsT<WSCD?Math.ceil((WSCD-(t-me.wsT))/1000):0,bt=!me.wsD&&!cd&&wsBetter(),dr=me.wsD?Math.min(1,(t-me.wsD.t0)/WSDRAW):0,cb=inCombat();
 const key=[k2,S&&S.w&&S.w.u,cd,bt&&bt.k.toFixed(2),me.wsD?Math.round(dr*20):-1,cb,$('#dlg').hidden].join('|');if(key===wsLast)return;wsLast=key;
 b.hidden=!$('#dlg').hidden;b.classList.toggle('glow',!!bt);b.classList.toggle('cd',!!cd);
 setH(b,`<span class="sw">${k2.toUpperCase()}</span>${S&&S.w?`<img src="${iconURL(S.w.id)}" alt="">`:S&&S.s?`<img src="${iconURL(S.s.id)}" alt="">`:''}<span class="ar">⇄</span>${me.wsD?`<svg class="ring" viewBox="0 0 70 70"><circle cx="35" cy="35" r="31" fill="none" stroke="rgba(255,255,255,.18)" stroke-width="5"/><circle cx="35" cy="35" r="31" fill="none" stroke="#ffb84a" stroke-width="5" stroke-linecap="round" stroke-dasharray="194.8" stroke-dashoffset="${(194.8*(1-dr)).toFixed(1)}"/></svg>`:''}${cd?`<b class="cdn">${cd}</b>`:''}`);
 let tg=document.getElementById('wsTag');if(bt&&b.hidden===false){if(!tg){tg=document.createElement('div');tg.id='wsTag';document.body.appendChild(tg)}tg.hidden=false;tg.textContent=`ชุด ${bt.k2.toUpperCase()}: ${bt.n} ▲×${Math.round(bt.k*100)/100}`}else if(tg)tg.hidden=true;
 let cbx=document.getElementById('wsCb');if(me.wsD){if(!cbx){cbx=document.createElement('div');cbx.id='wsCb';document.body.appendChild(cbx)}cbx.hidden=false;cbx.textContent=`🗡 ชักอาวุธ… ${(dr*WSDRAW/1000).toFixed(1)} / ${WSDRAW/1000} วิ`}else if(cbx)cbx.hidden=true}
function wsSec(){const card=k=>{const S=me.ws&&me.ws[k],G=wsGet(k),on=wsCur()===k,W=G&&G.w&&IT[G.w.id],miss=S&&(S.w&&!G.w||S.s&&!G.s);
 const row=(x,ph)=>x?`<div class="r"><img src="${iconURL(x.id)}" alt=""><span>${esc(inm(x))}</span></div>`:`<div class="r"><i class="em"></i><span>${ph}</span></div>`;
 return`<div class="c ${on?'on':''}"><b>ชุด ${k.toUpperCase()}${on?' · ใส่อยู่':''}</b>${S?row(G&&G.w,miss&&S.w?'⚠️ ไม่อยู่ในกระเป๋า':'— ไม่มีอาวุธ')+row(G&&G.s,W&&W.two?'— (อาวุธสองมือ)':miss&&S.s?'⚠️ ไม่อยู่ในกระเป๋า':'— ไม่มีโล่'):'<div class="r"><span class="nt">ยังไม่ได้บันทึก</span></div>'}<button data-wssave="${k}" ${on?'disabled':''}>${on?'✓ ใช้อยู่':'💾 บันทึกชุดที่ใส่อยู่'}</button></div>`};
 return`<div class="wse"><h5>⇄ ชุดสลับเร็ว <small>(ปุ่มข้างแถบลัด)</small></h5><div class="g2">${card('a')}${card('b')}</div><div class="nt">• ไม่ได้ต่อสู้: สลับทันที · กำลังต่อสู้: ชักอาวุธ ${WSDRAW/1000} วิ<br>• สลับแล้วต้องรอ ${WSCD/1000} วิ · ร่ายเวทอยู่สลับไม่ได้</div></div>`}
function equip(x){const I=IT[x.id];if(!I||I.k!=='eq')return false;if(!canJob(I,me.c)){toast('อาชีพนี้ใส่ไม่ได้');return false}if(I.lv&&me.lv<I.lv){toast(`ต้อง Base Lv ${I.lv} ขึ้นไป`);return false}
 let sl=I.sl;if(sl==='acc')sl=!me.eq.acc1?'acc1':!me.eq.acc2?'acc2':'acc1';
 if(sl==='shield'){const w=wep(me);if(w&&IT[w.id].two){toast('ถือธนูสองมืออยู่ ใส่โล่ไม่ได้');return false}}
 if(I.two)me.eq.shield=null;me.eq[sl]=x.u;sfx('equip');me._eb=null;fixHp();renderBar();save();return true}
function unequip(sl){sfx('equip');me.eq[sl]=null;me._eb=null;fixHp();renderBar();save()}
function insertCard(cu,eu){const c=invFind(cu),e=invFind(eu);if(!c||!e)return;const I=IT[e.id],C=IT[c.id];if(I.k!=='eq'||I.sl!==C.for||(e.c||[]).length>=csOf(e))return;
 e.c=[...(e.c||[]),c.id];delItem(c,1);me._eb=null;fixHp();toast(`เสียบ${C.n}แล้ว!`);save(true)}
function itemDesc(x){const I=IT[x.id],a=[];if(I.d)a.push(I.d);
 if(I.k==='eq'){if(I.atk)a.push(`ATK ${I.atk}${x.r?` (+${x.r*7})`:''}`);if(I.def)a.push(`DEF ${I.def}${x.r&&I.sl!=='weapon'?` (+${x.r})`:''}`);if(I.mdef)a.push(`MDEF ${I.mdef}`);for(const r in RCN)if(I['r_'+r])a.push(`vs ${RCN[r]} +${I['r_'+r]}%`);if(I.matkP)a.push(`MATK +${I.matkP}%`);if(I.crit)a.push(`CRIT +${I.crit}`);if(I.flee)a.push(`FLEE +${I.flee}`);
  for(const k of['str','agi','vit','int','dex','luk'])if(I[k])a.push(`${k.toUpperCase()} +${I[k]}`);if(I.sp)a.push(`MaxSP +${I.sp}`);if(I.el)a.push(EL[I.el]);if(I.wt)a.push(WTN[I.wt]);if(I.two)a.push('สองมือ');
  if(csOf(x))a.push(`ช่องการ์ด ${(x.c||[]).length}/${csOf(x)}`);if(x.c&&x.c.length)a.push('การ์ด: '+x.c.map(c=>IT[c]?IT[c].n:'?').join(', '));a.push(I.jobs?I.jobs.split(' ').map(j=>CLS[j].n).join('/'):'ทุกอาชีพ');if(I.lv)a.push(`Lv ${I.lv}+`)}
 a.push(`หนัก ${I.w}`);return a.join(' · ')}
/* ---------- Job Bonus: free stats earned with job levels (kept when advancing to the next job) ---------- */
const JB={sw:'str vit dex str agi vit str dex luk str',mg:'int dex int agi int dex int luk int dex',ar:'dex agi dex luk dex str dex agi dex int',ac:'int vit luk int dex vit int luk agi int',
 kn:'str vit dex str agi vit str luk vit str dex agi',wz:'int dex int agi int vit int dex int luk int dex',ht:'dex agi dex luk dex agi int dex str dex agi luk',pr:'int vit dex int luk vit int agi dex int vit luk',
 rk:'str vit dex str agi vit str dex luk str vit agi str dex vit',wl:'int dex int agi int vit int dex int luk int dex vit int agi',rg:'dex agi dex luk dex agi str dex int dex agi luk dex vit agi',ab:'int vit dex int luk vit int agi dex int vit luk int dex vit',
 th:'agi dex luk agi str dex agi luk agi dex',as:'agi str dex agi luk agi str dex agi luk agi str',ro:'dex agi str dex luk agi dex int agi str dex luk',
 gx:'agi str dex agi luk str agi dex agi str luk agi dex str vit',sc:'dex agi str dex luk agi dex int str agi luk dex vit agi str'};
Object.assign(JB,{mc:'str dex vit luk str int dex str vit agi',bs:'str dex vit str luk dex str vit dex agi str luk',mt:'str vit dex str int vit str dex luk str vit agi str dex vit'});
for(const k in JB)JB[k]=JB[k].split(' ');
const jbStep=c=>isThird(c)?3:isSecond(c)?4:5;
function jobBonus(p){const key=p.c+':'+p.jlv;if(p._jbk===key)return p._jb;const b={str:0,agi:0,vit:0,int:0,dex:0,luk:0},add=(c,n)=>{const L2=JB[c]||[];for(let i=0;i<Math.min(n,L2.length);i++)b[L2[i]]++};
 const C=CLS[p.c];if(C&&p.c!=='nv'){if(isThird(p.c)){add(baseOf(p.c),99);add(C.prev,99)}else if(isSecond(p.c))add(baseOf(p.c),99);add(p.c,Math.floor((p.jlv|0)/jbStep(p.c)))}
 p._jbk=key;p._jb=b;return b}
const nextJb=p=>{if(p.c==='nv')return null;const st=jbStep(p.c),L2=JB[p.c]||[],n=Math.floor(p.jlv/st);return n<L2.length?{lv:(n+1)*st,s:L2[n]}:null};
function eff(p,eb){const s={...p.st},jb=jobBonus(p),ic=act(p,'ic'),bl=act(p,'bless');eb=eb||{};for(const k of['str','agi','vit','int','dex','luk'])s[k]+=(eb[k]||0)+jb[k];s.dex+=L(p,'owl')+ic+bl;s.agi+=ic+act(p,'agi');s.str+=bl;s.int+=bl;return s}
const statAtk=(s,bow)=>bow?(s.dex/10|0)**2+(s.str/5|0)+(s.luk/5|0):(s.str/10|0)**2+(s.dex/5|0)+(s.luk/5|0);
/* v0.9.49 base-stat 99 bonuses (base points only, gear/buffs don't count) */
const S99=[['str','💪','ATK +5% · ตีปกติ 10% ทุบเกราะ (มอนรับดาเมจ +20% จากทุกคน 5 วิ)'],['agi','🍃','FLEE +10 · เดินเร็วขึ้น 5%'],['vit','🛡️','MaxHP +5% · ต้านมึนและพิษ +20%'],['int','🔮','MATK +5% · SP ฟื้นเร็วขึ้น 20%'],['dex','🎯','HIT +20 · ร่ายเร็วขึ้นอีก 10%'],['luk','🍀','CRIT +5 · คริติคอลแรงขึ้น (x1.4 → x1.5)']];
const x99=p=>{const t=p&&p.st||{};return{str:t.str>=99,agi:t.agi>=99,vit:t.vit>=99,int:t.int>=99,dex:t.dex>=99,luk:t.luk>=99}};
function st99Info(){const X=x99(me);return`<b>⭐ โบนัสขีดสุด (ค่าพื้นฐาน 99):</b><br>${S99.map(([k,ic,d])=>`<span style="${X[k]?'color:#b07800;font-weight:700':'opacity:.6'}">${X[k]?'⭐':'☆'} ${k.toUpperCase()} ${ic} ${d}</span>`).join('<br>')}`}
function der(p){const X9=x99(p),eb=p._eb||(p._eb=eqBonus(p)),s=eff(p,eb),c=CLS[p.c]||CLS.nv,lv=p.lv,W=wep(p),WI=W&&IT[W.id],wt=WI?WI.wt:'none',bow=wt==='bow';
 const dm=(wt==='sword'&&act(p,'thq')?.7:1)*(act(p,'adrn')?.7:1),draw=(1400-s.agi*14-s.dex*4)*dm,xf=draw<250?Math.min(s.agi,Math.floor((250-draw)/(14*dm))):0;
 const watk=WI?WI.atk+(W.r|0)*7:0,adef=eqItems(p).reduce((a,x)=>a+(IT[x.id].sl!=='weapon'?(x.r|0):0),0);
 const cel=W&&(W.c||[]).map(c=>IT[c]&&IT[c].el).find(Boolean);
 return{s,eb,wt,el:WI&&WI.el||cel||'n',mhp:Math.floor(((35+lv*14)*c.hp*(1+s.vit*.02)+s.vit*3+(eb.hp||0))*(1+((eb.hpP||0)+L(p,'kmast')*2+L(p,'rkm')*2+L(p,'mcm')*2+L(p,'lum')*2+(X9.vit?5:0))/100)),msp:Math.floor((10+lv*3)*c.sp*(1+s.int*.02)+s.int*2+(eb.sp||0)),
 atk:Math.floor(((bow?s.dex*2+(s.str/4|0):s.str*2+(s.dex/4|0))+statAtk(s,bow)+lv+watk+(eb.atk||0)+L(p,'swm')*4+L(p,'db')*3+L(p,'bbane')*4+L(p,'rkm')*6+L(p,'rgm')*5+(wt==='katar'?L(p,'ktm')*3:0)+L(p,'gxm')*5+L(p,'wpr')*3+L(p,'mcm')*6+L(p,'rpd')*4+act(p,'impo'))*(1+((eb.atkP||0)+act(p,'pwt')+(X9.str?5:0))/100)),matk:Math.floor((s.int*3+(s.int*s.int/10|0)+lv)*(1+((eb.matkP||0)+L(p,'wlm')*3+L(p,'abm')*3+(X9.int?5:0))/100)),
 delay:Math.max(250,draw),xf,hit:lv+s.dex+(s.luk/3|0)+(X9.dex?20:0)+L(p,'vul')+L(p,'wpr')*2+L(p,'rgm')*2+(eb.hit||0),flee:lv+s.agi+(s.luk/5|0)+(X9.agi?10:0)+(eb.flee||0)+L(p,'idg')*3+xf,pdg:1+s.luk/10,mdef:s.int+(s.vit/2|0)+(eb.mdef||0),crit:(1+s.luk*.3+(eb.crit||0)+L(p,'gxm')+(X9.luk?5:0))*(wt==='katar'?2:1),
 def:(s.vit*.6|0)+(eb.def||0)+adef+L(p,'dp')+L(p,'abm')*2+L(p,'tpm')*2+L(p,'lum')*3+act(p,'ang')+act(p,'end'),rng:bow?300+L(p,'vul')*15:c.rng,maxw:2000+s.str*30+L(p,'enw')*200,x9:X9}}

