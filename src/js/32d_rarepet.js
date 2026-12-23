/* ===== v0.9.922 rare pets (owner 20 ธ.ค.).
   (1) rare colour forms: any catch has a 1% roll → pet.rc 'g' ทอง / 's' เงินจันทร์ / 'l' เรืองแสง; pet bonus ×1.5 (eqBonus), sparkles + glow, own ✨ slot in the pet book (pdex[d+'*']).
   (2) secret-place pets with their own MT entries (T.pk = pet key, art via NMOB): ผีเสื้อแสงจันทร์ mmoth — butterfly garden (forest) only at night (minute 15–20 of every 20,
       same clock as the field dusk); จิ้งจอกทรายตะวัน sfox — Sun Oasis (desert) only while Zahir's caravan is there (oasCvOn). Host keeps them alive (spTick in hostTick). ===== */
const PRC={g:{n:'ทอง',f:'sepia(1) saturate(3) hue-rotate(-12deg) brightness(1.15)',c:'255,214,90'},s:{n:'เงินจันทร์',f:'grayscale(1) brightness(1.35) contrast(1.1)',c:'220,230,255'},l:{n:'เรืองแสง',f:'hue-rotate(160deg) saturate(1.8) brightness(1.15)',c:'140,255,230'}};
const petRcOk=v=>PRC[v]?v:0;
function petRareRoll(){if(R()>=.01)return 0;const k=['g','s','l'][(R()*3)|0];setTimeout(()=>{addFx('txt',me.x,me.y-110,0,0,2400,{s:`✨ ร่างสีหายาก: ${PRC[k].n}!`,c:'#ffe08a'});addFx('ring',me.x,me.y,0,0,800,{r:80,c:'#ffe08a'});logAdd(`<span class="j">✨ จับได้ร่างสีหายาก (${PRC[k].n}) โบนัส ×1.5</span>`)},300);return k}
/* new mobs */
{const B=n=>MT.find(T=>T.d===n&&!T.mini&&!T.boss&&!T.minion)||{};
 MT.push(Object.assign({},B('smoth'),{n:'ผีเสื้อแสงจันทร์',lv:32,hp:2600,atk:110,exp:1500,jx:1200,ag:0,d:'mmoth',pk:'mmoth',el:'h',mg:null,hue:-60,dr:[['blue',0.12],['fpetal',0.05]]}));
 MT.push({n:'จิ้งจอกทรายตะวัน',lv:44,hp:4200,atk:170,exp:2600,jx:2100,sp:110,ag:0,d:'sfox',pk:'sfox',r:18,el:'e',sz:'s',rc:'brute',dr:[['orange',0.18],['blue',0.06]]})}
NMOB.mmoth=(t,ph,s)=>NMOB.smoth(t,ph,s);
function nSfox(t,ph,s){const run=ph*1.6,bob=Math.abs(Math.sin(run))*1.4;
 for(const[x,k]of[[-10,0],[8,Math.PI]])wLeg(x,Math.sin(run+k)*3.6,'#c98a3e',-12);
 g.save();g.translate(0,-bob);
 /* big fluffy tail */
 g.save();g.translate(-15,-17);g.rotate(-.35+Math.sin(t/260)*.18);g.beginPath();g.moveTo(2,2);g.bezierCurveTo(-6,4,-20,-2,-22,-12);g.bezierCurveTo(-16,-16,-6,-12,2,-5);g.closePath();cF('#f0a856',-22,-16,2,4);
 g.beginPath();g.moveTo(-15,-6);g.bezierCurveTo(-19,-8,-22,-11,-22,-12);g.bezierCurveTo(-18,-14,-15,-12,-13,-9);g.closePath();g.fillStyle='#fff6e6';g.fill();g.restore();
 g.beginPath();g.ellipse(0,-17,15,8.4,0,0,7);cF('#f0a856',-15,-25,15,-9);g.beginPath();g.ellipse(3,-12,9,3.2,0,0,7);g.fillStyle='#fff0dc';g.fill();
 for(const[x,k]of[[-5,0],[5,Math.PI]])wLeg(x,Math.sin(run+k+.6)*3.6,'#f0a856',-11);
 /* head + huge ears */
 g.save();g.translate(15,-23);g.rotate(Math.sin(t/700)*.06);
 for(const[x,a]of[[-5,-.35],[3,.2]]){g.save();g.translate(x,-5);g.rotate(a);g.beginPath();g.moveTo(-4,0);g.quadraticCurveTo(-3,-12,0,-15);g.quadraticCurveTo(3,-12,4,0);g.closePath();cF('#e8963e',-4,-15,4,0);g.beginPath();g.moveTo(-2,-1);g.quadraticCurveTo(-1.4,-9,0,-11);g.quadraticCurveTo(1.4,-9,2,-1);g.closePath();g.fillStyle='#ffd9b0';g.fill();g.restore()}
 g.beginPath();g.ellipse(0,0,8.6,7.4,0,0,7);cF('#f0a856',-8.6,-7.4,8.6,7.4);
 g.beginPath();g.moveTo(1,1.4);g.quadraticCurveTo(10,0,12,2.4);g.quadraticCurveTo(8,6,1,5.2);g.closePath();cF('#fff0dc',1,0,12,6);g.fillStyle='#2a1a12';el(11.6,2.2,1.3,1);
 g.fillStyle='#3a2414';el(4,-1,1.6,2);g.fillStyle='#fff';el(4.4,-1.8,.6,.6);g.fillStyle='rgba(255,140,120,.35)';el(5,2.6,2,1.1);
 g.restore();
 if(GFX>0){const q=((t/1800)%1);g.fillStyle=`rgba(255,236,170,${.7*(1-q)})`;el(-24+q*6,-4-q*10,1.4,1.4)}
 g.restore()}
NMOB.sfox=nSfox;
Object.assign(PETS,{mmoth:{c:12,pk:1,b:{matkP:7,int:3},flt:'hue-rotate(-60deg) saturate(1.3) brightness(1.35)'},sfox:{c:10,pk:1,b:{atkP:7,agi:3}}});delete PETS.mmoth.flt;/* own silver-blue art since 0.9.961 */
Object.assign(PSKD,{mmoth:'mana',sfox:'bite'});
/* host: keep the secret pets around only while their condition holds */
const RPST={};const spNight=()=>((Date.now()/6e4)%20)>=15;
function spKeep(pk,on,C,n,t){const ti=MT.findIndex(T=>T.pk===pk);if(ti<0)return;let c=0;for(const m of [...mobs.values()])if(m.t===ti){if(!on)mobs.delete(m.id);else c++}
 if(!on||!C||c>=n||t<(RPST[pk]||0))return;const a=R()*6.283,r=50+R()*(C.r*.55);spawnMob(ti,cl(C.x+Math.cos(a)*r,60,WS-60),cl(C.y+Math.sin(a)*r*.7,60,WS-60),-2);RPST[pk]=t+20000}
function spTick(t){if(!MAP)return;try{spKeep('mmoth',MAP.id==='forest'&&!!MAP.garden&&spNight(),MAP.garden,2,t);spKeep('sfox',MAP.id==='desert'&&!!MAP.oasis&&oasCvOn(),MAP.oasis,1,t)}catch(e){}}
/* sand fox digs up a little something while you walk */
const petSkTick0=petSkTick;
petSkTick=function(D){petSkTick0(D);const p=me&&me.pet;if(!p||p.d!=='sfox'||me.dead||!me.petMv)return;const t=now();if(!me.fdT){me.fdT=t+45000;return}if(t<me.fdT)return;me.fdT=t+45000;
 if(R()<.35){const id=R()<.7?'orange':'blue';addItem(id,1);const px=me.petX!=null?me.petX:me.x,py=me.petY!=null?me.petY:me.y;addFx('txt',px,py-30,0,0,1400,{s:`🦊 ขุดเจอ ${IT[id].n}!`,c:'#ffd27a'});me.petEmo={s:'!',t}}};
