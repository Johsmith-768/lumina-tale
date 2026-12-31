# v0.99633: big bosses for the forest, the desert, the mushroom wood and the canyon
import os,json,re
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
def ed(f,L,root='src/'):
    p=D+root+f;s=open(p,encoding='utf8',newline='').read()
    for a,b in L:
        assert s.count(a)==1,(f,s.count(a),a[:90]);s=s.replace(a,b)
    open(p,'w',encoding='utf8',newline='').write(s)
art=open(D+'handoff/drafts/boss4_draft.js',encoding='utf8').read();i=art.index('window.BOSS4=(MK=>{');art='const BOSS4='+art[i+len('window.BOSS4='):].rstrip()
open(D+'src/js/38zzk_land_keepers.js','w',encoding='utf8').write(r'''/* ===== v0.99633 the four keepers of the land: big bosses for the maps that had none =====
   kstag พญากวางพันราก (forest 30) · ktort เฒ่าเต่าแบกโอเอซิส (desert 38) · ksnail นางพญาหอยทากปราสาทเห็ด (mushroom wood 48) · klion ราชสีห์เมฆคำราม (canyon 72).
   They are not killed: they calm down, stand quietly, say one sentence (T.say) and fade. Art: feet at 0,0, facing right, runs on ph. Moves: TKA / TKP / TKX of 25 and 38zf, new warnings below. ===== */
'''+art+r'''
{const big=(f,k)=>(t,ph)=>MK.at(0,0,0,k,k,()=>f(t,ph));Object.assign(NMOB,{kstag:big(BOSS4.bstag,1.18),ktort:big(BOSS4.btort,1.18),ksnail:big(BOSS4.bsnail,1.16),klion:big(BOSS4.blion,1.2)});for(const k of['kstag','ktort','ksnail','klion']){GHK.add(k);XHAT[k]=null}
Object.assign(FSM,{kstag:'hard',ktort:'stone',ksnail:'soft'});Object.assign(MCO,{c_kstag:'forest',c_ktort:'sand',c_ksnail:'shroom',c_klion:'canyon'})}
const LK0=MT.length;
MT.push({n:'พญากวางพันราก',lv:30,hp:9000,atk:108,exp:5600,jx:4600,sp:55,ag:1,d:'kstag',dv:'kstag',bk:'kstag',r:40,h:200,bx:6,boss:1,el:'e',sz:'l',rc:'plant',mn:-1,say:'โคมพวกนี้… แขวนไว้ให้คนที่ยังหาทางกลับไม่เจอ',
  dr:[['wood',1],['blue',1],['larmor',.3],['bcape',.35],['lboots',.35],['gbow',.2],['smithc',.1],['c_kstag',.1]],mvp:[['blue',1],['c_kstag',.1],['larmor',.3],['gstaff',.25]]},
 {n:'เฒ่าเต่าแบกโอเอซิส',lv:38,hp:17000,atk:158,exp:11500,jx:9200,sp:38,ag:1,d:'ktort',dv:'ktort',bk:'ktort',r:46,h:146,bx:18,boss:1,el:'w',sz:'l',rc:'brute',mn:-1,say:'ตรงนี้เคยมีคลื่น ข้ายังจำเสียงได้',
  dr:[['blue',1],['orange',1],['bshield',.3],['bring',.12],['fangneck',.15],['smace',.3],['smithc',.15],['c_ktort',.1]],mvp:[['blue',1],['c_ktort',.1],['bshield',.3],['w4mac',.15],['w4swd',.15]]},
 {n:'นางพญาหอยทากปราสาทเห็ด',lv:48,hp:36000,atk:222,exp:23000,jx:18500,sp:42,ag:1,d:'ksnail',dv:'ksnail',bk:'ksnail',r:44,h:168,bx:16,boss:1,el:'e',sz:'l',rc:'insect',mn:-1,say:'ยังมีห้องว่างเสมอ สำหรับคนที่ไม่มีใครถามถึง',
  dr:[['blue',1],['mwbloom',1],['mwhat',.25],['mwcape',.25],['mwboots',.25],['mwshield',.25],['moonneck',.06],['smithc',.25],['c_ksnail',.1]],mvp:[['blue',1],['c_ksnail',.1],['astaff',.2],['featherear',.2],['mwbloom',1]]},
 {n:'ราชสีห์เมฆคำราม',lv:72,hp:155000,atk:368,exp:84000,jx:67000,sp:72,ag:1,cr:10,d:'klion',dv:'klion',bk:'klion',r:42,h:160,bx:30,boss:1,el:'a',sz:'l',rc:'brute',mn:-1,say:'ลมนี้… มาจากข้างนอก',
  dr:[['blue',1],['orange',1],['cg_armor',.15],['cg_cape',.15],['cg_boots',.15],['cg_sword',.1],['cg_bow',.1],['cg_staff',.1],['cg_kat',.1],['smithc',.45],['c_klion',.1]],mvp:[['blue',1],['c_klion',.1],['cg_armor',.25],['cg_dag',.2],['cg_mace',.2]]});
Object.assign(IT,{c_kstag:{n:'การ์ดพญากวางพันราก',k:'card',for:'garment',ic:'card',c:'#8fd060',agi:3,flee:8,hpP:5,w:1,s:5000,d:'เสียบผ้าคลุม: AGI +3, FLEE +8, MaxHP +5%'},
 c_ktort:{n:'การ์ดเฒ่าเต่าแบกโอเอซิส',k:'card',for:'shield',ic:'card',c:'#e0a060',def:8,de_w:15,w:1,s:6000,d:'เสียบโล่: DEF +8, ลดดาเมจธาตุน้ำ 15%'},
 c_ksnail:{n:'การ์ดนางพญาหอยทาก',k:'card',for:'shoes',ic:'card',c:'#ee4a9a',hpP:8,sp:100,w:1,s:8000,d:'เสียบรองเท้า: MaxHP +8%, MaxSP +100'},
 c_klion:{n:'การ์ดราชสีห์เมฆคำราม',k:'card',for:'weapon',ic:'card',c:'#8ab8e8',atkP:6,crit:7,w:1,s:9000,d:'เสียบอาวุธ: ATK +6%, CRIT +7'}});
MAPS.forest.boss={t:LK0,x:1880,y:640,first:120000,re:360000};MAPS.desert.boss={t:LK0+1,x:1820,y:1840,first:120000,re:420000};MAPS.mushwood.boss={t:LK0+2,x:1720,y:760,first:120000,re:480000};MAPS.canyon.boss={t:LK0+3,x:1200,y:520,first:150000,re:600000};
ALBC=null;cardMob=null;
/* the stone that holds the shell shut, and the soldiers from the castle */
const LKST=MT.length;MT.push(Object.assign({},MT[BCORE],{lv:38,hp:2600}));
const LKSO=MT.length;MT.push(Object.assign({},MT[MW0],{n:'ทหารหมวกเห็ด',lv:46,hp:3600,atk:Math.round(MT[MW0].atk*1.1),minion:1,bmin:1,ag:1,dr:[],mvp:null,exp:0,jx:0,mw:0}));
Object.assign(BZK,{root:{s:'l',m:1.6,c:'150,200,90',c2:'60,110,40'},lamp:{s:'c',m:1.5,c:'255,200,90'},flood:{s:'l',m:1.9,c:'110,200,230',c2:'30,110,170'},goo:{s:'c',m:.8,c:'130,240,210',slow:1},spo:{s:'c',m:1.6,c:'240,130,200'},spor:{s:'r',m:1.6,c:'240,130,200'},bolt:{s:'c',m:1.7,c:'150,210,255',c2:'40,80,170'},leap:{s:'c',m:2.3,c:'200,220,250',c2:'60,70,120'},gale:{s:'c',m:2,c:'190,225,240',c2:'60,110,150'}});
Object.assign(TKX,{kstag:['คำรามก้องป่า! ยืนชิดตัวจึงรอด','โกรธแล้ว! โคมร่วงถี่ขึ้น'],ktort:['หดกระดอง! ทำลายแกนหินเรืองข้างตัว','โกรธแล้ว! น้ำล้นสองทาง'],ksnail:['ทหารหมวกเห็ดออกจากปราสาท!','โกรธแล้ว! สปอร์บานเร็วขึ้น'],klion:['พายุหมุน! เดินสวนออกจากกลาง','โกรธแล้ว! ฟ้าผ่าไล่สองคน']});
/* what happens the moment a phase starts */
Object.assign(TKP,{
 kstag(m,p,t){if(p===2)m.bc.b=t+1800;else m.bc.c=t+1200},
 ktort(m,p,t){if(p!==2){m.bc.a=t+1500;return}bossEvent('arm',m.x,m.y,1,14000,m.t,0,0,m.id);const s=R()<.5?-1:1,c=spawnMob(LKST,cl(m.x+s*150,60,WS-60),m.y+40,-2);m.core=c.id;bLater(m,14000,()=>{const c=m.core;m.core=0;if(c&&mobs.has(c))mobs.delete(c)})},
 ksnail(m,p,t){lkSold(m);m.bc.a=t+2500},
 klion(m,p,t){if(p===2)m.bc.b=t+1800;else m.bc.a=t+1200}});
function lkSold(m){let n=0;for(const c of mobs.values())if(c.t===LKSO)n++;if(n)return;for(let i=0;i<3;i++){const a=i*2.09+R();spawnMob(LKSO,cl(m.x+Math.cos(a)*140,60,WS-60),cl(m.y+Math.sin(a)*70,60,WS-60),-2)}}
Object.assign(TKA,{
 kstag(m,t,k,ph,v,pick){const ev=(kd,x,y,r,d,a,L)=>bossEvent(kd,cl(x,50,WS-50),cl(y,50,WS-50),r,d,m.t,a||0,L||0,m.id);
  if(t>m.bc.a){m.bc.a=t+7000*k;const a=bAng(m,v);bTxtAt(m.id,'🌿 รากพุ่ง! หลบเข้าช่องว่าง','#c8f0a0');for(const o of[-.42,0,.42])ev('root',m.x,m.y,30,1500,a+o,460)}
  if(t>m.bc.c){m.bc.c=t+8500*k;for(let i=0;i<(ph>=3?5:3);i++)bLater(m,i*380,()=>{const w=pick();ev('lamp',w.x+(i?(R()-.5)*150:0),w.y+(i?(R()-.5)*70:0),66,1450)})}
  if(ph>=2&&t>m.bc.b){m.bc.b=t+13000*k;m.bc.a=Math.max(m.bc.a,t+3400);ev('quake',m.x,m.y,95,1700,0,300);if(ph>=3)bLater(m,1800,()=>bStag(m,1800))}},
 ktort(m,t,k,ph,v,pick){const ev=(kd,x,y,r,d,a,L)=>bossEvent(kd,cl(x,50,WS-50),cl(y,50,WS-50),r,d,m.t,a||0,L||0,m.id);
  if(m.core&&!mobs.has(m.core)){m.core=0;bossEvent('arm',m.x,m.y,0,0,m.t,0,0,m.id);bStag(m,4000);return}
  if(t>m.bc.a){m.bc.a=t+7500*k;const a=bAng(m,v);bTxtAt(m.id,'🌊 น้ำล้น! ออกด้านข้าง','#a8e8ff');ev('flood',m.x,m.y,62,1600,a,560);if(ph>=3)bLater(m,1300,()=>ev('flood',m.x,m.y,62,1300,a+Math.PI,560))}
  if(t>m.bc.c){m.bc.c=t+9500*k;for(let i=0;i<3;i++){const w=pick();ev('sand',w.x+(i?(R()-.5)*260:0),w.y+(i?(R()-.5)*110:0),76,1500+i*180)}}
  if(ph>=3&&t>m.bc.b){m.bc.b=t+13000*k;m.bc.a=Math.max(m.bc.a,t+4000);ev('stomp',m.x,m.y,165,1700);bLater(m,1800,()=>bStag(m,2200))}},
 ksnail(m,t,k,ph,v,pick){const ev=(kd,x,y,r,d,a,L)=>bossEvent(kd,cl(x,50,WS-50),cl(y,50,WS-50),r,d,m.t,a||0,L||0,m.id);
  if(t>m.bc.a){const z=ph>=3?.72:1;m.bc.a=t+10500*k;bTxtAt(m.id,'🍄 สปอร์บาน! จากในออกนอก','#ffc0e4');ev('spo',m.x,m.y,120,1500*z);bLater(m,1000*z,()=>ev('spor',m.x,m.y,120,1500*z,0,235));bLater(m,2000*z,()=>ev('spor',m.x,m.y,235,1500*z,0,345));if(ph>=2)bLater(m,3600*z,()=>bStag(m,1800))}
  if(t>m.bc.c){m.bc.c=t+9000*k;for(let i=0;i<3;i++){const w=pick();ev('goo',w.x+(i?(R()-.5)*230:0),w.y+(i?(R()-.5)*100:0),72,1300+i*160)}}
  if(ph>=2&&t>m.bc.b){m.bc.b=t+26000;lkSold(m)}},
 klion(m,t,k,ph,v,pick){const ev=(kd,x,y,r,d,a,L)=>bossEvent(kd,cl(x,50,WS-50),cl(y,50,WS-50),r,d,m.t,a||0,L||0,m.id);
  if(t>m.bc.a){m.bc.a=t+8500*k;bTxtAt(m.id,'⚡ ฟ้าผ่าไล่ตาม! ขยับหนีต่อเนื่อง','#c8e4ff');const go=p=>{for(let i=0;i<4;i++)bLater(m,i*430,()=>{const w=pick2(p,pick);ev('bolt',w.x,w.y,64,1050)})};go(v.p);if(ph>=3){const w=pick();if(w.p!==v.p)go(w.p);else bLater(m,2100,()=>go(v.p))}}
  if(t>m.bc.c){m.bc.c=t+12000*k;const w=pick(),x=cl(w.x,60,WS-60),y=cl(w.y,60,WS-60);bTxtAt(m.id,'🦁 กระโจน!','#ffe0b0');ev('leap',x,y,130,1500);m.chg={at:t+1150,x,y,sp:Math.max(700,dist(x,y,m.x,m.y)/.33),stag:0};bLater(m,1560,()=>{m.x=x;m.y=y;m.chg=null;bStag(m,2000)})}
  if(ph>=2&&t>m.bc.b){m.bc.b=t+17000*k;m.bc.a=Math.max(m.bc.a,t+4200);m.bc.c=Math.max(m.bc.c,t+5200);bossEvent('pull',m.x,m.y,0,2800,m.t,0,0,m.id);ev('gale',m.x,m.y,145,2900)}}});
/* how the new blows look and sound */
Object.assign(BFX2,{
 root(v,t,near){for(let u=30;u<v.L;u+=42){const x=v.x+Math.cos(v.a)*u,y=v.y+Math.sin(v.a)*u*.42;bfx.push({k:'spk',x,y,t0:t+u*.7,d:760,c:['#a87a4a','#4a3020']})}VFX('dust',v.x+Math.cos(v.a)*v.L*.6,v.y+Math.sin(v.a)*v.L*.25,0,0,700,{r:70,n:7});sfxAt('hit',v.x,v.y,.8);if(near)shake=Math.max(shake,5)},
 lamp(v,t){VFX('glow',v.x,v.y-14,0,0,700,{r:v.r*1.5,rgb:'255,205,110',a:.8});VFX('motes',v.x,v.y,0,0,1100,{r:v.r,n:14,shape:'spark',rgb:'255,220,130',up:50});VFX('shards',v.x,v.y,0,0,600,{r:v.r,n:8,rgb:'255,230,160',sz:4,grav:1,lift:20});sfxAt('ice',v.x,v.y,.6)},
 flood(v,t,near){bfx.push({k:'trail',x:v.x,y:v.y,a:v.a,L:v.L,t0:t,d:800,c:'150,225,245'});for(let u=80;u<v.L;u+=110)VFX('shards',v.x+Math.cos(v.a)*u,v.y+Math.sin(v.a)*u*.42,0,0,700,{r:60,n:7,rgb:'190,240,255',sz:5,grav:1,lift:34});sfxAt('ice',v.x,v.y,.9);if(near)shake=Math.max(shake,5)},
 goo(v){addFx('ring',v.x,v.y,0,0,600,{r:v.r,c:'#9af0d8'});VFX('motes',v.x,v.y,0,0,1000,{r:v.r,n:14,shape:'spark',rgb:'160,255,225',up:20});sfxAt('ice',v.x,v.y,.4)},
 spo(v){lkSpore(v,v.r)},spor(v){lkSpore(v,v.L)},
 bolt(v,t,near){VFX('lbolt',v.x,v.y,0,0,380,{pal:'elec',h:420});VFX('boom',v.x,v.y-6,0,0,420,{pal:'ice',r:v.r*.8,n:12});sfxAt('zap',v.x,v.y,.9);if(near)shake=Math.max(shake,4)},
 leap(v,t,near){VFX('crack',v.x,v.y,0,0,900,{r:v.r*.7,n:10});VFX('dust',v.x,v.y+6,0,0,900,{r:v.r,n:14});sfxAt('hit',v.x,v.y,1);if(near)shake=Math.max(shake,10)},
 gale(v,t,near){for(let i=0;i<3;i++)addFx('ring',v.x,v.y,0,0,420+i*160,{r:v.r*(.6+i*.25),c:'#e4f4fa'});VFX('motes',v.x,v.y,0,0,900,{r:v.r,n:22,shape:'spark',rgb:'220,240,250',up:90});sfxAt('hit',v.x,v.y,.8);if(near)shake=Math.max(shake,7)}});
function lkSpore(v,r){addFx('ring',v.x,v.y,0,0,650,{r,c:'#ffa8dc'});VFX('motes',v.x,v.y,0,0,1100,{r,n:26,shape:'spark',rgb:'255,180,230',up:30});sfxAt('ice',v.x,v.y,.5)}
/* calm again */
function lkCalm(T,x,y){VFX('motes',x,y-30,0,0,2600,{r:90,n:34,shape:'spark',rgb:'255,240,190',up:70});VFX('glow',x,y-50,0,0,1800,{r:130,rgb:'255,240,200',a:.6});if(me&&dist(me.x,me.y,x,y)<1000)setTimeout(()=>{if(!me)return;bBanner(T.n,'“'+T.say+'”','#fff0c0');logAdd(`<span class="j">${esc(T.n)}: “${esc(T.say)}”</span>`)},900)}
''')
ed('order.txt',[('js/38zzj_new_ach.js\n','js/38zzj_new_ach.js\njs/38zzk_land_keepers.js\n')])
ed('js/38zf_tower.js',[("const TKX={twgate:","const TKP={},BFX2={};/* phase starts and looks of blows added later (38zzk) */\nconst TKX={twgate:")])
ed('js/38zzi_fight_sound.js',[("const fsMat=T=>T&&FSM[T.d]||'body';","const fsMat=T=>T&&FSM[T.d]||'body';")])
ed('js/25_boss_framework.js',[
 ("function bPhase(m,T,p,t){if(TKA[T.bk]){","function bPhase(m,T,p,t){if(TKP[T.bk]){TKP[T.bk](m,p,t);return}if(TKA[T.bk]){"),
 (" if(me&&!me.dead&&bIn(v,me.x,me.y)&&!(T.mv&&v.k==='drain')"," else if(BFX2[v.k])BFX2[v.k](v,t,near);\n if(me&&!me.dead&&bIn(v,me.x,me.y)&&!(T.mv&&v.k==='drain')"),
 ("bTxtAt(mid,'🌀 น้ำวนดูดเข้า! เดินออก','#9fd0ff')","bTxtAt(mid,T.d==='klion'?'🌪️ พายุหมุนดูดเข้า! เดินออก':'🌀 น้ำวนดูดเข้า! เดินออก','#9fd0ff')"),
 ("g.fillStyle=e.ice?'#bfe6ff':'#ece4d6';g.strokeStyle=e.ice?'#5b9fd0':'#6d6255';","g.fillStyle=e.c?e.c[0]:e.ice?'#bfe6ff':'#ece4d6';g.strokeStyle=e.c?e.c[1]:e.ice?'#5b9fd0':'#6d6255';"),
 ("if(v.k==='rock')bfq.push(","if(v.k==='lamp')bfq.push({at:v.at-600,fn:()=>addFx('bolt',v.x,v.y,0,0,600,{c:'#ffd27a'})});if(v.k==='rock')bfq.push("),
])
ed('js/09_player_drops_fx.js',[("if(T.boss){sys(`${T.n}ถูกล้มแล้ว!`);","if(T.boss){sys(T.say?`${T.n}สงบลงแล้ว`:`${T.n}ถูกล้มแล้ว!`);if(T.say)lkCalm(T,x,y);")])
s=open(D+'src/js/27_flight_frame.js',encoding='utf8',newline='').read();i=s.index("e.k==='corpse'&&vis");j=s.index('\n',i);h=s[i:j];m=re.search(r'g\.rotate\(([^;]*)\);',h);assert m,h[:400]
k="g.scale(1+p*.12,1-p*.38);";assert h[m.end():].startswith(k);h=h[:m.start()]+"if(!MT[e.t].say){"+m.group(0)+k[:-1]+"}"+h[m.end()+len(k):];open(D+'src/js/27_flight_frame.js','w',encoding='utf8',newline='').write(s[:i]+h+s[j:])
p=D+'src/js/39_start_news.js';s=open(p,encoding='utf8').read();i=s.find('const NEWS=[');j=s.find("'];",i)
s=s[:j]+"','🦌 บอสใหญ่ใหม่ 4 แมพ: พญากวางพันราก (ป่านิลวัน) เฒ่าเต่าแบกโอเอซิส (ทะเลทราย) นางพญาหอยทากปราสาทเห็ด (ป่าเห็ด) ราชสีห์เมฆคำราม (หุบผาวายุ) พร้อมการ์ด 4 ใบ"+s[j:]
s=s.replace("VER='0.99632'","VER='0.99633'").replace('NEWSN=288','NEWSN=289');open(p,'w',encoding='utf8').write(s)
