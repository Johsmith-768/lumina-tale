# v0.9.950 six ghosts with their own look (src/js/38j_ghosts.js, dv keys gh*) + rare monster วิญญาณกระหายมนตร์ (cathedral, drains SP).
import os,sys,re
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');sys.path.insert(0,R+'/tools')
# data: art key per ghost, no tint
p=R+'/src/data/mobs.json';s=open(p,encoding='utf-8').read()
for n,k in(('วิญญาณหลงทาง','ghlost'),('ดวงวิญญาณสวดมนต์','ghpray'),('แม่ชีวิญญาณ','ghnun'),('ภูตแสงดาว','ghstar')):
    s,c=re.subn(r'(\{"n":"'+n+r'"[^\n]*?"d":"ghost")(,"hue":\d+)?',r'\1,"dv":"'+k+'"',s);assert c==1,(n,c)
open(p,'w',encoding='utf-8').write(s)
# art file from the approved draft: every motion loops in one 10-frame cycle, so it runs on ph only
d=open(R+'/handoff/drafts/ghosts6_draft.js',encoding='utf-8').read();L=d.split('\n');assert L[0].startswith('/*') and L[-1]=='' and L[-2].startswith('const GHA');L=L[1:-2]
b='\n'.join(L)
b=re.sub(r'Math\.sin\(t/(\d+)',lambda m:'Math.sin(ph'+('' if int(m[1])>=350 else '*2'),b)
for a,c,n in(('t/2600+i*.4488','Math.sin(ph)*.3+i*.4488',1),('t/2400+i/4','ph/6.2832+i/4',1),('t/1900+i/5','ph/6.2832+i/5',1),('t/2600+i/4','ph/6.2832+i/4',1),('t/900','ph*.2',1),('t/1300+i*1.257','ph*.2+i*1.257',1)):
    assert b.count(a)==n,(a,b.count(a));b=b.replace(a,c)
b=re.sub(r'function (gh\w+)\(t\)',r'function \1(t,ph)',b)
assert not re.search(r'\bt/\d',b)
b=b.replace(" /* halo */g.beginPath();"," /* halo */if(!XMA){g.beginPath();").replace("gL(1.9,'#ffe07a');for(let i=0;i<4;i++)","gL(1.9,'#ffe07a')}for(let i=0;i<4;i++)");assert 'if(!XMA){' in b and "'#ffe07a')}for" in b
H='''/* ===== v0.9.950 six ghosts with their own look (owner 23 ธ.ค. "ทำทั้งหมด"). T.dv picks the art: ghlost ghpray ghnun ghthirst ghstar ghbishop; T.d stays "ghost" (skills, race, pets, quests use it).
   Feet at 0,0, about 56 high, facing right. All motion runs on ph and loops in one 6.2832 cycle (10 sprite frames). GHK art gets the thin outer line of fOut in mobSprite instead of the thick ring.
   Rare monster วิญญาณกระหายมนตร์ (GTHI, rar:1): cathedral only, RARM/rarTick, one at a time, 4–7 min after the last one; spd = % of MaxSP it drains per hit (spDrain in hurtMe). วิญญาณไล่ล่า (boss minion) keeps the old ghost. ===== */
const GHA=(()=>{
'''
T='''
return{ghlost:ghLost,ghpray:ghPray,ghnun:ghNun,ghthirst:ghThirst,ghstar:ghStar,ghbishop:ghBishop}})();
Object.assign(NMOB,GHA);for(const k in GHA)GHK.add(k);
Object.assign(XHAT,{ghlost:null,ghbishop:null,ghpray:[0,-48,13,-.08],ghnun:[1,-54,17,-.08],ghthirst:[1,-50,18,-.08],ghstar:[0,-49,15,-.08]});
{const W=MT[BWRA];if(W){delete W.dv;delete W.hue}const B=MINI.cathedral&&MT[MINI.cathedral.t];if(B){B.dv='ghbishop';B.h=92}}
const GTHI=MT.length;MT.push(Object.assign({},MT.find(T=>T.dv==='ghpray'),{n:'วิญญาณกระหายมนตร์',lv:55,hp:28000,atk:235,exp:26000,jx:21000,sp:78,ag:1,dv:'ghthirst',mg:null,cs:0,cr:5,r:17,h:56,rar:1,spd:7,pk:'none',own:'c_thirst',
 dr:[['c_thirst',.05],['ecto',1],['blue',.6],['shroud',.6],['hwater',.3],['hrosary',.02],['bstaff',.02]]}));
const RARM={cathedral:GTHI};
function rarTick(t){const ti=RARM[MAP.id];if(ti==null||!filled||MAP.tower)return;for(const m of mobs.values())if(m.t===ti&&!m.sm){rarAt=0;return}
 if(!rarAt){rarAt=t+240000+R()*180000;return}if(t<rarAt)return;const s=pickSpawn(R()*Math.min(2,BANDS.length)|0,livePos());spawnMob(ti,s.x,s.y,-2);rarAt=0;sys(`✦ ${MT[ti].n} โผล่มาแล้ว! ระวังโดนดูด SP`)}
function spDrain(T,m){const D=der(me),q=Math.min(Math.floor(me.sp),cl(Math.round(D.msp*T.spd/100),8,120));if(!(q>0))return;me.sp-=q;num(me.x+16,me.y-72,'-'+q+' SP','#7fe0ff',.95);if(m)addFx('fire',me.x,me.y-30,m.rx,m.ry-18,320,{c:'#8af0ff'})}
'''
open(R+'/src/js/38j_ghosts.js','w',encoding='utf-8').write(H+b+T)
o=R+'/src/order.txt';q=open(o).read()
if '38j_ghosts' not in q:open(o,'w').write(q.replace('js/38i_mob_cards.js\n','js/38i_mob_cards.js\njs/38j_ghosts.js\n'))
from srcpatch import rep,done
rep("const VER='0.9.949',NEWSD='23 ธ.ค.',NEWSN=104;","const VER='0.9.950',NEWSD='23 ธ.ค.',NEWSN=105;")
rep("ดูใบใหญ่ได้ที่กระเป๋าและสมุดสะสมการ์ด'];","ดูใบใหญ่ได้ที่กระเป๋าและสมุดสะสมการ์ด','👻 ผี 6 ตัวมีหน้าตาของตัวเองแล้ว ทั้งในแมพและบนการ์ด · มอนหายากใหม่ วิญญาณกระหายมนตร์ โผล่ในมหาวิหารต้องสาปนาน ๆ ครั้ง ตีแล้วดูด SP และดรอปการ์ดของตัวเอง'];")
# sprite: thin outer line, glows keep their light
rep("const MFR=10,MSPR=new Map();let msprMap='';","const MFR=10,MSPR=new Map(),GHK=new Set();let msprMap='';/* GHK: art keys drawn with fOut's thin outer line (38j) */\nfunction solidCv(a,w,h){const c=rcv(w,h),x=c.getContext('2d');x.drawImage(a,0,0);const I=x.getImageData(0,0,w,h),d=I.data;for(let i=3;i<d.length;i+=4)d[i]=d[i]>200?255:0;x.putImageData(I,0,0);return c}")
rep("try{drawMobRaw({t:ti,rx:0,ry:0,f:1,ph:q/MFR*6.2832,fl:-1e9,atkA:-1e9,hp:T.hp,st:0,id:-2},0,true)}catch(e){}SHM=shm0;","const GH=GHK.has(T.dv),DR=()=>drawMobRaw({t:ti,rx:0,ry:0,f:1,ph:q/MFR*6.2832,fl:-1e9,atkA:-1e9,hp:T.hp,st:0,id:-2},0,true);try{if(GH)fOut(DR,0,.9);else DR()}catch(e){}SHM=shm0;")
rep(" const sil=rcv(w,h);const sx=sil.getContext('2d');\n"," const sil=rcv(w,h);const sx=sil.getContext('2d'),al=GH&&(boss||mini)?solidCv(a,w,h):a;\n")
rep("sx.clearRect(0,0,w,h);sx.drawImage(a,0,0);sx.globalCompositeOperation='source-in';sx.fillStyle=col;","sx.clearRect(0,0,w,h);sx.drawImage(al,0,0);sx.globalCompositeOperation='source-in';sx.fillStyle=col;")
rep(" ring('rgba(30,18,34,.95)',1.4);ox.drawImage(a,0,0);"," if(!GH)ring('rgba(30,18,34,.95)',1.4);ox.drawImage(a,0,0);")
# rare monster hooks
rep("let miniAt=0,nextId=1,","let miniAt=0,rarAt=0,nextId=1,")
rep("synced=false;miniAt=0;TW=","synced=false;miniAt=0;rarAt=0;TW=")
rep(" spTick(t);if(BOSS&&!boss)"," rarTick(t);spTick(t);if(BOSS&&!boss)")
rep("else if(T0.minion||T0.mini||MAP.tower||m.sm){}","else if(T0.minion||T0.mini||T0.rar||MAP.tower||m.sm){}")
rep("function adoptMob(m){const T=MT[m.t];if(T.minion||T.mini||","function adoptMob(m){const T=MT[m.t];if(T.minion||T.mini||T.rar||")
rep("if(MT[t].mini&&synced&&me)sys(`★ ${MT[t].n} ปรากฏตัวแล้ว!`);","if(MT[t].mini&&synced&&me)sys(`★ ${MT[t].n} ปรากฏตัวแล้ว!`);if(MT[t].rar&&synced&&me)sys(`✦ ${MT[t].n} โผล่มาแล้ว! ระวังโดนดูด SP`);")
rep("(!T.boss&&!T.mini&&!T.minion&&T.lv<=cap)","(!T.boss&&!T.mini&&!T.minion&&!T.rar&&T.lv<=cap)")
rep("else if(tg||T.boss||T.mini){label(`${T.mini?'★ ':''}${T.n} Lv${T.lv}`,m.rx,top,T.boss?'#ffd54a':T.mini?'#ffb454':'#ffb0b0',12);","else if(tg||T.boss||T.mini||T.rar){label(`${T.mini?'★ ':T.rar?'✦ ':''}${T.n} Lv${T.lv}`,m.rx,top,T.boss?'#ffd54a':T.mini?'#ffb454':T.rar?'#8ae8ff':'#ffb0b0',12);")
rep("me.hp-=d;me.sit=false;msGuard(D);","me.hp-=d;me.sit=false;if(T&&T.spd)spDrain(T,m);msGuard(D);")
rep("(cardMob[e[0]]===undefined||MT[i].mini))cardMob[e[0]]=i;","(cardMob[e[0]]===undefined||MT[i].mini||MT[i].own===e[0]))cardMob[e[0]]=i;")
done()
