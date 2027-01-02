/* ===== v0.9.975 first ten minutes (wishlist 31, owner "ทำเลย" on newbie_v1.png)
   quiet mode (body.nq) = the five beginner tasks are still open and level < 15: one task card, six menu buttons, no calendar / mail / boss timer / party chip / log.
   gsPick() finds the ONE thing to tap next; a green ring + a short tip sit on it. Low HP under Lv 15 comes first: ring on the potion.
   Damage is not changed (owner: no lighter hits). While monsters are hitting, the "open the menu" tasks wait. */
const nqOn=()=>!!(me&&me.tut>0&&me.tut<=5&&me.lv<15);
const NQM=['inv','skill','stat','sound','leave','mod','gm'];
const gsHurt=t=>me.huT&&t-me.huT<4000;
const gsReady=()=>me.c==='nv'&&me.jlv>=10&&L(me,'basic')>=9;
function gsMob(){let b=null,bd=1e9;for(const m of mobs.values()){const T=MT[m.t];if(T.boss||T.mini||m.ah||m.ex||T.un)continue;const d=dist(me.x,me.y,m.rx,m.ry)+(T.ag&&T.lv>me.lv?900:0)+Math.max(0,T.lv-me.lv-2)*180;if(d<bd){bd=d;b=m}}return b}
/* card text: [title, hint, done, of] */
function gsText(){const s=me.tut,n=me.tutN|0,hot=now();
 if(s===1)return['ตีมอนให้ได้ 3 ตัว','เดินตามลูกศรเขียว แล้วแตะที่ตัวมัน',n,3];
 if(s===2)return['เก็บของที่ตกบนพื้น','แตะที่ของ หรือแตะปุ่ม 🎒 แถวล่าง',0,1];
 if((s===3||s===4)&&gsHurt(hot)&&$('#dlg').hidden)return['มีมอนตีอยู่!','จัดการมันก่อน หรือเดินเข้าเมือง ในเมืองปลอดภัย',0,1];
 if(s===3)return['ทำให้ตัวเองแข็งแรงขึ้น','แตะ ☰ แล้วแตะ สเตตัส',0,1];
 if(s===4)return['เรียนทักษะพื้นฐาน','แตะ ☰ แล้วแตะ สกิล',0,1];
 if(gsReady())return['เลือกอาชีพได้แล้ว!','เดินตามลูกศรไปหาครูฝึกอาชีพในเมือง',1,1];
 return['ตีมอนต่อ เพื่อเลือกอาชีพ',`เลเวลอาชีพ ${me.jlv}/10 · ทักษะพื้นฐาน ${L(me,'basic')}/9`,me.jlv+L(me,'basic'),19]}
function gsCard(){const S=me.tut,[a,b,n,m]=gsText();return`<span class="qt tut gs"><i>ก้าวแรก ${S}/5</i>${slots.some((s,i)=>i!==me.slot&&valid(s)&&s.lv>=20)?'<u data-gsk="1">ข้าม</u>':''}<b>${esc(a)}${m===3?` (${n}/3)`:''}</b><em>${esc(b)}</em><s>${[1,2,3,4,5].map(i=>`<q style="--p:${i<S?100:i===S?Math.round(n/m*100):0}%"></q>`).join('')}</s></span>`}
const gsEl=q=>{const e=document.querySelector(q);return e&&!e.disabled&&e.getBoundingClientRect().height>4?e:null};
const gsX=()=>[...document.querySelectorAll('#dlg .dbx,#dlg [data-mex],#dlg .kx,#dlg .mhx,#dX')].find(e=>e.getBoundingClientRect().height>4)||null;
function gsPick(){if(!me||me.dead||!MAP)return null;const t=now(),dl=!$('#dlg').hidden,mn=!!gsEl('#menupop');
 if(me.lv<15&&!me.lfk&&me.hp>0&&me.hp<der(me).mhp*.4){const p=['red','orange'].map(id=>gsEl(`#slotrow [data-it="${id}"]:not(.zero)`)).find(Boolean);
  if(p&&!inTown(me.x,me.y))return dl||mn?[dl?gsX():gsEl('#iMenu'),'เลือดใกล้หมด! ปิดหน้าต่างนี้ก่อน',1]:[p,'เลือดใกล้หมด! แตะขวดยานี้',1]}
 if(!nqOn())return null;const s=me.tut;
 if(s===2&&!dl&&!mn){let near=0;for(const i of gi)if(dist(i.x,i.y,me.x,me.y)<260){near=1;break}return near?[gsEl('#slotrow [data-ba="pick"]'),'แตะเพื่อเก็บของใกล้ตัว']:null}
 const want=s===3&&me.free>0?'stat':s===4&&me.skp>0||s===5&&me.skp>0&&me.c==='nv'&&L(me,'basic')<9?'skill':'';
 if(dl){if(dlgKind==='stat'&&s===3){if(stSpent())return[gsEl('[data-stok]'),'แตะ ยืนยัน'];return[gsEl('[data-stp="str"]'),'แตะ + ที่ STR ตีแรงขึ้น']}
  if(want==='skill'&&gsEl('[data-up="basic"]'))return[gsEl('[data-up="basic"]'),'แตะ + ที่ ทักษะพื้นฐาน'];
  if(dlgKind==='stat'&&s===4||dlgKind==='skill'&&s===5&&!want)return[gsX(),'เสร็จแล้ว ปิดได้เลย'];return null}
 if(!want||gsHurt(t))return null;
 if(mn)return[gsEl(`#menupop [data-act="${want}"]`),want==='stat'?'แตะ สเตตัส เพื่อให้ตีแรงขึ้น':'แตะ สกิล เพื่อเรียนทักษะ'];
 return[gsEl('#iMenu'),want==='stat'?'แตะตรงนี้ เพื่อให้ตัวเองเก่งขึ้น':'มีแต้มสกิล แตะตรงนี้']}
let GSR=null;
function gsTick(){const q=nqOn();if(document.body.classList.contains('nq')!==q){document.body.classList.toggle('nq',q);mlkKey=''}
 let P=null;try{P=gsPick()}catch(e){}if(P&&!P[0])P=null;
 if(!GSR){if(!P)return;GSR=[document.createElement('div'),document.createElement('div')];GSR[0].id='gsR';GSR[1].id='gsT';document.body.append(...GSR)}
 GSR[0].hidden=GSR[1].hidden=!P;if(!P)return;
 const r=P[0].getBoundingClientRect();GSR[0].style.cssText=`left:${Math.round(r.left-5)}px;top:${Math.round(r.top-5)}px;width:${Math.round(r.width+10)}px;height:${Math.round(r.height+10)}px`;GSR[0].className=GSR[1].className=P[2]?'hot':'';
 if(GSR[1].textContent!==P[1])GSR[1].textContent=P[1];const w=GSR[1].offsetWidth,h=GSR[1].offsetHeight,x=Math.max(8,Math.min(innerWidth-w-8,r.left+r.width/2-w/2)),up=r.top>innerHeight*.45;let y=up?r.top-h-14:r.bottom+14;/* near the top: under the card or under the open menu, not over their text */if(!up&&$('#dlg').hidden)for(const q of['#buffs','#menupop']){const e=gsEl(q);if(e)y=Math.max(y,e.getBoundingClientRect().bottom+10)}
 GSR[1].style.left=Math.round(x)+'px';GSR[1].style.top=Math.round(y)+'px'}
setInterval(gsTick,150);
document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('[data-gsk]');if(!b||!me)return;e.stopPropagation();if(b.dataset.a){me.tut=0;save(true);toast('ข้ามบทเรียนมือใหม่แล้ว');hudT=0}else{b.dataset.a=1;b.textContent='แตะอีกครั้งเพื่อข้าม'}},true);
