/* ===== v0.9.58: invisible floating joystick (touch / pen only; mouse keeps the old drag).
   Tap = same as before. Touch the ground and drag past 12 px = a joystick appears under the finger, the hero walks that way,
   lift the finger = stop. A second finger can still tap skill buttons; a monster tapped meanwhile becomes the target when the joystick is released. Setting: ☰ → ตั้งค่า (lumina-joy). ===== */
let JOYON=true;try{JOYON=localStorage.getItem('lumina-joy')!=='0'}catch(e){}
let JS=null;
const JOYR=document.createElement('div'),JOYN=document.createElement('div');
JOYR.id='joyR';JOYN.id='joyN';
JOYR.style.cssText='position:fixed;width:120px;height:120px;margin:-60px 0 0 -60px;border-radius:50%;border:3px solid rgba(255,255,255,.55);background:radial-gradient(rgba(255,255,255,.10),rgba(255,255,255,.03));box-shadow:0 0 0 2px rgba(0,0,0,.12);pointer-events:none;z-index:6;display:none';
JOYN.style.cssText='position:fixed;width:50px;height:50px;margin:-25px 0 0 -25px;border-radius:50%;background:radial-gradient(circle at 35% 35%,rgba(255,255,255,.85),rgba(220,230,255,.45));border:2px solid rgba(255,255,255,.8);box-shadow:0 3px 8px rgba(0,0,0,.25);pointer-events:none;z-index:7;display:none';
document.body.append(JOYR,JOYN);
function joyDown(e){if(!JOYON||!me||me.dead||(e.pointerType!=='touch'&&e.pointerType!=='pen'))return;if(JS&&JS.on)return;JS={id:e.pointerId,x:e.clientX,y:e.clientY,on:false,dx:0,dy:0};
 try{if(!localStorage.getItem('lumina-joytip')){localStorage.setItem('lumina-joytip','1');setTimeout(()=>toast('เคล็ดลับ: แตะพื้นแล้วลาก = เดินแบบอนาล็อก (ปิดได้ใน ☰ → ตั้งค่า)'),500)}}catch(_){}}
function joyMove(e){if(!JS||e.pointerId!==JS.id||!me)return false;const dx=e.clientX-JS.x,dy=e.clientY-JS.y,L=Math.hypot(dx,dy);
 if(!JS.on){if(L<(JS.hit?26:12))return false;/* v0.99628: a finger that slips a little on a monster still means the monster */JS.on=true;hold=false;JOYR.style.left=JS.x+'px';JOYR.style.top=JS.y+'px';JOYR.style.display=JOYN.style.display='block';
  if(me.cast){me.cast=null;toast('ยกเลิกการร่าย')}/* v0.99628: the target stays, only the attack waits (like walking with the keys) */if(me.at)me.lk=1;me.npc=null;me.pick=0;me.pend='';me.mvCmd=0;me.melee=0;me.sweep=0}
 if(L>0){JS.dx=dx/L;JS.dy=dy/L}const k=L>48?48/L:1;JOYN.style.left=(JS.x+dx*k)+'px';JOYN.style.top=(JS.y+dy*k)+'px';return true}
function joyUp(e){if(!JS||(e&&e.pointerId!==JS.id))return;if(JS.on&&me){me.tx=me.x;me.ty=me.y;if(JS.tg&&mobs.has(JS.tg)&&me.at===JS.tg)me.lk=0}JS=null;JOYR.style.display=JOYN.style.display='none'}
// a monster tapped with another finger while steering becomes the target once the joystick is released
function joyTick(){if(JS&&JS.on&&me&&!me.dead){if(me.at&&!me.lk){JS.tg=me.at;me.lk=1}me.tx=me.x+JS.dx*80;me.ty=me.y+JS.dy*80}}
