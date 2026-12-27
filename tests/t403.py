# v0.99604 fair boss rules: who took part, more than 8, the fallen, supports, kept boss times, world boss once an hour, HP unchanged
import asyncio,sys
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ok=n=0
    def T(t,c,x=''):
      nonlocal ok,n;n+=1;ok+=bool(c);print('OK  ' if c else 'FAIL',t,'' if c else x)
    ctx=await b.new_context(viewport={'width':360,'height':748},locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-lang','th')");await ctx.add_init_script(path='/tmp/fake3.js')
    mk=lambda P:(lambda q:P.evaluate("s=>__g['(('+s+'))']",q))
    A=await page(ctx,e,'A',sv('ลูน่า','rk',120,'main',[],900000,42));EA=mk(A);await EA("(me.tut=9,me.god=1,0)")
    # --- alone: rules on the host, with made-up neighbours
    await EA("(warping=false,warp('volcano',1300,900),0)");await A.wait_for_timeout(2500)
    T('a boss I hit: I am in',(await EA("(()=>{mobs.clear();filled=true;const m=spawnMob(BOSS.t,me.x+60,me.y,-1);window.K_=0;const hp=m.hp;hostHit(m.id,500,my6());return[hp,MT[m.t].hp,bTook(m,my6()),bTook(m,'nobody')]})()"))==[1800000,1800000,True,False])
    r=await EA("""(()=>{const out=[];const o0=[...others];const mkO=(k,dead,x)=>others.set(k,{p:{n:k,c:'kn',lv:100,x:x==null?me.x:x,y:me.y,dead:dead?1:0,hp:dead?0:100,mhp:100,jt:9e15},lu:now()+1e7,s:{},rx:me.x,ry:me.y});
      for(let i=0;i<14;i++)mkO('h'+String(i).padStart(5,'0')+'xx',0);mkO('idle00xx',0);mkO('dead00xx',1);mkO('heal00xx',0);mkO('buff00xx',0);mkO('old000xx',0);mkO('strong0x',0);mkO('far000xx',0,me.x+1500>WS?me.x-1200:me.x+1200);
      mobs.clear();kills.length=0;const m=spawnMob(BOSS.t,me.x+60,me.y,-1);for(let i=0;i<14;i++)hostHit(m.id,10,'h'+String(i).padStart(5,'0'));for(const k of['dead00','old000','strong','far000'])hostHit(m.id,k==='strong'?50000:10,k);
      bSup('heal00','h00001');bSup('buff00','idle00');m.pt.dead00[0]-=100000;m.pt.old000[0]-=100000;m.pt.strong[0]-=100000;m.hp=1;hostHit(m.id,10,'h00000');const k=kills[kills.length-1];const ps=k[4];for(const[q]of[...others])if(!o0.some(z=>z[0]===q))others.delete(q);return[ps.filter(x=>/^h0/.test(x)).length,ps.includes('idle00'),ps.includes('dead00'),ps.includes('heal00'),ps.includes('buff00'),ps.includes('old000'),ps.includes('strong'),ps.includes('far000'),ps.includes(my6())]})()""")
    T('14 fighters all get it (more than 8)',r[0]==14,r);T('someone who only stands there does not',not r[1],r);T('the fallen fighter does',r[2],r);T('the healer of a fighter does, the healer of an idle one not',r[3] and not r[4],r);T('one hit long ago is not enough, 1% of the HP is',not r[5] and r[6],r);T('too far away: no',not r[7],r);T('the host who did nothing: no',not r[8],r)
    # ordinary and mini monsters as before
    r=await EA("(()=>{mobs.clear();const i=MINI.volcano.t,m=spawnMob(i,me.x+50,me.y,-2);m.hp=1;hostHit(m.id,10,'someon');return kills[kills.length-1][4].includes(my6())})()");T('mini boss: shared by who is near, as before',r)
    r=await EA("(()=>{mobs.clear();const m=spawnMob(BOSS.t,me.x+60,me.y,-1);hostHit(m.id,500,my6());m.tg='';for(let i=0;i<200&&m.pt;i++){m.tg='';me.hid=now()+1e5;hostTick(1)}me.hid=0;const c=!m.pt&&!m.dm&&m.hp===mxh(m);mobs.clear();return c})()");T('boss healed up again: the old deeds are forgotten',r)
    # reward while lying there
    r=await EA("""(()=>{gi.length=0;me.lv=100;me.exp=0;const q=me.inv.reduce((a,x)=>a+x.q,0);me.dead=true;me.hp=0;const m=spawnMob(BOSS.t,me.x+60,me.y,-1);bPart(m,my6(),0);const e0=me.exp;m.hp=1;hostHit(m.id,10,'other0');const r=[me.inv.reduce((a,x)=>a+x.q,0)-q,gi.length,me.exp!==e0||me.lv>100,me.hp,me.dead];me.dead=false;me.hp=der(me).mhp;return r})()""")
    T('lying there: EXP and items straight into the bag, still down',r[0]>=2 and r[1]==0 and r[2] and r[3]==0 and r[4],r)
    # time of the next boss
    r=await EA("(()=>{const a=bossAt-now();bTKeep();return[a,BTM.volcano-Date.now()]})()");T('killed: 10 minutes, remembered',all(590000<x<=600500 for x in r),r)
    await EA("(warping=false,warp('starfall',1300,900),0)");await A.wait_for_timeout(2500);await EA("(warping=false,warp('volcano',1300,900),0)");await A.wait_for_timeout(2500)
    r=await EA("(hostTick(.01),bossAt-now())");T('left and came back: still counting (was 3 minutes)',570000<r<598000,r)
    r=await EA("(()=>{BTM.volcano=Date.now()-5000;bossAt=0;hostTick(.01);const a=bossAt-now();delete BTM.volcano;bossAt=0;hostTick(.01);return[a,bossAt-now()]})()");T('due already: a minute; never been here: as always',59000<r[0]<=60000 and 179000<r[1]<=180000,r)
    # world boss
    await EA("(warping=false,warp('field',1600,2300),0)");await A.wait_for_timeout(2500)
    r=await EA("""(()=>{const h=Math.floor(Date.now()/36e5),D=Date.now;Date.now=()=>h*36e5+32*6e4;try{WBK={};me.wbh=0;mobs.clear();filled=true;const has=()=>[...mobs.values()].find(m=>m.t===WBT),ch=()=>(me.inv.find(x=>x.id==='wbox')||{q:0}).q,o=[];const c0=ch();wbHost();o.push(!!has());mobs.clear();wbHost();o.push(!!has());let m=has();m.x=m.rx=me.x;m.y=m.ry=me.y;m.hp=1;hostHit(m.id,10,my6());o.push(ch()-c0);wbHost();o.push(!!has());const c=me.code;me.code='other';wbHost();o.push(!!has());m=has();m.x=m.rx=me.x;m.y=m.ry=me.y;m.hp=1;hostHit(m.id,10,my6());o.push(ch()-c0);me.code=c;WBK=JSON.parse(localStorage.getItem('lumina-wbk'));o.push(ser().wbh===h);Date.now=()=>(h+1)*36e5+32*6e4;wbHost();o.push(!!has());return o}finally{Date.now=D;mobs.clear()}})()""")
    T('world boss: comes; comes again if it only got lost; chest + hero chest; not again this hour; another room has its own; no more chests; saved; next hour again',r==[True,True,2,False,True,2,True,True],r)
    # --- two players for real
    C2=await b.new_context(viewport={'width':360,'height':748},locale='th-TH');await A.close()
    A=await page(ctx,e,'A',sv('ลูน่า','rk',120,'main',[],900000,42));EA=mk(A);await EA("(me.tut=9,me.god=1,0)");B=await page(ctx,e,'B',sv('ฮีล','ab',100,'main',[],900000,42));EB=mk(B);await EB("(me.tut=9,me.god=1,0)")
    for E in(EA,EB):await E("(warping=false,warp('volcano',1300,900),0)")
    await A.wait_for_timeout(4000);print('   others',await EA("others.size"),await EB("others.size"),'host',await EA("isHost()"),await EB("isHost()"))
    H,G,PH=(EA,EB,B) if await EA("isHost()") else (EB,EA,A)
    sp="(()=>{mobs.clear();me.x=me.tx=1300;me.y=me.ty=900;const m=spawnMob(BOSS.t,1360,900,-1);window.BM=m;return m.id})()"
    await G("(me.x=me.tx=1250,me.y=me.ty=900,0)");await H(sp);await A.wait_for_timeout(700)
    k0=await G("me.cn.b|0");await H("(()=>{const m=window.BM;m.hp=1;hostHit(m.id,10,my6());return 0})()");await A.wait_for_timeout(900)
    T('real room, the other only stands there: nothing',await G("me.cn.b|0")==k0);print('   ',await PH.evaluate("(document.getElementById('toast')||{}).textContent"))
    await H(sp);await A.wait_for_timeout(700);await H("(hostHit(window.BM.id,10,my6()),0)");await G("(party('heal',50,0),0)");await A.wait_for_timeout(700)
    r=await H("Object.keys(window.BM.pt||{}).length");await H("(()=>{const m=window.BM;m.hp=1;hostHit(m.id,10,my6());return 0})()");await A.wait_for_timeout(900);T('real room, the healer gets it',await G("me.cn.b|0")==k0+1,[r,k0,await G("me.cn.b|0")])
    r=[await H("bossAt-now()"),await G("bossAt-now()")];await G("(bTKeep(),0)");T('both know the time of the next boss',all(560000<x<=600500 for x in r),r)
    pe=[await A.evaluate("window.__perr.length"),await B.evaluate("window.__perr.length")];T('no message too large',pe==[0,0],pe)
    T('no page errors',not e,e[:2]);print(f'{ok}/{n}');await b.close()
asyncio.run(m())
