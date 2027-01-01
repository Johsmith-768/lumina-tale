# v0.99606 two moves for every mini boss (host rules run by hand on a fake clock step), damage, helpers, levelling
import asyncio,sys
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
KA=dict(wolf='thrust',bear='stomp',worm='dive',gen='sweep',shroom='spore',iwolf='pillar',bishop='doom',arma='roll',salam='fcone',mer='tidal',hunt='thrust',drone='beam')
KB=dict(bear='quake',worm='sand',gen='arm',iwolf='pillar',arma='roll',salam='lava',mer='whirl',hunt='meteor',drone='meteor')
Q=lambda k:.7 if k=='field' else .62 # v0.99653 the village is a square: .62 of the field is inside it
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ok=n=0
    def T(t,c,x=''):
      nonlocal ok,n;n+=1;ok+=bool(c);print('OK  ' if c else 'FAIL',t,'' if c else x)
    ctx=await b.new_context(viewport={'width':360,'height':748},locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-lang','th')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,e,'A',sv('ลูน่า','rk',120,'main',[],900000,42));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);await E("(me.tut=9,me.god=0,AUTORT=false,0)")
    maps=['field','forest','desert','dungeon','mushwood','icecastle','cathedral','canyon','volcano','abyss','starfall','mfactory'];lv=dict(zip(maps,[18,25,30,32,45,47,60,69,75,95,115,125]))
    await E("(()=>{const f=bossEvent;window.EV_=[];bossEvent=function(...a){EV_.push([a[0],now(),a[4]]);return f.apply(this,a)};window.HU_=[];const h=hurtMe;hurtMe=function(d,T,m){if(m==null&&T&&T.mv)HU_.push(d);me.hp=der(me).mhp};window.hTick=hostTick;return 0})()")
    for mp in maps:
      await E(f"(warping=false,warp('{mp}',MAPS['{mp}'].ws*{Q(mp)},MAPS['{mp}'].ws*{Q(mp)}),0)");await A.wait_for_timeout(2200)
      k=await E(f"(()=>{{const c=MNK[MAP.id];mobs.clear();filled=true;spawnT=BANDS.map(()=>1e12);bossAt=1e12;miniAt=1e12;closeDlg();me.dead=false;me.at=0;me.x=me.tx=WS*{Q(mp)};me.y=me.ty=WS*{Q(mp)};me.hp=der(me).mhp;const m=spawnMob(MINI[MAP.id].t,me.x+70,me.y,-2);m.tg=my6();m.hp=mxh(m)*.9;window.MB=m;EV_.length=0;HU_.length=0;return c[0]}})()")
      await A.wait_for_timeout(6200);await A.screenshot(path=f'/tmp/o/mini_{mp}_a.png');r=await A.evaluate("EV_.map(x=>x[0])");w=await A.evaluate("(EV_.find(x=>x[2]>0)||[])[2]")
      ha=await A.evaluate("HU_.slice()");await E("(EV_.length=0,HU_.length=0,me.x=me.tx=MB.x+50,me.y=me.ty=MB.y,MB.tg=my6(),MB.hp=mxh(MB)*.4,0)");await A.wait_for_timeout(2600);await A.screenshot(path=f'/tmp/o/mini_{mp}_b.png');hl=await E("[...mobs.values()].filter(q=>MT[q.t].mmn).length");await A.wait_for_timeout(3800);r2=await A.evaluate("EV_.map(x=>x[0])");hb=await A.evaluate("HU_.slice()")
      want=KB.get(k);need=dict(wolf=2,shroom=3,bishop=3).get(k,0)
      T(f'{mp} {k}',KA[k] in r and 'quake' not in r and r2[:1]==['ph'] and (want in r2 if want else hl==need) and (w>=(1600 if lv[mp]<=30 else 1300)),[r,r2,w,hl]);print('    hits',ha[:4],hb[:6])
    T('nothing left hidden or stuck',await E("!MB.chg||MB.chg.at<now()+9000"))
    # helpers: gone with the master, no reward
    r=await E("(()=>{mobs.clear();const m=spawnMob(MINI.cathedral.t,me.x+60,me.y,-2);m.tg=my6();m.hp=10;const L=mnSpawn(m,MNSOU,3,100);const x=me.exp,g0=gi.length;hostHit(L[0],99999,my6());const a=me.exp-x;hostHit(m.id,99,my6());mnTick(now());return[a<=1,[...mobs.values()].length]})()");T('helpers give nothing and go with their master',r==[True,0],r)
    r=await E("(()=>{mobs.clear();const m=spawnMob(MINI.cathedral.t,me.x+60,me.y,-2);m.tg=my6();m.hp=mxh(m)*.4;m.mc={a:1e12,b:0,h:1};mAI(m,MT[m.t],now(),[{p:my6(),x:me.x,y:me.y}]);const h=m.hp;for(const q of m.bq)q.at=0;mnQ(m,now());return Math.round((m.hp-h)/mxh(m)*100)})()");T('three spirits left alone give back 9%',r==9,r)
    r=await E("(()=>{const m=spawnMob(MINI.dungeon.t,me.x+60,me.y,-2);bossEvent('arm',m.x,m.y,1,5000,m.t,0,0,m.id);return bHitMod(m,1000)})()");T('bone shield takes 80% off',r==200,r)
    # one mini boss cannot hit twice in the same moment
    r=await E("(()=>{HU_.length=0;me.mvT=0;const t=now(),v={k:'pillar',x:me.x,y:me.y,r:34,a:0,L:400,bt:MINI.icecastle.t,mid:1};bFire(v,t);bFire(v,t);bFire(v,t);return[HU_.length,!!(me.sts&&me.sts.frz>t)]})()");T('crossing ice lines: one hit, no freezing',r==[1,False],r)
    r=await E("(()=>{const o=[],c0=me.c,l0=me.lv,s0=me.st;for(const k in MNK){const T=MT[MINI[k].t],J=T.lv<50?[['sw',.5],['mg',.25],['th',.25],['ac',.35]]:T.lv<100?[['kn',.7],['wz',.3],['as',.3],['pr',.5]]:[['rk',.8],['wl',.5],['gx',.4],['ab',.7]];for(const[c,v]of J){me.c=c;me.lv=T.lv;me.st={str:30,agi:30,vit:Math.min(99,Math.round(9+v*T.lv)),int:/mg|ac|wz|pr|wl|ab/.test(c)?Math.min(99,Math.round(9+.9*T.lv)):15,dex:40,luk:5};me._eb=null;const D=der(me);o.push([k,c,Math.round((mnDmg(T,D)-D.mdef)/D.mhp*100)])}}me.c=c0;me.lv=l0;me.st=s0;me._eb=null;return o})()");print('   ',r);T('a hit at the right level: low maps 12-26%, others 18-38%',all((12<=x[2]<=26) if x[0] in('field','forest','desert') else (18<=x[2]<=38) for x in r),r)
    # levelling
    r=await E("[need(3)===need1(3),need(12)/need1(12),need(30)/need1(30),need(50)===need1(50),need(110)===need1(110),Array.from({length:118},(_,i)=>need(i+2)>need(i+1)).every(Boolean)]");T('levels: x1, x1.8, x1, always growing',r[0] and 1.79<r[1]<=1.8 and 1.79<r[2]<=1.8 and all(r[3:]),r)
    T('no page errors',not e,e[:2]);print(f'{ok}/{n}');await b.close()
asyncio.run(m())
