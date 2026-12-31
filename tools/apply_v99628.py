# v0.99628: the target stays while walking with the joystick and is easier to tap; the owner's button asks again; no poses made where nobody fights; character list paints in steps
import os,glob
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
def ed(f,L,root='src/'):
    p=D+root+f;s=open(p,encoding='utf8',newline='').read()
    for a,b in L:
        assert s.count(a)==1,(f,s.count(a),a[:90]);s=s.replace(a,b)
    open(p,'w',encoding='utf8',newline='').write(s)
# --- target
ed('js/32b_joystick.js',[
 ("if(!JS.on){if(L<12)return false;","if(!JS.on){if(L<(JS.hit?26:12))return false;/* v0.99628: a finger that slips a little on a monster still means the monster */"),
 ("me.at=0;me.lk=0;me.npc=null;","/* v0.99628: the target stays, only the attack waits (like walking with the keys) */if(me.at)me.lk=1;me.npc=null;"),
 ("if(JS.tg&&mobs.has(JS.tg)){me.at=JS.tg;me.lk=0}}","if(JS.tg&&mobs.has(JS.tg)&&me.at===JS.tg)me.lk=0}"),
 ("if(me.at){JS.tg=me.at;me.at=0}me.tx=","if(me.at&&!me.lk){JS.tg=me.at;me.lk=1}me.tx=")])
ed('js/32_input_pets_vending.js',[
 (" if(dist(p.x,p.y,me.x,me.y-26)<20&&!me.at&&!me.cast){"," /* v0.99628: a tap on the body of a monster is for the monster, also with loot, a friend or me beside it, unless that is nearer to the finger */\n let best=null,bd=1e9,bo0=1e9;for(const m of mobs.values()){const T=MT[m.t],d=dist(p.x,p.y,m.rx,m.ry-T.r*(T.boss?2:1));if(d<T.r*(T.boss?2.2:1)+30&&d<bd){bd=d;best=m;bo0=d<=T.r*(T.boss?1.6:1)+8?d:1e9}}\n if(dist(p.x,p.y,me.x,me.y-26)<Math.min(20,bo0)&&!me.at&&!me.cast){"),
 (" {let bo=null,bd3=30;"," {let bo=null,bd3=Math.min(30,bo0);"),
 ("{let bi=null,bd2=24;","{let bi=null,bd2=Math.min(24,bo0);"),
 (" let best=null,bd=1e9;for(const m of mobs.values()){const T=MT[m.t],d=dist(p.x,p.y,m.rx,m.ry-T.r*(T.boss?2:1));if(d<T.r*(T.boss?2.2:1)+30&&d<bd){bd=d;best=m}}\n if(best){"," if(best){if(JS&&JS.id===e.pointerId&&!JS.on)JS.hit=1;")])
ed('js/10_combat.js',[('else if(d>rng){me.tx=m.rx;me.ty=m.ry}else{me.tx=me.x;me.ty=me.y;me.f=m.rx<me.x?-1:1;\n   if(me.pend)','else if(d>rng){if(!(JS&&JS.on)){me.tx=m.rx;me.ty=m.ry}}else{me.tx=me.x;me.ty=me.y;me.f=m.rx<me.x?-1:1;\n   if(me.pend)')])
# --- owner
ed('js/05_state_maps_save.js',[
 ("try{cloud.gm=(await Promise.race([Promise.resolve(user.isOwner()),late(5000)]))===true}catch(e){}","await gmAsk(user,5000);"),
 ("async function cloudLoad(){","""/* v0.99628: "is this the owner's account?" was asked once; a slow or broken line hid the owner's buttons for the whole visit. Now it is asked again until there is a real answer */
async function gmAsk(user,ms){let r=null;try{r=await Promise.race([Promise.resolve(user.isOwner()),new Promise(f=>setTimeout(()=>f(null),ms))])}catch(e){}
 if(typeof r==='boolean'){const was=!!cloud.gm;cloud.gm=r;if(was!==r&&cloud.ready){if(!me)renderSlots();else{hudT=0;if(r)toast('🛠️ เครื่องมือเจ้าของเกมพร้อมแล้ว')}}return}
 cloud.gmN=(cloud.gmN|0)+1;if(cloud.gmN<40)setTimeout(()=>gmAsk(user,12000),Math.min(30000,2000*cloud.gmN))}
async function cloudLoad(){""")])
ed('fbshim.js',[("catch(e){ownerUid=''}}return!!ownerUid","catch(e){throw e}}return!!ownerUid")],'online/')
# --- poses
ed('js/16_hud_dialog_draw.js',[
 ("/* near monsters at once; in a quiet place or a town after 3 s of standing */if(!HWI&&(!mobs.size||TOWN&&Math.hypot(me.x-TOWN.x,me.y-TOWN.y)<420)&&!(t-HWS>3000)){HWT=t+400;return}",
  "/* v0.99628: only where monsters are (v0.99626 also did it on the mountain top: a hundred small jerks while enjoying the view); in a town after 3 s of standing */if(!mobs.size||!HWI&&TOWN&&Math.hypot(me.x-TOWN.x,me.y-TOWN.y)<420&&!(t-HWS>3000)){HWT=t+400;return}")])
# --- character list: on a slow phone one picture took .3-.5 s and they came one right after the other for 14 s
ed('js/38zh_start.js',[
 ("if(L<n+P&&(!L&&SXB<1||","if(L<n+P&&!(E.c>40&&performance.now()-E.p<Math.min(900,E.c*2.5))&&(!L&&SXB<1||"),
 ("const G=g;g=v.getContext('2d');g.setTransform(S,0,0,S,-B[0]*S,-B[1]*S);try{drawChar(c,","const G=g,p0=performance.now();g=v.getContext('2d');g.setTransform(S,0,0,S,-B[0]*S,-B[1]*S);try{drawChar(c,"),
 ("E.f.push(w);E.b=t;","E.f.push(w);E.p=performance.now();E.c=E.p-p0;if(E.c>120&&!E.lo){E.lo=1;E.S*=.7}/* slow phone: wait between the pictures and paint the rest smaller */E.b=t;")])
NEW=['🎯 เดินด้วยจอยแล้วเป้าไม่หลุด และแตะมอนติดง่ายขึ้น แม้มีของตกหรือเพื่อนยืนอยู่ใกล้','🔧 ปุ่มเจ้าของเกมไม่หายเมื่อเน็ตช้า ยอดเขาไม่กระตุก และหน้าเลือกตัวลื่นขึ้น']
p=D+'src/js/39_start_news.js';s=open(p,encoding='utf8').read();i=s.find('const NEWS=[');j=s.find("'];",i);open(p,'w',encoding='utf8').write(s[:j]+''.join("','"+n for n in NEW)+s[j:])
v=c=0
for f in glob.glob(D+'src/**/*.*',recursive=True):
    if not f.endswith(('.js','.html','.json')):continue
    s=open(f,encoding='utf8',newline='').read();t=s.replace("VER='0.99627'","VER='0.99628'").replace('NEWSN=281','NEWSN=283')
    if t!=s:v+=s.count("VER='0.99627'");c+=s.count('NEWSN=281');open(f,'w',encoding='utf8',newline='').write(t)
print('ver',v,'news',c)
# --- the tale's tlOpen hid the trade ledger's tlOpen (trades did nothing in v0.99627): renamed to taleOpen in 38zzd2_tale.js and t424
