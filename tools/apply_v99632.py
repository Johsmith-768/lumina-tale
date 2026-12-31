# v0.99632: each keeper of the trial tower fights in its own way; 12 new achievements; a picture and a text when the link of the game is shared (online/build.py)
import os
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
def ed(f,L,root='src/'):
    p=D+root+f;s=open(p,encoding='utf8',newline='').read()
    for a,b in L:
        assert s.count(a)==1,(f,s.count(a),a[:90]);s=s.replace(a,b)
    open(p,'w',encoding='utf8',newline='').write(s)
ed('js/25_boss_framework.js',[
 ("  if(ph>=3&&t>(m.dkT||0)){m.dkT=t+30000;bossEvent('dark',m.x,m.y,0,20000,m.t,0,0,m.id)}}}\n","  if(ph>=3&&t>(m.dkT||0)){m.dkT=t+30000;bossEvent('dark',m.x,m.y,0,20000,m.t,0,0,m.id)}}\n else if(TKA[T.bk])TKA[T.bk](m,t,k,ph,v,pick)}\n"),
 ("function bPhase(m,T,p,t){","function bPhase(m,T,p,t){if(TKA[T.bk]){const mn=T.mn!=null?T.mn:20;if(p===2){for(let i=0;i<3;i++){const a=i*2.09;spawnMob(mn,m.x+Math.cos(a)*130,m.y+Math.sin(a)*70,-2)}sys(`${T.n} เรียก${MT[mn].n}มาช่วย!`)}else m.bc.a=t+1500;return}\n "),
 ("function bPhTxt(T,p){","function bPhTxt(T,p){if(TKX[T.bk])return TKX[T.bk][p===2?0:1];"),
 ("else if(v.k==='thrust'){bfx.push({k:'trail',x:v.x,y:v.y,a:v.a,L:v.L,t0:t,d:600,c:'170,215,255'});","else if(v.k==='thrust'||v.k==='anchor'){bfx.push({k:'trail',x:v.x,y:v.y,a:v.a,L:v.L,t0:t,d:600,c:v.k==='anchor'?'255,170,90':'170,215,255'});if(v.k==='anchor'){VFX('dust',v.x+Math.cos(v.a)*v.L*.8,v.y+Math.sin(v.a)*v.L*.34,0,0,800,{r:80,n:10});if(near)shake=Math.max(shake,6)}"),
 ("else if(v.k==='bspike'||v.k==='pillar'){","else if(v.k==='bspike'||v.k==='pillar'||v.k==='gwall'){"),
])
ed('js/38zf_tower.js',[("const twK=(o)=>","""/* ---------- v0.99632 the three new keepers have moves of their own (until then all four used the knight's) ----------
   gate: two walls of stone with a safe lane between them · sand under the feet · the ring that is safe close to it, from the third phase followed by a stomp
   furnace: the anchor hammer leaves a burning lane · pulls everybody towards its fire, then blows · fire in front, from the third phase behind too
   sovereign: a cross of light, then the cross between · stars in a row after a player · moon phases: ring, middle, ring */
Object.assign(BZK,{gwall:{s:'l',m:1.7,c:'235,170,90'},anchor:{s:'l',m:2,c:'255,120,50'}});
const TKX={twgate:['ประตูหมุน! ยืนชิดตัวจึงรอด','โกรธแล้ว! หมุนเสร็จกระทืบต่อ'],twfurn:['เตาเดือด! พื้นลุกเป็นวง หาช่องว่าง','โกรธแล้ว! พ่นไฟหน้าและหลัง'],twstar:['จันทร์เปลี่ยนดวง! สลับเข้าออกให้ทัน','โกรธแล้ว! ดาวไล่ล่าสองคน']};
const TKA={
 twgate(m,t,k,ph,v,pick){
  if(t>m.bc.a){m.bc.a=t+7500*k;const a=bAng(m,v),o=78;bTxtAt(m.id,'🚪 กำแพงคู่! ยืนตรงกลาง','#ffd9a0');for(const s of[-1,1])bossEvent('gwall',m.x-Math.sin(a)*o*s,m.y+Math.cos(a)*o*s*.42,46,1500,m.t,a,520,m.id)}
  if(t>m.bc.c){m.bc.c=t+10000*k;for(let i=0;i<3;i++){const w=pick();bossEvent('sand',cl(w.x+(i?(R()-.5)*260:0),60,WS-60),cl(w.y+(i?(R()-.5)*110:0),60,WS-60),80,1400+i*200,m.t,0,0,m.id)}}
  if(ph>=2&&t>m.bc.b){m.bc.b=t+12000*k;m.bc.a=Math.max(m.bc.a,t+(ph>=3?4200:2600));bossEvent('quake',m.x,m.y,95,1600,m.t,0,320,m.id);if(ph>=3)bLater(m,1700,()=>{bossEvent('stomp',m.x,m.y,150,1300,m.t,0,0,m.id);bLater(m,1350,()=>bStag(m,2200))})}},
 twfurn(m,t,k,ph,v,pick){
  if(t>m.bc.a){m.bc.a=t+7000*k;const a=bAng(m,v),L=cl(Math.hypot(v.x-m.x,(v.y-m.y)/.42)+90,260,520);bTxtAt(m.id,'⚓ ค้อนสมอ! พื้นตามรอยจะลุก','#ffb070');bossEvent('anchor',m.x,m.y,50,1300,m.t,a,L,m.id);for(let i=1;i<=3;i++)bossEvent('lava',cl(m.x+Math.cos(a)*L*i/3.2,60,WS-60),cl(m.y+Math.sin(a)*L*i/3.2*.42,60,WS-60),62,1900+i*130,m.t,0,0,m.id);
   if(ph>=3)bLater(m,2700,()=>{const b=bAng(m,pick());for(const o of[0,Math.PI])bossEvent('fcone',m.x,m.y,30,1300,m.t,b+o,330,m.id)})}
  if(t>m.bc.c){m.bc.c=t+15000*k;m.bc.a=Math.max(m.bc.a,t+4600);bossEvent('pull',m.x,m.y,0,2600,m.t,0,0,m.id);bossEvent('slam',m.x,m.y,165,2700,m.t,0,0,m.id);bLater(m,2750,()=>bStag(m,1800))}
  if(ph>=2&&t>m.bc.b){m.bc.b=t+13000*k;const g0=R()*8|0;for(let i=0;i<8;i++){if(i===g0||i===(g0+1)%8)continue;const a=i/8*6.283;bossEvent('lava',cl(m.x+Math.cos(a)*225,60,WS-60),cl(m.y+Math.sin(a)*225*.42,60,WS-60),88,1500+i*60,m.t,0,0,m.id)}}},
 twstar(m,t,k,ph,v,pick){
  if(t>m.bc.a){m.bc.a=t+8500*k;const a=bAng(m,v);bTxtAt(m.id,'✨ กางเขนแสง! ก้าวเข้าช่องว่าง','#ffe9b0');const X=q=>{for(let i=0;i<4;i++)bossEvent('beam',m.x,m.y,42,1300,m.t,a+i*1.5708+q*.7854,560,m.id)};X(0);bLater(m,1350,()=>X(1))}
  if(t>m.bc.c){m.bc.c=t+10000*k;const go=w0=>{for(let i=0;i<5;i++)bLater(m,i*420,()=>{const w=pick2(w0,pick);bossEvent('star',cl(w.x,60,WS-60),cl(w.y,60,WS-60),78,1150,m.t,0,0,m.id)})};go(v.p);if(ph>=3)go(pick().p)}
  if(ph>=2&&t>m.bc.b){m.bc.b=t+15000*k;m.bc.a=Math.max(m.bc.a,t+5200);bossEvent('waver',m.x,m.y,130,1500,m.t,0,360,m.id);bLater(m,1300,()=>bossEvent('star',m.x,m.y,170,1400,m.t,0,0,m.id));bLater(m,2700,()=>bossEvent('waver',m.x,m.y,130,1300,m.t,0,360,m.id));bLater(m,4100,()=>bStag(m,1800))}}};
/* where that player is now (or anybody near, when he has left) */
const pick2=(p,pick)=>livePos2().find(a=>a.p===p)||pick();
const livePos2=()=>{const L=[];if(me&&!me.dead)L.push({x:me.x,y:me.y,p:my6()});for(const[k,o]of others)if(!o.p.dead)L.push({x:+o.p.x,y:+o.p.y,p:k.slice(0,6)});return L};
const twK=(o)=>""")])
s=open(D+'src/js/38zf_tower.js',encoding='utf8',newline='').read()
for n,k in(('TWB1','twgate'),('TWB3','twfurn'),('TWB4','twstar')):
    a="dv:'%s',"%k;assert s.count(a)==1;s=s.replace(a,a+"bk:'%s',"%k)
open(D+'src/js/38zf_tower.js','w',encoding='utf8',newline='').write(s)
# --- achievements: things added since v0.9.45 that had none. Quiet ones: nothing daily, nothing that needs luck alone
ed('js/09_player_drops_fx.js',[("cnt('k');if(T.boss){","cnt('k');if(T.mini)cnt('mini');if(T.boss){")])
ed('js/38zn_market.js',[("เข้ากระเป๋าตลาดแล้ว`;sfx('pick')}","เข้ากระเป๋าตลาดแล้ว`;sfx('pick');cnt('mks')}")])
open(D+'src/js/38zzj_new_ach.js','w',encoding='utf8').write(r'''/* ---------- v0.99632 achievements for what came later: map, tales, townsfolk, pets, builds, tower levels, guild, market ---------- */
{const PL=['forest','desert','dungeon','mushwood','cathedral','icecastle','canyon','volcano','abyss','starfall','mfactory'],len=o=>o&&typeof o==='object'?Object.keys(o).length:0;
ACH.push(
 ['map11','นักสำรวจแผนที่','ไปถึงครบทั้ง 11 ดินแดน',p=>[PL.filter(k=>(p.vis||[]).includes(k)).length,11]],
 ['tale1','ผู้ฟังนิทาน','ฟังนิทานจากช่างทำผมจนจบเรื่อง',p=>[(p.tal|0)&1,1]],
 ['side8','ผู้ตามรอยดาว','จบเรื่องราวหลังบทที่ 8',p=>[Math.min(5,p.sx|0),5]],
 ['nc5','มิตรของชาวเมือง','ได้การ์ดมิตรภาพ 5 ใบ',p=>[len(p.nc&&p.nc.h),5]],
 ['nc15','คนที่ทุกบ้านรู้จัก','ได้การ์ดมิตรภาพ 15 ใบ',p=>[len(p.nc&&p.nc.h),15]],
 ['pdex','สมุดสัตว์เลี้ยงเต็มเล่ม','เคยเลี้ยงสัตว์ครบทุกชนิด',p=>[Object.keys(PETS).filter(d=>p.pdex&&p.pdex[d]).length,Object.keys(PETS).length]],
 ['fork1','ผู้เลือกเส้นทาง','เลือกทางแยกสกิลเป็นครั้งแรก',p=>[Math.min(1,len(p.fk)),1]],
 ['lim2','เหนือขีดสุด','เปิดพลังขีดสุดพร้อมกัน 2 อย่าง',p=>[(p.lim||[]).length,2]],
 ['tw4','ผู้ยืนบนบัลลังก์ดารา','พิชิตหอคอยบททดสอบ ขั้น 4',p=>[(p.cn.twc|0)>>3&1,1]],
 ['mini50','ผู้ปราบจ่าฝูง','ร่วมล้มมินิบอส 50 ตัว',p=>[p.cn.mini|0,50]],
 ['guild','ใต้ธงเดียวกัน','เป็นสมาชิกกิลด์',p=>[p.gd?1:0,1]],
 ['mkt5','ผู้ค้าแห่งตลาดกลาง','รับเงินจากของที่ขายในตลาด 5 ครั้ง',p=>[p.cn.mks|0,5]]);
for(const a of ACH)ACHM[a[0]]=a}
''')
ed('order.txt',[('js/38zzi_world_map.js\n','js/38zzi_world_map.js\njs/38zzj_new_ach.js\n')])
p=D+'src/js/39_start_news.js';s=open(p,encoding='utf8').read();i=s.find('const NEWS=[');j=s.find("'];",i)
NEW=['🏰 ผู้เฝ้าหอคอยบททดสอบมีท่าของตัวเองแล้ว ทั้งประตูหิน แม่ทัพเตาเพลิง และจอมราชันดารา','🏅 ความสำเร็จและฉายาใหม่ 12 อัน จากแผนที่ นิทาน การ์ดมิตรภาพ สัตว์เลี้ยง กิลด์ และตลาด']
s=s[:j]+''.join("','"+n for n in NEW)+s[j:]
s=s.replace("VER='0.99631'","VER='0.99632'").replace('NEWSN=286','NEWSN=288');open(p,'w',encoding='utf8').write(s)
