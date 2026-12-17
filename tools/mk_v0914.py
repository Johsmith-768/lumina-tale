"""Builds tools/v0914.js from tools/v0913.js (boss framework round 3: Corpse King, Ancient Dragon, Leviathan, Fire Dragon King, Astral Dragon)."""
import os
D=os.path.dirname(os.path.abspath(__file__))
s=open(os.path.join(D,'v0913.js')).read()
def R(a,b):
    global s
    assert s.count(a)==1,(a[:80],s.count(a));s=s.replace(a,b)
R(""" pillar:{s:'l',m:1.8,c:'150,225,255',frz:1},wave:{s:'c',m:1.5,c:'170,225,255'},waver:{s:'r',m:1.5,c:'170,225,255'}};""",
""" pillar:{s:'l',m:1.8,c:'150,225,255',frz:1},wave:{s:'c',m:1.5,c:'170,225,255'},waver:{s:'r',m:1.5,c:'170,225,255'},
 drain:{s:'c',m:1.3,c:'170,90,220'},fcone:{s:'k',m:2.2,c:'255,120,40'},tail:{s:'k',m:1.8,c:'255,170,90'},meteor:{s:'c',m:2,c:'255,110,50'},
 tidal:{s:'l',m:2.2,c:'80,160,255'},burst:{s:'c',m:2.4,c:'90,170,255'},whirl:{s:'c',m:2.6,c:'70,140,240'},
 lava:{s:'c',m:1.6,c:'255,90,30',burn:1},slam:{s:'c',m:2.8,c:'255,80,40'},beam:{s:'l',m:2.4,c:'230,210,255'},star:{s:'c',m:2,c:'240,220,255'}};""")
R("""for(const[d,lv,k]of[['golem',25,'golem'],['sking',42,'skel'],['fknight',60,'knight'],['squeen',65,'queen']]){""",
"""for(const[d,lv,k]of[['golem',25,'golem'],['sking',42,'skel'],['fknight',60,'knight'],['squeen',65,'queen'],['sking',75,'corpse'],['levi',112,'levi'],['fdragon',115,'fking'],['fdragon',125,'astral']]){""")
R("""const BSNM=MT.length;""","""try{if(MT[WBT]&&MT[WBT].wb)MT[WBT].bk='adragon'}catch(e){}
const BWRA=MT.length;{const gi=Math.max(0,MT.findIndex(x=>x.d==='ghost')),ck=MT.find(x=>x.bk==='corpse')||{hp:180000,atk:380};MT.push(Object.assign({},MT[gi],{n:'วิญญาณไล่ล่า',lv:75,hp:Math.round(ck.hp*.03),atk:Math.round(ck.atk*.4),sp:Math.round((MT[gi].sp||60)*1.6),ag:1,minion:1,bmin:1,dr:[],mvp:null,exp:0,jx:0}))}
const BEGG=MT.length;MT.push({n:'ไข่มังกรอัคนี',lv:115,hp:40000,atk:1,exp:0,jx:0,sp:0,ag:0,d:'degg',r:24,h:46,minion:1,core:1,el:'f',sz:'s',rc:'dragon',dr:[],bmin:1});
const BSHD=MT.length;{const a=MT.find(x=>x.bk==='astral')||MT[0];MT.push(Object.assign({},a,{n:'ร่างเงามังกรดารา',boss:0,raid:0,bk:undefined,wb:0,minion:1,bmin:1,shd:1,hp:Math.round(a.hp*.05),atk:Math.round(a.atk*.5),dr:[],mvp:null,exp:0,jx:0,sc:.8,mn:undefined}))}
const BSNM=MT.length;""")
# host AI for the 5 new bosses
R("""  if(ph>=2&&t>m.bc.b){m.bc.b=t+14000*k;bossEvent('wave',m.x,m.y,120,1500,m.t,0,0,m.id);bLater(m,600,()=>bossEvent('waver',m.x,m.y,120,1500,m.t,0,240,m.id));bLater(m,1200,()=>bossEvent('waver',m.x,m.y,240,1500,m.t,0,360,m.id))}}}""",
"""  if(ph>=2&&t>m.bc.b){m.bc.b=t+14000*k;bossEvent('wave',m.x,m.y,120,1500,m.t,0,0,m.id);bLater(m,600,()=>bossEvent('waver',m.x,m.y,120,1500,m.t,0,240,m.id));bLater(m,1200,()=>bossEvent('waver',m.x,m.y,240,1500,m.t,0,360,m.id))}}
 else if(T.bk==='corpse'){
  if(t>m.bc.a){m.bc.a=t+11000*k;bossEvent('curse',v.x,v.y,170,4000,m.t,0,0,m.id,v.p);if(ph>=3){const w=pick();bLater(m,700,()=>bossEvent('curse',w.x,w.y,170,4000,m.t,0,0,m.id,w.p))}}
  if(t>m.bc.c){m.bc.c=t+9000*k;bossEvent('drain',m.x,m.y,220,1500,m.t,0,0,m.id);bLater(m,1500,()=>{m.hp=Math.min(mxh(m),m.hp+mxh(m)*.03)})}
  if(ph>=2&&t>m.bc.b){m.bc.b=t+15000*k;bWraiths(m)}}
 else if(T.bk==='adragon'){
  if(t>m.bc.a){m.bc.a=t+7000*k;bossEvent('fcone',m.x,m.y,35,1400,m.t,bAng(m,v),430,m.id)}
  if(t>m.bc.c){m.bc.c=t+9000*k;bossEvent('tail',m.x,m.y,60,1200,m.t,bAng(m,v)+Math.PI,260,m.id)}
  if(ph>=2&&t>m.bc.b){m.bc.b=t+12000*k;for(let i=0;i<6;i++){const w=pick();bossEvent('meteor',w.x+(R()-.5)*300,w.y+(R()-.5)*130,90,1300+i*180,m.t,0,0,m.id)}}}
 else if(T.bk==='levi'){
  if(t>m.bc.a){m.bc.a=t+8000*k;bossEvent('tidal',m.x,m.y,110,1500,m.t,bAng(m,v),800,m.id)}
  if(t>m.bc.c){m.bc.c=t+13000*k;const w=pick();bossEvent('dive',m.x,m.y,0,2900,m.t,0,0,m.id);bossEvent('burst',w.x,w.y,140,2400,m.t,0,0,m.id);m.chg={at:t+1e9,x:m.x,y:m.y,sp:0};bLater(m,2400,()=>{m.x=w.x;m.y=w.y;m.chg=null})}
  if(ph>=2&&t>m.bc.b){m.bc.b=t+15000*k;bossEvent('pull',m.x,m.y,0,3000,m.t,0,0,m.id);bossEvent('whirl',m.x,m.y,150,3000,m.t,0,0,m.id)}}
 else if(T.bk==='fking'){
  if(t>m.bc.a){m.bc.a=t+6500*k;bossEvent('fcone',m.x,m.y,38,1300,m.t,bAng(m,v),420,m.id)}
  if(t>m.bc.c){m.bc.c=t+10000*k;for(let i=0;i<5;i++){const w=pick();bossEvent('lava',w.x+(R()-.5)*320,w.y+(R()-.5)*140,80,1300+i*150,m.t,0,0,m.id)}}
  if(ph>=2&&t>m.bc.b){m.bc.b=t+14000*k;const w=pick();bossEvent('fly',m.x,m.y,0,2900,m.t,0,0,m.id);bossEvent('slam',w.x,w.y,260,2600,m.t,0,0,m.id);m.chg={at:t+1e9,x:m.x,y:m.y,sp:0};bLater(m,2600,()=>{m.x=w.x;m.y=w.y;m.chg=null;bStag(m,1500)})}}
 else if(T.bk==='astral'){
  if(t>m.bc.a){m.bc.a=t+9000*k;const a0=bAng(m,v)-.75;for(let i=0;i<4;i++)bossEvent('beam',m.x,m.y,50,1300+i*260,m.t,a0+i*.5,700,m.id)}
  if(t>m.bc.c){m.bc.c=t+11000*k;for(let i=0;i<8;i++){const a=i/8*6.283;bossEvent('star',m.x+Math.cos(a)*300,m.y+Math.sin(a)*300*.42,85,1600,m.t,0,0,m.id)}}
  if(m.shd&&![...m.shd].some(id=>mobs.has(id))){m.shd=null;bossEvent('shade',m.x,m.y,0,0,m.t,0,0,m.id);bStag(m,3000)}
  if(ph>=3&&t>(m.dkT||0)){m.dkT=t+30000;bossEvent('dark',m.x,m.y,0,20000,m.t,0,0,m.id)}}}
function bWraiths(m){for(let i=0;i<3;i++){const a=i*2.09+R();spawnMob(BWRA,cl(m.x+Math.cos(a)*140,60,WS-60),cl(m.y+Math.sin(a)*60,60,WS-60),-2)}}""")
R("""function bPhase(m,T,p,t){if(T.bk==='knight'||T.bk==='queen'){""","""function bPhase(m,T,p,t){if(T.bk==='corpse'){if(p===2)bWraiths(m);else m.bc.a=t+1200;return}
 if(T.bk==='adragon'||T.bk==='levi'){if(p===3)m.bc.a=t+1200;return}
 if(T.bk==='fking'){if(p===3){const ids=[];for(const s of[-1,1]){const c=spawnMob(BEGG,cl(m.x+s*170,60,WS-60),m.y+40,-2);ids.push(c.id)}bTxtAt(m.id,'🥚 ไข่มังกร! ทำลายก่อนฟัก','#ffb070');
   bLater(m,15000,()=>{const mn=T.mn!=null?T.mn:20;for(const id of ids){const e=mobs.get(id);if(!e)continue;mobs.delete(id);for(let i=0;i<2;i++)spawnMob(mn,e.x+(R()-.5)*80,e.y+(R()-.5)*40,-2)}})}return}
 if(T.bk==='astral'){if(p===2){m.shd=new Set();for(const s of[-1,1]){const c=spawnMob(BSHD,cl(m.x+s*220,60,WS-60),m.y+20,-2);m.shd.add(c.id)}bossEvent('shade',m.x,m.y,1,20000,m.t,0,0,m.id);
   bLater(m,20000,()=>{if(!m.shd)return;for(const id of m.shd)mobs.delete(id);m.shd=null;bossEvent('shade',m.x,m.y,0,0,m.t,0,0,m.id)})}else if(p===3){m.dkT=t+30000;bossEvent('dark',m.x,m.y,0,20000,m.t,0,0,m.id)}return}
 if(T.bk==='knight'||T.bk==='queen'){""")
# control events
R("""if(k!=='stag'&&k!=='arm'&&k!=='ph'&&k!=='refl'&&k!=='rez'&&k!=='chill')return false;""",
"""if(k!=='stag'&&k!=='arm'&&k!=='ph'&&k!=='refl'&&k!=='rez'&&k!=='chill'&&k!=='curse'&&k!=='dive'&&k!=='fly'&&k!=='pull'&&k!=='shade'&&k!=='dark')return false;""")
R(""" else if(k==='refl'){""",""" else if(k==='curse'){const p=String(e[10]||'').slice(0,6);if(!p)return true;(S.cu||(S.cu=[])).push({p,at:t+d,r:cl(+e[4]|0,60,300)});if(me&&p===my6())bBanner('☠ คำสาป!','ออกห่างเพื่อนก่อนระเบิด','#d6a8ff')}
 else if(k==='dive'||k==='fly'){S.hide=t+d;S.hk=k;bTxtAt(mid,k==='dive'?'🌊 ดำลงน้ำ!':'🔥 บินขึ้น!','#ffd27a')}
 else if(k==='pull'){S.pull=t+d;bTxtAt(mid,'🌀 น้ำวนดูดเข้า! เดินออก','#9fd0ff')}
 else if(k==='shade'){if(+e[4]===1){S.shade=t+d;bTxtAt(mid,'👥 ร่างเงา! ตีร่างเงาให้หมด','#d8c8ff')}else S.shade=0}
 else if(k==='dark'){S.dark=t+d;if(me&&dist(me.x,me.y,+e[2],+e[3])<1500)bBanner('🌑 มืดสนิท','แสงจากอาวุธตีบวกช่วยให้มองเห็น','#d8c8ff')}
 else if(k==='refl'){""")
R("""function bPhTxt(T,p){""","""function bPhTxt(T,p){if(T.bk==='corpse')return p===2?'วิญญาณไล่ล่า! วิ่งหนีหรือรวมกันตี':'โกรธแล้ว! คำสาปสองคน';
 if(T.bk==='adragon')return p===2?'ฝนอุกกาบาต! กระจายตัว':'โกรธแล้ว! พ่นไฟถี่ขึ้น';if(T.bk==='levi')return p===2?'น้ำวน! เดินสวนออกจากกลาง':'โกรธแล้ว! คลื่นถี่ขึ้น';
 if(T.bk==='fking')return p===2?'บินขึ้นแล้วกระแทก! อยู่ห่างจุดลง':'โกรธแล้ว! ไข่มังกรใกล้ฟัก';if(T.bk==='astral')return p===2?'ร่างเงา! ตีร่างเงาเพื่อทำลายเกราะ':'โกรธแล้ว! ลานมืดสนิท';""")
R("""const bNoAtk=mm=>{if(MT[mm.t].core)return true;const S=BST.get(mm.id),t=now();return!!(S&&(S.stag>t||S.rez>t))};""",
"""const bNoAtk=mm=>{if(MT[mm.t].core)return true;const S=BST.get(mm.id),t=now();return!!(S&&(S.stag>t||S.rez>t||S.hide>t))};""")
R("""function bHitMod(m,d){const S=BST.get(m.id);if(!S)return d;const t=now();if(S.rez>t)return 1;""",
"""function bHitMod(m,d){const S=BST.get(m.id);if(!S)return d;const t=now();if(S.rez>t||S.hide>t)return 1;if(S.shade>t)return Math.max(1,Math.round(d*.4));""")
R(""" else if(v.k==='wave'||v.k==='waver'){""",""" else if(v.k==='drain'){addFx('ring',v.x,v.y,0,0,700,{r:v.r,c:'#c69cff'});VFX('motes',v.x,v.y,0,0,1200,{r:v.r,n:30,shape:'spark',rgb:'200,150,255',up:-30});sfxAt('hit',v.x,v.y,.8);bTxtAt(v.mid,'ดูดเลือด +3%','#c69cff')}
 else if(v.k==='fcone'||v.k==='tail'){bfx.push({k:'arc',x:v.x,y:v.y,a:v.a,L:v.L,h:v.r*Math.PI/180,t0:t,d:520,c:v.k==='fcone'?'255,150,60':'255,200,140'});if(v.k==='fcone')VFX('cone',v.x,v.y-40,v.x+Math.cos(v.a)*v.L,v.y-40+Math.sin(v.a)*v.L*.42,520,{pal:'fire',r:v.L,spread:v.r*Math.PI/90,n:22});sfxAt('fire',v.x,v.y,1)}
 else if(v.k==='meteor'||v.k==='slam'||v.k==='lava'||v.k==='star'||v.k==='burst'||v.k==='whirl'){const fire=v.k!=='star'&&v.k!=='burst'&&v.k!=='whirl',rgb=fire?'255,140,60':v.k==='star'?'235,220,255':'140,200,255';
  VFX('boom',v.x,v.y-10,0,0,650,{pal:fire?'fire':v.k==='star'?'gold':'ice',r:v.r*.8,n:16});VFX('shards',v.x,v.y,0,0,800,{r:v.r,n:10,rgb,sz:5,grav:1,lift:30});sfxAt(fire?'fire':'ice',v.x,v.y,1);if(near)shake=Math.max(shake,v.k==='slam'?12:6);
  if(BZK[v.k].burn)bfx.push({k:'burn',x:v.x,y:v.y,r:v.r,t0:t,d:4000,atk:MT[v.bt].atk,bt:v.bt})}
 else if(v.k==='tidal'||v.k==='beam'){bfx.push({k:'trail',x:v.x,y:v.y,a:v.a,L:v.L,t0:t,d:700,c:v.k==='tidal'?'120,190,255':'240,225,255'});sfxAt(v.k==='tidal'?'ice':'hit',v.x,v.y,1)}
 else if(v.k==='wave'||v.k==='waver'){""")
R("""function bWarnStart(v){if(v.k==='rock')""","""function bWarnStart(v){if(v.k==='meteor')bfq.push({at:v.at-650,fn:()=>addFx('rock',v.x-160,v.y-420,v.x,v.y,650)});if(v.k==='rock')""")
# ground loop: curses, pull, burn, darkness state
R(""" if(t-bHudT>120){bHudT=t;bHud(t)}}""",""" const dt=Math.min(.1,(t-(bGround.lt||t))/1000);bGround.lt=t;
 for(const[mid,S]of BST){if(S.cu&&S.cu.length)for(let i=S.cu.length-1;i>=0;i--){const c=S.cu[i],P=bPeerPos(c.p);if(P){const a=.5+.4*Math.sin(t/90);g.save();g.translate(P.x,P.y);g.scale(1,.42);g.strokeStyle=`rgba(200,120,255,${a})`;g.fillStyle=`rgba(150,60,220,${a*.25})`;g.lineWidth=5;g.beginPath();g.arc(0,0,c.r,0,7);g.fill();g.stroke();g.restore();
    g.fillStyle='#f0dcff';g.font='bold 16px sans-serif';g.textAlign='center';g.fillText('☠ '+Math.max(0,Math.ceil((c.at-t)/1000)),P.x,P.y-120)}
   if(t>=c.at){S.cu.splice(i,1);if(P){VFX('boom',P.x,P.y-20,0,0,700,{pal:'shadow',r:c.r*.8,n:18});sfxAt('hit',P.x,P.y,1);const m=mobs.get(mid),T=m?MT[m.t]:null;
     if(T&&me&&!me.dead&&Math.hypot(me.x-P.x,(me.y-P.y)/.42)<c.r+14){const D=der(me),self=c.p===my6();shake=Math.max(shake,8);hurtMe(Math.max(1,Math.round(T.atk*(self?1.4:2.2)*(.9+R()*.2))-D.mdef),T,null)}}}}
  if(S.pull>t&&me&&!me.dead){const m=mobs.get(mid);if(m){const d=dist(me.x,me.y,m.rx,m.ry);if(d<520&&d>40){me.x+=(m.rx-me.x)/d*110*dt;me.y+=(m.ry-me.y)/d*110*dt}}}}
 if(me&&!me.dead)for(const e of bfx)if(e.k==='burn'&&t>=e.t0&&t<e.t0+e.d&&Math.hypot(me.x-e.x,(me.y-e.y)/.42)<e.r&&t-(me.brnT||0)>500){me.brnT=t;const D=der(me);hurtMe(Math.max(1,Math.round(e.atk*.25)-D.mdef),MT[e.bt]||MT[0],null)}
 if(t-bHudT>120){bHudT=t;bHud(t)}}
function bPeerPos(p){if(me&&p===my6())return{x:me.x,y:me.y};for(const[k,o]of others)if(k.slice(0,6)===p)return{x:o.rx!=null?o.rx:+o.p.x,y:o.ry!=null?o.ry:+o.p.y};return null}
function bDarkOn(){const t=now();for(const[mid,S]of BST)if(S.dark>t){const m=mobs.get(mid);if(m&&me&&dist(me.x,me.y,m.rx,m.ry)<1500)return true}return false}
function bMyRef(){let r=0;try{for(const sl in me.eq){const x=me.eq[sl]&&me.inv.find(q=>q.u===me.eq[sl]);if(x&&(x.r|0)>r)r=x.r|0}}catch(e){}return r}
function bDarkR(){const r=bMyRef();return 150+(r>=10?140:r>=9?100:r>=7?60:0)}
function bOff(m,t){const T=MT[m.t];if(T.shd)return[.55,0];const S=BST.get(m.id);if(!S||!(S.hide>t))return null;const p=cl((S.hide-t)/400,0,1),q=cl((t-(S.hide-2900))/400,0,1),k=Math.min(p,q);return[1-.88*k,S.hk==='fly'?-160*k:30*k]}""")
R("""  else if(e.k==='trail'){""","""  else if(e.k==='burn'){if(p<0)continue;const a=(p<.1?p/.1:p>.8?(1-p)/.2:1)*(.55+.15*Math.sin(t/80+e.x));g.save();g.translate(e.x,e.y);g.scale(1,.42);const gr=g.createRadialGradient(0,0,0,0,0,e.r);gr.addColorStop(0,`rgba(255,200,80,${a})`);gr.addColorStop(.6,`rgba(255,90,20,${a*.7})`);gr.addColorStop(1,'rgba(120,20,0,0)');g.fillStyle=gr;g.beginPath();g.arc(0,0,e.r,0,7);g.fill();g.restore()}
  else if(e.k==='trail'){""")
R("""  else if(e.k==='arc'){const a=(1-p)*.75;g.save();g.translate(e.x,e.y-20);g.scale(1,.42);g.strokeStyle=`rgba(220,190,255,${a})`;""",
"""  else if(e.k==='arc'){const a=(1-p)*.75;g.save();g.translate(e.x,e.y-20);g.scale(1,.42);g.strokeStyle=`rgba(${e.c||'220,190,255'},${a})`;""")
# HUD tags
R("""if(S&&S.chill>t)tags.push('❄ ขยับตัว! อย่ายืนนิ่ง');""","""if(S&&S.chill>t)tags.push('❄ ขยับตัว! อย่ายืนนิ่ง');if(S&&S.hide>t)tags.push(S.hk==='dive'?'🌊 ดำน้ำ · ระวังจุดโผล่':'🔥 บินขึ้น · ระวังจุดลง');if(S&&S.pull>t)tags.push('🌀 น้ำวนดูดเข้า');if(S&&S.shade>t)tags.push('👥 ร่างเงา · ดาเมจ -60%');if(S&&S.dark>t)tags.push('🌑 มืดสนิท');""")
s=s.replace("/* ---------- v0.9.12–13 boss framework","/* ---------- v0.9.12–14 boss framework")
s+="""NMOB.degg=function(t,ph,s){const pu=.6+.4*Math.sin(t/180),w=Math.sin(t/120)*.06;g.save();g.rotate(w);if(GFX>0)cGlow(0,-22,22,'255,140,60',.55*pu);
 const gr=g.createRadialGradient(-5,-30,3,0,-22,22);gr.addColorStop(0,'#ffd9a0');gr.addColorStop(.6,'#d8642a');gr.addColorStop(1,'#7a2a10');g.fillStyle=gr;g.strokeStyle='#4a1806';g.lineWidth=2;g.beginPath();g.ellipse(0,-22,16,22,0,0,7);g.fill();g.stroke();
 g.strokeStyle=`rgba(255,230,120,${.5+.5*pu})`;g.lineWidth=2;g.beginPath();g.moveTo(-8,-34);g.lineTo(-2,-26);g.lineTo(-7,-18);g.moveTo(6,-36);g.lineTo(2,-28);g.lineTo(8,-22);g.stroke();g.restore()};
"""
open(os.path.join(D,'v0914.js'),'w').write(s)
print('ok v0914.js')
