/* ===== v0.99606 every mini boss has two moves: A from the start, B once it is below half of its HP. Warnings, shapes and stagger come from 25_boss_framework.
   T.mk = whose moves, T.mv = damage of a move before MDEF (made for a player of that level: field to desert about 15-20% of the HP, the others 25-30%), MNW = how long the warning lasts.
   The host picks (mAI); helpers carry T.mmn, live 30 s at most and give nothing. One mini boss hits a player once in 0.45 s, so crossing lines do not add up. ===== */
Object.assign(BZK,{spore:{s:'c',m:1.5,c:'150,215,90'},doom:{s:'c',m:1.5,c:'170,90,220'},sand:{s:'c',m:.6,c:'220,180,110',c2:'128,62,16',slow:1}});BZK.pillar.c2='34,70,190';/* c2: seen on pale ground */
const MNK={field:['wolf',117,517],forest:['bear',155,708],desert:['worm',184,855],dungeon:['gen',285,908],mushwood:['shroom',407,1319],icecastle:['iwolf',425,1386],cathedral:['bishop',746,2483],canyon:['arma',887,2970],volcano:['salam',989,3323],abyss:['mer',1346,4566],starfall:['hunt',2353,8160],mfactory:['drone',2603,9062]};
for(const k in MNK)if(MINI[k])Object.assign(MT[MINI[k].t],{mk:MNK[k][0],mv:MNK[k][1],mh:MNK[k][2]});
/* half of it follows the HP of the one who is hit (mh = HP of a usual player there), so a mage is not down at once and a knight feels it too */
const mnDmg=(T,D)=>T.mv*cl(.5+.5*D.mhp/T.mh,.6,1.5);
const MNW=T=>T.lv<=30?1600:1300,MNL=30000;
const mnClone=(src,o)=>{const i=MT.length;MT.push(Object.assign({},src,{minion:1,bmin:1,mmn:1,mini:0,boss:0,raid:0,bk:undefined,mk:undefined,dr:[],mvp:null,exp:0,jx:0},o));return i},mnBy=(n,d)=>MT.find(T=>T&&T.n===n)||MT[d];
const MNWOLF=mnClone(mnBy('หมาป่าเพลิง',3),{hp:260,atk:26}),MNSHR=mnClone(mnBy('เห็ดพิษ',1),{n:'เห็ดระเบิด',lv:45,hp:960,atk:1,sp:0,ag:0,still:1}),MNSOU=mnClone(MT[BWRA],{n:'วิญญาณเลี้ยงชีพ',lv:60,hp:1840,atk:1,sp:0,ag:0,still:1,mg:undefined});
const MNTX={wolf:'หอนเรียกฝูง!',bear:'คำรามก้อง! ยืนชิดตัวจึงรอด',worm:'ทรายดูด! หลบหลุมทราย',gen:'โล่กระดูก! รอให้หมดแล้วค่อยตี',shroom:'เห็ดระเบิด! รีบทำลาย',iwolf:'แนวน้ำแข็ง 3 เส้น!',bishop:'วิญญาณเลี้ยงชีพ! ทำลายก่อนมันดูดเลือด',arma:'กลิ้งเด้ง 2 รอบ!',salam:'พื้นลุกไหม้! อย่ายืนแช่',mer:'น้ำวน! เดินออกจากกลาง',hunt:'ฝนดาวตก!',drone:'ล็อกเป้า! ขยับหนี'};
function mnSpawn(m,t,n,R0){const L=[];for(let i=0;i<n;i++){const a=i/n*6.283+R()*.8,c=spawnMob(t,cl(m.x+Math.cos(a)*R0,60,WS-60),cl(m.y+Math.sin(a)*R0*.5,60,WS-60),-2);c.mo=m.id;c.mx=now()+MNL;L.push(c.id)}return L}
const mnMine=m=>{let n=0;for(const c of mobs.values())if(c.mo===m.id)n++;return n};
/* helpers go with their master, or after 30 s (also when another host took over) */
function mnTick(t){for(const[id,c]of mobs){if(!MT[c.t].mmn)continue;if(!c.mx)c.mx=t+MNL;const o=c.mo?mobs.get(c.mo):1;if(t>c.mx||!o||(o!==1&&!o.tg&&o.hp>=mxh(o))){mobs.delete(id);deadPos.delete(id)}}}
function mnQ(m,t){if(m.bq)for(let i=m.bq.length-1;i>=0;i--)if(t>=m.bq[i].at){const q=m.bq.splice(i,1)[0];try{q.fn()}catch(e){}}}
function mAI(m,T,t,pl){mnQ(m,t);if(!m.tg){if(m.hp>=mxh(m)&&m.mc)m.mc=null;return}
 if(!m.mc)m.mc={a:t+3000,b:0,h:0};if(m.frz>t||m.rt>t)return;const lo=m.hp<mxh(m)*.5,c=m.mc,W=MNW(T);
 if(lo&&!c.h){c.h=1;c.b=t+1500;bossEvent('ph',m.x,m.y,2,0,m.t,0,0,m.id)}
 const S=BST.get(m.id);if(m.chg||S&&S.stag>t)return;const near=pl.filter(a=>dist(a.x,a.y,m.x,m.y)<520&&!a.hid);if(!near.length)return;
 const pick=()=>near[R()*near.length|0],v=near.find(a=>a.p===m.tg)||pick(),k=T.mk,ev=(kd,x,y,r,d,a,L)=>bossEvent(kd,cl(x,40,WS-40),cl(y,40,WS-40),r,d,m.t,a,L,m.id),a=bAng(m,v),far=Math.hypot(v.x-m.x,(v.y-m.y)/.42),run=(kd,r,w,a,L,sp,st)=>{ev(kd,m.x,m.y,r,w,a,L);bCharge(m,now()+w,a,L,sp,st)};
 if(lo&&t>c.b){c.b=t+13000;c.a=Math.max(c.a,t+W+1500);
  if(k==='wolf'){c.b=t+20000;if(!mnMine(m))mnSpawn(m,MNWOLF,2,90).forEach(id=>{mobs.get(id).tg=m.tg})}
  else if(k==='bear')ev('quake',m.x,m.y,75,W,0,230);
  else if(k==='worm')for(let i=0;i<3;i++){const w=pick();ev('sand',w.x+(i?(R()-.5)*260:0),w.y+(i?(R()-.5)*110:0),75,W+i*150,0,0)}
  else if(k==='gen')ev('arm',m.x,m.y,1,5000,0,0);
  else if(k==='shroom'){c.b=t+18000;if(!mnMine(m)){const L=mnSpawn(m,MNSHR,3,130);bLater(m,7000,()=>{for(const id of L){const q=mobs.get(id);if(q)ev('spore',q.x,q.y,95,1000,0,0)}});bLater(m,8000,()=>{for(const id of L)mobs.delete(id)})}}
  else if(k==='iwolf')for(const o of[-.5,0,.5])ev('pillar',m.x,m.y,32,W,a+o,430);
  else if(k==='bishop'){c.b=t+20000;if(!mnMine(m)){const L=mnSpawn(m,MNSOU,3,130);bLater(m,8000,()=>{const n=L.filter(id=>mobs.has(id)).length;for(const id of L)mobs.delete(id);if(n&&mobs.has(m.id)){m.hp=Math.min(mxh(m),m.hp+Math.round(mxh(m)*.03*n));ev('drain',m.x,m.y,20,0,0,0)}})}}
  else if(k==='arma'){run('roll',48,W,a,Math.min(420,far)+80,950,0);bLater(m,W+900,()=>{m.chg=null;const w=pick();run('roll',48,1000,bAng(m,w),Math.min(420,Math.hypot(w.x-m.x,(w.y-m.y)/.42))+80,950,2200)})}
  else if(k==='salam')for(let i=0;i<3;i++){const w=pick();ev('lava',w.x+(i?(R()-.5)*240:0),w.y+(i?(R()-.5)*100:0),68,W+i*150,0,0)}
  else if(k==='mer'){ev('pull',m.x,m.y,0,2600,0,0);ev('whirl',m.x,m.y,120,2600,0,0);c.a=t+5000}
  else if(k==='hunt')for(let i=0;i<5;i++){const w=pick();ev('meteor',w.x+(i?(R()-.5)*280:0),w.y+(i?(R()-.5)*120:0),72,W+i*170,0,0)}
  else if(k==='drone'){const o=near.filter(q=>q!==v),L=[v,o.length?o[R()*o.length|0]:null];if(L[1])for(const w of L)ev('meteor',w.x,w.y,80,W,0,0);else{ev('meteor',v.x,v.y,80,W,0,0);bLater(m,700,()=>{const w=pick();ev('meteor',w.x,w.y,80,W,0,0)})}}
  return}
 if(t>c.a){c.a=t+7000;
  if(k==='wolf')run('thrust',36,W,a,Math.min(300,far)+60,1000,900);
  else if(k==='bear')ev('stomp',m.x,m.y,115,W,0,0);
  else if(k==='worm'){c.a=t+10000;const w=pick();ev('dive',m.x,m.y,0,2900,0,0);ev('stomp',w.x,w.y,95,2400,0,0);m.chg={at:t+1e9,x:m.x,y:m.y,sp:0};bLater(m,2400,()=>{m.x=cl(w.x,60,WS-60);m.y=cl(w.y,60,WS-60);m.chg=null;bStag(m,900)})}
  else if(k==='gen')ev('sweep',m.x,m.y,55,W,a,175);
  else if(k==='shroom')ev('spore',m.x,m.y,140,W,0,0);
  else if(k==='iwolf')ev('pillar',m.x,m.y,34,W,a,430);
  else if(k==='bishop'){const w=pick();ev('doom',w.x,w.y,92,W,0,0)}
  else if(k==='arma')run('roll',48,W,a,Math.min(420,far)+80,950,2000);
  else if(k==='salam')ev('fcone',m.x,m.y,30,W,a,300);
  else if(k==='mer')ev('tidal',m.x,m.y,66,W,a,480);
  else if(k==='hunt')run('thrust',42,W,a,Math.min(420,far)+70,1200,1000);
  else if(k==='drone')ev('beam',m.x,m.y,36,W,a,540)}}
function mMove(m,T,t,gx,gy,sp){if(m.chg){if(t<m.chg.at)return[m.x,m.y,0];if(dist(m.x,m.y,m.chg.x,m.chg.y)<16||t>m.chg.at+1200){const st=m.chg.stag;m.chg=null;if(st)bStag(m,st);return[m.x,m.y,0]}return[m.chg.x,m.chg.y,m.chg.sp||950]}
 const S=BST.get(m.id);return S&&S.stag>t?[m.x,m.y,0]:[gx,gy,sp]}
