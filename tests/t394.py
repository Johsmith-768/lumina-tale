"""v0.9.9952: round map top right."""
import asyncio,sys
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
ok=n=0
def T(c,m):
  global ok,n;n+=1;ok+=bool(c);print('ok ' if c else 'BAD',m)
RC="(s=>{const e=document.querySelector(s);if(!e||e.hidden)return null;const r=e.getBoundingClientRect();return r.height?[r.left,r.top,r.right,r.bottom].map(x=>Math.round(x)):null})"
hit=lambda a,b:a and b and a[0]<b[2]-1 and b[0]<a[2]-1 and a[1]<b[3]-1 and b[1]<a[3]-1
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();h.U='http://localhost:8765/dbg.html';e=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=2);await ctx.add_init_script("localStorage.setItem('lumina-lang','th')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,e,'A',sv('ลูน่า','rk',120,'main',[],900000,70));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);await E("(me.tut=9,me.god=1,warp('starfall',1300,1100),0)");await A.wait_for_timeout(6000)
    r=await E("(()=>{bossAt=now()+225000;mmBoss(now());return[$('#mmt').hidden,$('#mmtx').textContent,+$('#mmr').style.strokeDashoffset]})()");T(not r[0] and r[1]=='3:45' and 70<r[2]<77,'waiting: time and three quarters of the ring %s'%r)
    r=await E("(()=>{spawnMob(BOSS.t,BOSS.x,BOSS.y,-1);let m=[...mobs.values()].find(m=>MT[m.t].boss);m.hp=mxh(m)*.5;mmBoss(now());const o=[$('#mmtx').textContent,$('#mmt').classList.contains('al'),$('#mmr').getAttribute('stroke'),Math.round(+$('#mmr').style.strokeDashoffset)];m.dead=true;mobs.delete(m.id);mmBoss(now());return o})()");T(r[0]=='50%' and r[1] and r[2]=='#ff5a4a' and 146<=r[3]<=149,'boss there: its HP, red %s'%r)
    T(await E("(()=>{const l=me.lv;me.lv=1;const a=mmBossOk();me.lv=l;return!a&&mmBossOk()})()"),'far too strong a boss is not shown')
    # player in the middle; places outside sit on the rim
    PX="(()=>{const q=$('#mm').getContext('2d');mmDraw(now());return p=>[...q.getImageData(p[0],p[1],1,1).data].slice(0,3)})()"
    r=await E("(()=>{const q=$('#mm').getContext('2d');others.clear();mobs.clear();me.x=me.tx=1300;me.y=me.ty=1500;MMV.id='';mmDraw(now());const px=(a,b)=>[...q.getImageData(a,b,1,1).data].slice(0,3);const P=MAP.portals[0],N=270,l=Math.hypot(P.x-me.x,P.y-me.y),R=N/2-15;return[px(135,135),px(Math.round(135+(P.x-me.x)/l*R),Math.round(135+(P.y-me.y)/l*R)),l*(N/2/950)>R]})()");T(r[0]==[255,255,255] and (not r[2] or r[1][2]>240 and r[1][0]<140),'player in the middle, far portal on the rim %s'%r)
    r=await E("(()=>{me.x=60;me.y=60;MMV.id='';mmDraw(now());const q=$('#mm').getContext('2d');return[...q.getImageData(40,40,1,1).data].slice(0,3)})()");T(r==[16,22,44],'outside the map is dark')
    r=await E("(()=>{MMV.id='';me.x=500;me.y=500;mmDraw(0);me.x=600;mmDraw(0);const a=MMV.a;me.y=600;mmDraw(0);return[a,MMV.a]})()");T(abs(r[0]-1.5708)<.01 and abs(r[1]-3.1416)<.01,'the arrow points where we walk %s'%r)
    t=await E("(()=>{for(let i=0;i<30;i++)spawnMob(BANDS[0].t[0][0],200+i*70,900,0);const t=performance.now();for(let i=0;i<200;i++)mmDraw(i);return(performance.now()-t)/200})()");T(t<1.5,'cheap to draw: %.2f ms'%t)
    # layout in three sizes and a narrow phone
    for w in(360,320,430):
      await A.set_viewport_size({'width':w,'height':748})
      for uz in(0,1,2):
        await E("(uzSet(%d),mmBtn('nyI','gift','ev','x',nyUI).hidden=false,mmBtn('mlI','mail','ml','x',mailUI).hidden=false,0)"%uz);await A.wait_for_timeout(250);r=await A.evaluate("()=>['#info .cap .trk','#mmw','#nyI','#mlI','#pchip','#net'].map(%s)"%RC)
        T(not hit(r[0],r[1]) and all(q and not hit(r[0],q) and q[2]<=w+1 for q in r[2:4]) and not hit(r[2],r[3]) and not hit(r[2],r[5]) and not hit(r[3],r[5]) and(not r[4] or not hit(r[4],r[2]) and not hit(r[4],r[3])) and r[5][2]<=w,'%d wide, size %d: nothing on top of another %s'%(w,uz,r))
    await A.set_viewport_size({'width':360,'height':748});await E("(uzSet(1),0)")
    r=await E("(()=>{const o=[];for(const M of Object.values(MAPS)){const k=MAP;MAP=M;updNet();const r=$('#net').getBoundingClientRect();if(r.right>innerWidth||r.left<200)o.push(M.id+' '+Math.round(r.left)+'-'+Math.round(r.right));MAP=k}updNet();return o})()");T(not r,'every map name fits %s'%r)
    await A.evaluate("()=>{if(!document.querySelector('#mm').classList.contains('big'))__g.WM.pass=1;document.querySelector('#mm').click();__g.WM.pass=0}");await A.wait_for_timeout(300);r=await A.evaluate("()=>[document.querySelector('#mm').width,%s('#mm'),getComputedStyle(document.querySelector('#mmo')).display]"%RC);T(r[0]==720 and r[1][2]-r[1][0]>300 and r[2]=='none','tap: whole map, big %s'%r);await A.evaluate("()=>{if(!document.querySelector('#mm').classList.contains('big'))__g.WM.pass=1;document.querySelector('#mm').click();__g.WM.pass=0}");await A.wait_for_timeout(300);T(await E("$('#mm').width")==270,'tap again: small')
    # buttons
    await E("(()=>{nyBar();mailBar();return 0})()");T(await E("$('#nyI').hidden===!nyCan()"),'event button only while a gift waits')
    if await E("!$('#mlI').hidden"):
      await A.click('#mlI');await A.wait_for_timeout(300);T(await E("!$('#dlg').hidden"),'envelope opens the letters');await E("(closeDlg(),0)")
    r=await E("(()=>{lobOthers.clear();partyOpen=false;online=true;updNet();const a=$('#pchip').hidden;lobOthers.set('q',{p:{n:'มะลิ',hp:10,mhp:100,lv:5,c:'pr',map:'field'}});updNet();return[a,$('#pchip').hidden,$('#pchip').innerText]})()");T(r[0] and not r[1] and '2' in r[2],'party line only with a party %s'%r)
    await E("(others.set('q',{p:{n:'มะลิ',hp:10,mhp:100,x:me.x,y:me.y,c:'pr'},rx:me.x,ry:me.y,sn:[]}),hudT=0,hud(),0)");T(await E("!!document.querySelector('.pb.lo')&&!document.querySelector('.pb.far')"),'a friend low on HP: red bar')
    T(not e,'no errors %s'%e[:2]);await b.close();print(f'{ok}/{n}')
asyncio.run(m())
