"""Builds tools/v0913.js from tools/v0912.js (boss framework round 2: Skeleton King, Tower Knight, Snow Queen)."""
import os
D=os.path.dirname(os.path.abspath(__file__))
s=open(os.path.join(D,'v0912.js')).read()
def R(a,b):
    global s
    assert s.count(a)==1,(a[:80],s.count(a));s=s.replace(a,b)
# kinds
R("""sball:{s:'l',m:1.8,c:'140,205,255'},blizz:{s:'c',m:.8,c:'190,232,255',slow:1},roll:{s:'l',m:2.4,c:'110,180,255'}};""",
"""sball:{s:'l',m:1.8,c:'140,205,255'},blizz:{s:'c',m:.8,c:'190,232,255',slow:1},roll:{s:'l',m:2.4,c:'110,180,255'},
 sweep:{s:'k',m:2,c:'190,120,255'},bspike:{s:'l',m:1.7,c:'205,190,255'},thrust:{s:'l',m:2.3,c:'120,190,255'},rslash:{s:'r',m:2.1,c:'150,200,255'},
 pillar:{s:'l',m:1.8,c:'150,225,255',frz:1},wave:{s:'c',m:1.5,c:'170,225,255'},waver:{s:'r',m:1.5,c:'170,225,255'}};""")
# tags + clones
R("""MT[XBT].bk='snow';{const gi=MT.findIndex(x=>x.d==='golem'&&x.boss);if(gi>=0)MT[gi].bk='golem'}""",
"""MT[XBT].bk='snow';for(const[d,lv,k]of[['golem',25,'golem'],['sking',42,'skel'],['fknight',60,'knight'],['squeen',65,'queen']]){const gi=MT.findIndex(x=>x.d===d&&x.boss&&x.lv===lv);if(gi>=0)MT[gi].bk=k}""")
R("""d:'shard',r:22,h:52,minion:1,""","""d:'gcore',r:22,h:52,minion:1,""")
R("""const BSNM=MT.length;""","""const BPILE=MT.length;MT.push({n:'กองกระดูกราชา',lv:42,hp:4000,atk:1,exp:0,jx:0,sp:0,ag:0,d:'bpile',r:26,h:40,minion:1,core:1,el:'u',sz:'m',rc:'undead',dr:[],bmin:1});
const BSKM=MT.length;MT.push(Object.assign({},MT[Math.max(0,MT.findIndex(x=>x.d==='skel'))],{minion:1,bmin:1,dr:[],mvp:null}));
const BSNM=MT.length;""")
R("""function bReset(){BST.clear();bfx.length=0;bfq.length=0;bSeen.clear()}""","""let bMvT=0,bMvX=0,bMvY=0;
function bReset(){BST.clear();bfx.length=0;bfq.length=0;bSeen.clear()}""")
# host AI
R(""" const S=BST.get(m.id);if((S&&S.stag>t)||m.chg)return;""",""" if(m.rezU)return;
 const S=BST.get(m.id);if((S&&S.stag>t)||m.chg)return;""")
R("""   m.chg={at:t+1400,x:cl(m.x+Math.cos(a)*L,60,WS-60),y:cl(m.y+Math.sin(a)*L*.42,60,WS-60)}}}}""",
"""   bCharge(m,t+1400,a,L,1050,2500)}}
 else if(T.bk==='skel'){
  if(t>m.bc.a){m.bc.a=t+6000*k;const a=bAng(m,v);bossEvent('sweep',m.x,m.y,55,1200,m.t,a,240,m.id);if(ph>=3)bLater(m,1300,()=>bossEvent('sweep',m.x,m.y,55,900,m.t,a+Math.PI,240,m.id))}
  if(ph>=2&&t>m.bc.b){m.bc.b=t+7000*k;const a=bAng(m,v);bossEvent('bspike',m.x,m.y,40,1300,m.t,a,500,m.id)}
  if(t>m.bc.c){m.bc.c=t+16000*k;for(let i=0;i<2;i++){const a=R()*6.283;spawnMob(BSKM,cl(m.x+Math.cos(a)*130,60,WS-60),cl(m.y+Math.sin(a)*60,60,WS-60),-2)}}}
 else if(T.bk==='knight'){
  if(t>m.bc.a){m.bc.a=t+8000*k;const a=bAng(m,v),L=Math.min(520,Math.hypot(v.x-m.x,(v.y-m.y)/.42))+70;bossEvent('thrust',m.x,m.y,45,1200,m.t,a,L,m.id);bCharge(m,t+1200,a,L,1300,ph>=3?0:1300);
   if(ph>=3)bLater(m,2300,()=>{const w=pick(),b=bAng(m,w),L2=Math.min(520,Math.hypot(w.x-m.x,(w.y-m.y)/.42))+70;bossEvent('thrust',m.x,m.y,45,1000,m.t,b,L2,m.id);bCharge(m,now()+1000,b,L2,1300,1500)})}
  if(t>m.bc.c){m.bc.c=t+14000*k;bossEvent('refl',m.x,m.y,0,3000,m.t,0,0,m.id)}
  if(ph>=2&&t>m.bc.b){m.bc.b=t+9000*k;bossEvent('rslash',m.x,m.y,80,1500,m.t,0,300,m.id)}}
 else if(T.bk==='queen'){
  if(t>m.bc.a){m.bc.a=t+6000*k;const a=bAng(m,v),n=ph>=3?3:1;for(let i=0;i<n;i++)bossEvent('pillar',m.x,m.y,38,1300,m.t,a+(i-(n-1)/2)*.5,600,m.id)}
  if(t>m.bc.c){m.bc.c=t+9000*k;bossEvent('chill',m.x,m.y,0,1600,m.t,0,0,m.id)}
  if(ph>=2&&t>m.bc.b){m.bc.b=t+14000*k;bossEvent('wave',m.x,m.y,120,1500,m.t,0,0,m.id);bLater(m,600,()=>bossEvent('waver',m.x,m.y,120,1500,m.t,0,240,m.id));bLater(m,1200,()=>bossEvent('waver',m.x,m.y,240,1500,m.t,0,360,m.id))}}}
function bCharge(m,at,a,L,sp,stag){m.chg={at,x:cl(m.x+Math.cos(a)*L,60,WS-60),y:cl(m.y+Math.sin(a)*L*.42,60,WS-60),sp,stag}}
/* Skeleton King: the first lethal hit leaves him at 1 HP for 8 s next to a bone pile; smash it → he dies for real, else he rises with 35% HP */
function bRez(m){const T=MT[m.t];if(T.bk!=='skel'||!isHost())return false;if(m.rezU){m.hp=1;return true}if(m.rez)return false;
 m.rez=1;m.hp=1;m.rezU=now()+8000;const s=R()<.5?-1:1,c=spawnMob(BPILE,cl(m.x+s*110,60,WS-60),m.y+30,-2);m.pile=c.id;bossEvent('rez',m.x,m.y,1,8000,m.t,0,0,m.id);return true}""")
R("""function bPhase(m,T,p,t){if(T.bk==='golem'){""","""function bPhase(m,T,p,t){if(T.bk==='knight'||T.bk==='queen'){const mn=T.mn!=null?T.mn:20;for(let i=0;i<3;i++){const a=i*2.09;spawnMob(mn,m.x+Math.cos(a)*130,m.y+Math.sin(a)*70,-2)}sys(`${T.n} เรียก${MT[mn].n}มาช่วย!`);if(p===3)m.bc.a=t+1500;return}
 if(T.bk==='golem'){""")
R("""function bMove(m,T,t,gx,gy,sp){if(m.chg){if(t<m.chg.at)return[m.x,m.y,0];if(dist(m.x,m.y,m.chg.x,m.chg.y)<16){m.chg=null;bStag(m,2500);return[m.x,m.y,0]}return[m.chg.x,m.chg.y,1050]}""",
"""function bMove(m,T,t,gx,gy,sp){if(m.rezU){if(!mobs.has(m.pile)){m.rezU=0;m.pile=0;bossEvent('rez',m.x,m.y,0,0,m.t,0,0,m.id);m.hp=0;killMob(m)}
  else if(t>m.rezU){m.rezU=0;const c=m.pile;m.pile=0;mobs.delete(c);m.hp=Math.round(mxh(m)*.35);bossEvent('rez',m.x,m.y,2,0,m.t,0,0,m.id)}return[m.x,m.y,0]}
 if(m.chg){if(t<m.chg.at)return[m.x,m.y,0];if(dist(m.x,m.y,m.chg.x,m.chg.y)<16){const st=m.chg.stag;m.chg=null;if(st)bStag(m,st);return[m.x,m.y,0]}return[m.chg.x,m.chg.y,m.chg.sp||1050]}""")
# control events
R("""if(k!=='stag'&&k!=='arm'&&k!=='ph')return false;""","""if(k!=='stag'&&k!=='arm'&&k!=='ph'&&k!=='refl'&&k!=='rez'&&k!=='chill')return false;""")
R(""" else{const p=cl(+e[4]|0,1,3);S.ph=p;""",""" else if(k==='refl'){S.refl=t+d;bTxtAt(mid,'🛡 โล่สะท้อน! หยุดตี','#9fd8ff');sfx('buff')}
 else if(k==='chill'){S.chill=t+d;if(me&&dist(me.x,me.y,+e[2],+e[3])<800)addFx('txt',me.x,me.y-110,0,0,1500,{s:'❄ ขยับตัว! อย่ายืนนิ่ง',c:'#bfe8ff'})}
 else if(k==='rez'){const v=+e[4]|0;if(v===1){S.rez=t+d;bTxtAt(mid,'💀 ทุบกองกระดูกก่อนมันฟื้น!','#d6c8ff');sfx('drum')}else{S.rez=0;if(v===2){bTxtAt(mid,'ฟื้นคืนชีพ!','#ff8a8a');const m=mobs.get(mid);if(m)VFX('motes',m.rx,m.ry,0,0,1200,{r:90,n:30,shape:'spark',rgb:'200,170,255',up:-80})}}}
 else{const p=cl(+e[4]|0,1,3);S.ph=p;""")
R("""function bPhTxt(T,p){""","""function bPhTxt(T,p){if(T.bk==='skel')return p===2?'กระดูกแหลมพุ่งจากพื้น! หลบเป็นแนว':'โกรธแล้ว! ฟันหน้า-หลัง และจะฟื้นคืนชีพ 1 ครั้ง';
 if(T.bk==='knight')return p===2?'ฟันวงแหวน! ยืนชิดตัวจึงปลอดภัย':'โกรธแล้ว! พุ่งแทงสองครั้ง';if(T.bk==='queen')return p===2?'คลื่นน้ำแข็งเป็นจังหวะ! หลบเข้า-ออกให้ทัน':'โกรธแล้ว! เสาน้ำแข็ง 3 แนว';""")
R("""const bNoAtk=mm=>{if(MT[mm.t].core)return true;const S=BST.get(mm.id);return!!(S&&S.stag>now())};""",
"""const bNoAtk=mm=>{if(MT[mm.t].core)return true;const S=BST.get(mm.id),t=now();return!!(S&&(S.stag>t||S.rez>t))};""")
R("""function bHitMod(m,d){const S=BST.get(m.id);if(!S)return d;const t=now();""","""function bHitMod(m,d){const S=BST.get(m.id);if(!S)return d;const t=now();if(S.rez>t)return 1;
 if(S.refl>t&&me&&!me.dead){const D=der(me),b=Math.min(Math.round(d*.3),Math.round(D.mhp*.08));if(b>0&&t-(me.rflT||0)>250){me.rflT=t;hurtMe(b,MT[m.t],null);addFx('txt',me.x,me.y-100,0,0,900,{s:'สะท้อน -'+b,c:'#9fd8ff'})}return Math.round(d*.5)}""")
R(""" if(B.s==='r'){const d=Math.hypot(gx,gy);return d>v.r-mg&&d<v.L+mg}""",""" if(B.s==='r'){const d=Math.hypot(gx,gy);return d>v.r-mg&&d<v.L+mg}
 if(B.s==='k'){const d=Math.hypot(gx,gy);if(d>v.L+mg)return false;if(d<mg+20)return true;let q=Math.atan2(gy,gx)-v.a;q=Math.atan2(Math.sin(q),Math.cos(q));return Math.abs(q)<=v.r*Math.PI/180+mg/Math.max(d,1)}""")
R(""" if(me&&!me.dead&&bIn(v,me.x,me.y)){const D=der(me);""",""" else if(v.k==='sweep'){bfx.push({k:'arc',x:v.x,y:v.y,a:v.a,L:v.L,h:v.r*Math.PI/180,t0:t,d:420});sfxAt('hit',v.x,v.y,1)}
 else if(v.k==='bspike'||v.k==='pillar'){const ice=v.k==='pillar';for(let u=40;u<v.L;u+=55){const x=v.x+Math.cos(v.a)*u,y=v.y+Math.sin(v.a)*u*.42;bfx.push({k:'spk',x,y,t0:t+u*.6,d:700,ice})}sfxAt(ice?'ice':'hit',v.x,v.y,1);if(near)shake=Math.max(shake,5)}
 else if(v.k==='thrust'){bfx.push({k:'trail',x:v.x,y:v.y,a:v.a,L:v.L,t0:t,d:600,c:'170,215,255'});sfxAt('hit',v.x,v.y,1)}
 else if(v.k==='rslash'){addFx('ring',v.x,v.y,0,0,600,{r:v.L,c:'#cfe8ff'});addFx('ring',v.x,v.y,0,0,450,{r:v.L*.7,c:'#ffffff'});sfxAt('hit',v.x,v.y,1);if(near)shake=Math.max(shake,6)}
 else if(v.k==='wave'||v.k==='waver'){const r=v.k==='wave'?v.r:v.L;addFx('ring',v.x,v.y,0,0,600,{r,c:'#dff4ff'});VFX('shards',v.x,v.y,0,0,800,{r,n:12,rgb:'210,240,255',sz:5,grav:1,lift:20});sfxAt('ice',v.x,v.y,.8)}
 if(me&&!me.dead&&bIn(v,me.x,me.y)){const D=der(me);""")
R("""  if(B.slow&&me.hp>0){me.slowU=t+3000;addFx('txt',me.x,me.y-95,0,0,1400,{s:'ช้าลง!',c:'#bfe8ff'})}}}""",
"""  if(B.slow&&me.hp>0){me.slowU=t+3000;addFx('txt',me.x,me.y-95,0,0,1400,{s:'ช้าลง!',c:'#bfe8ff'})}
  if(B.frz&&me.hp>0)bFreeze(t,1500)}}
function bFreeze(t,d){if(me.gm&&me.god)return;me.sts=me.sts||{};me.sts.frz=Math.max(me.sts.frz||0,t+d);me.cast=null;me.pend='';me.sit=false;addFx('txt',me.x,me.y-95,0,0,1400,{s:'แข็งตัว!',c:'#bfe8ff'})}""")
R(""" else{g.rotate(v.a);const w=v.r;""",""" else if(B.s==='k'){const h=v.r*Math.PI/180;g.fillStyle=`rgba(${c},${.18+.22*p})`;g.beginPath();g.moveTo(0,0);g.arc(0,0,v.L,v.a-h,v.a+h);g.closePath();g.fill();
  g.fillStyle=`rgba(255,240,235,${.2+.22*p})`;g.beginPath();g.moveTo(0,0);g.arc(0,0,v.L*p,v.a-h,v.a+h);g.closePath();g.fill();g.strokeStyle=`rgba(255,250,240,${pl})`;g.lineWidth=4;g.beginPath();g.moveTo(0,0);g.arc(0,0,v.L,v.a-h,v.a+h);g.closePath();g.stroke()}
 else{g.rotate(v.a);const w=v.r;""")
R(""" if(t-bHudT>120){bHudT=t;bHud(t)}}""",""" if(me){if(Math.abs(me.x-bMvX)+Math.abs(me.y-bMvY)>3){bMvT=t;bMvX=me.x;bMvY=me.y}
  for(const[mid,S]of BST)if(S.chill&&t>=S.chill){S.chill=0;const m=mobs.get(mid);if(m&&!me.dead&&dist(me.x,me.y,m.rx,m.ry)<800&&t-bMvT>1200){bFreeze(t,2000);const T=MT[m.t],D=der(me);hurtMe(Math.max(1,Math.round(T.atk*.8)-D.mdef),T,null)}}}
 if(t-bHudT>120){bHudT=t;bHud(t)}}""")
R("""  else if(e.k==='trail'){const a=(1-p)*.5;g.save();g.translate(e.x,e.y);g.scale(1,.42);g.rotate(e.a);g.fillStyle=`rgba(235,245,255,${a})`""",
"""  else if(e.k==='spk'){const q=p<.25?p/.25:p>.75?(1-p)/.25:1,hh=(e.ice?46:34)*q;g.save();g.translate(e.x,e.y);g.fillStyle='rgba(0,0,0,.18)';el(0,2,16,6);
   for(const[dx,s0]of[[-9,.7],[0,1],[9,.8]]){g.fillStyle=e.ice?'#bfe6ff':'#ece4d6';g.strokeStyle=e.ice?'#5b9fd0':'#6d6255';g.lineWidth=1.5;g.beginPath();g.moveTo(dx-6*s0,0);g.lineTo(dx,-hh*s0);g.lineTo(dx+6*s0,0);g.closePath();g.fill();g.stroke()}g.restore()}
  else if(e.k==='arc'){const a=(1-p)*.75;g.save();g.translate(e.x,e.y-20);g.scale(1,.42);g.strokeStyle=`rgba(220,190,255,${a})`;g.lineCap='round';for(let i=0;i<3;i++){g.lineWidth=10-i*3;g.beginPath();g.arc(0,0,e.L*(.55+i*.18)*(.8+.2*p),e.a-e.h*(.2+p*.8),e.a+e.h*(.2+p*.8));g.stroke()}g.restore()}
  else if(e.k==='trail'){const a=(1-p)*.5;g.save();g.translate(e.x,e.y);g.scale(1,.42);g.rotate(e.a);g.fillStyle=`rgba(${e.c||'235,245,255'},${a})`""")
R(""" if(S.stag>t){const cy=m.ry-h-14;""",""" if(S.refl>t){const a=.45+.2*Math.sin(t/90);g.save();g.strokeStyle=`rgba(150,215,255,${a+.3})`;g.fillStyle=`rgba(150,215,255,${a*.35})`;g.lineWidth=3;g.beginPath();g.ellipse(m.rx,m.ry-h*.5,r*1.6,h*.7,0,0,7);g.fill();g.stroke();g.restore()}
 if(S.rez>t){g.save();g.fillStyle='rgba(60,30,90,.45)';el(m.rx,m.ry-h*.45,r*1.4,h*.6);g.fillStyle='#e9d8ff';g.font='bold 15px sans-serif';g.textAlign='center';g.fillText('💀 '+Math.ceil((S.rez-t)/1000),m.rx,m.ry-h-10);g.restore()}
 if(S.stag>t){const cy=m.ry-h-14;""")
R("""if(S&&S.stag>t)tags.push('💫 เปิดช่อง! ดาเมจ +50%');""","""if(S&&S.stag>t)tags.push('💫 เปิดช่อง! ดาเมจ +50%');if(S&&S.refl>t)tags.push('🛡 โล่สะท้อน! หยุดตี');if(S&&S.rez>t)tags.push('💀 ทุบกองกระดูกก่อนมันฟื้น!');if(S&&S.chill>t)tags.push('❄ ขยับตัว! อย่ายืนนิ่ง');""")
R("bottom:calc(env(safe-area-inset-bottom,0px) + 104px);","bottom:calc(env(safe-area-inset-bottom,0px) + 146px);")
s=s.replace("/* ---------- v0.9.12 boss framework","/* ---------- v0.9.12–13 boss framework")
s+="""NMOB.gcore=function(t,ph,s){const y=-30+Math.sin(ph)*4,a=Math.sin(t/600)*.2,pu=.7+.3*Math.sin(t/220);if(GFX>0)cGlow(0,y,20,'255,190,90',.5*pu);
 nCrys(-8,y+9,4,15,-.45+a,'#ffcf6a');nCrys(8,y+9,4,14,.45+a,'#ffcf6a');nCrys(0,y+11,6,26,a*.5,'#ffe9a8');g.fillStyle='rgba(255,255,240,.9)';el(0,y-4,3+pu*1.5,3+pu*1.5)};
NMOB.bpile=function(t,ph,s){const pu=.6+.4*Math.sin(t/200);g.fillStyle='#d9d0c0';g.strokeStyle='#5d5446';g.lineWidth=1.5;
 for(const[x,y,r]of[[-14,-6,.4],[12,-5,-.5],[-4,-12,.9],[6,-14,-.2],[-10,-16,-.8],[14,-15,.3]]){g.save();g.translate(x,y);g.rotate(r);g.beginPath();g.rect(-11,-2.5,22,5);g.fill();g.stroke();g.beginPath();g.arc(-11,0,3.2,0,7);g.arc(11,0,3.2,0,7);g.fill();g.restore()}
 if(GFX>0)cGlow(0,-24,16,'190,140,255',.5*pu);g.fillStyle='#efe6d6';g.beginPath();g.arc(0,-26,10,0,7);g.fill();g.stroke();g.fillStyle=`rgba(170,110,255,${.6+.4*pu})`;el(-3.5,-27,2.4,2.8);el(3.5,-27,2.4,2.8)};
"""
open(os.path.join(D,'v0913.js'),'w').write(s)
print('ok v0913.js')
