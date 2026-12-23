import asyncio,json,sys
from playwright.async_api import async_playwright
exec(open('/tmp/t16.py').read().split('async def main')[0])
T=open('/tmp/t80.py').read();exec(T[T.find('async def page2'):T.find('async def main():')])
ok=[];bad=[]
def ck(c,m):(ok if c else bad).append(m);print(('PASS ' if c else 'FAIL ')+m)
async def waitk(E,k,n=40,ms=250):
    for i in range(n):
        if k in await E("()=>__g.lev.map(v=>v.k)"):return True
        await asyncio.sleep(ms/1000)
    return False
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2);await ctx.add_init_script(path='/tmp/fake3.js')
    await ctx.add_init_script("try{localStorage.setItem('lumina-lang','th')}catch(e){}")
    A=await page2(ctx,errs,'A',sv('Johstar','rk',80,'roomC',[],1000,jlv=50))
    await A.wait_for_timeout(2500);E=A.evaluate
    idx=await E("()=>{const r={};__g.MT.forEach((x,i)=>{if(x.bk)r[x.bk]=i});return r}");print(idx)
    ck(all(k in idx for k in ['skel','knight','queen','golem','snow']),'bosses tagged')
    r=await E("()=>{const c={k:'sweep',x:0,y:0,r:55,a:0,L:240};return [__g.bIn(c,200,0),__g.bIn(c,-200,0),__g.bIn(c,150,150*.42),__g.bIn(c,100,200*.42),__g.bIn(c,5,0)]}")
    ck(r==[True,False,True,False,True],'cone hit test '+str(r))
    # ---- skeleton king
    await E(f"()=>{{const me=__g.me;me.x=me.tx=1200;me.y=me.ty=1000;me.hp=99999;const m=__g.spawnMob({idx['skel']},1330,1000,-1);m.tg=__g.my6();window.__b=m}}")
    ck(await waitk(E,'sweep'),'skeleton king sweeps (cone)')
    await A.wait_for_timeout(300);await A.screenshot(path='/tmp/merc/c1.png')
    await A.wait_for_timeout(6500)
    n=await E("()=>{let n=0;for(const o of __g.mobs.values())if(o.t===__g.BSKM)n++;return n}");ck(n>=2,'skeleton adds '+str(n))
    await E("()=>{const m=window.__b;m.hp=__g.MT[m.t].hp*.5;m.bc.b=0}")
    ck(await waitk(E,'bspike'),'phase 2 bone spikes')
    await A.wait_for_timeout(700);await A.screenshot(path='/tmp/merc/c2.png')
    await E("()=>{__g.me.hp=99999;__g.killMob(window.__b)}")
    await A.wait_for_timeout(500)
    r=await E("()=>{const m=window.__b,S=__g.BST.get(m.id)||{};let pile=null;for(const o of __g.mobs.values())if(o.t===__g.BPILE)pile=o.id;return [__g.mobs.has(m.id),m.hp,S.rez>0,pile,__g.bHitMod(m,500),(__g.bHud(performance.now()),JSON.stringify(__g.BHI))]}");print(r)
    ck(r[0] and r[1]==1 and r[2] and r[3] and r[4]==1,'revive window: boss at 1 HP, bone pile, immune');ck('กองกระดูก' in r[5],'HUD revive tag')
    await A.screenshot(path='/tmp/merc/c3.png')
    await E("()=>{window.__b.rezU-=7900}")
    await A.wait_for_timeout(800)
    r=await E("()=>{const m=window.__b,S=__g.BST.get(m.id)||{};let pile=0;for(const o of __g.mobs.values())if(o.t===__g.BPILE)pile++;return [__g.mobs.has(m.id),Math.round(m.hp/__g.MT[m.t].hp*100),S.rez,pile]}");print(r)
    ck(r[0] and 30<=r[1]<=36 and not r[2] and r[3]==0,'pile survived → rises with 35%')
    await E("()=>__g.killMob(window.__b)")
    await A.wait_for_timeout(600)
    r=await E("()=>{const m=window.__b;return [__g.mobs.has(m.id),m.rezU]}");ck(not r[0],'second death is final (no 2nd revive)')
    print(r)
    # kill-for-real path: fresh boss, smash pile
    await E(f"()=>{{for(const o of [...__g.mobs.values()])if(__g.MT[o.t].bk||__g.MT[o.t].bmin)__g.mobs.delete(o.id);const m=__g.spawnMob({idx['skel']},1330,1000,-1);m.tg=__g.my6();window.__b=m;__g.killMob(m)}}")
    await A.wait_for_timeout(400)
    await E("()=>{for(const o of [...__g.mobs.values()])if(o.t===__g.BPILE)__g.killMob(o)}")
    await A.wait_for_timeout(700)
    r=await E("()=>[__g.mobs.has(window.__b.id),__g.bBanEl.textContent]");print(r)
    ck(not r[0] and 'พิชิต' in r[1],'pile smashed → king dies for real')
    # ---- tower knight
    await E(f"()=>{{for(const o of [...__g.mobs.values()])if(__g.MT[o.t].bmin||__g.MT[o.t].bk)__g.mobs.delete(o.id);const me=__g.me;me.x=me.tx=1200;me.y=me.ty=1000;me.hp=99999;const m=__g.spawnMob({idx['knight']},1330,1000,-1);m.tg=__g.my6();window.__b=m}}")
    ck(await waitk(E,'thrust'),'knight thrust line')
    await A.wait_for_timeout(1300);c=await E("()=>!!window.__b.chg||(__g.BST.get(window.__b.id)||{}).stag>0");ck(c,'knight dashes')
    await A.wait_for_timeout(6500)
    r=await E("()=>{const m=window.__b,S=__g.BST.get(m.id)||{};__g.me.rflT=0;__g.me.hp=5000;const h0=__g.me.hp;const d=__g.bHitMod(m,1000);return [S.refl>0,d,h0-__g.me.hp]}");print(r)
    ck(r[0] and r[1]==500 and r[2]>0,'reflect shield: half damage + reflected hurt')
    await E("()=>{const m=window.__b;m.hp=__g.MT[m.t].hp*.5;m.bc.b=0}")
    ck(await waitk(E,'rslash'),'phase 2 ring slash');await A.wait_for_timeout(500);await A.screenshot(path='/tmp/merc/c4.png')
    r=await E("()=>__g.lev.some(v=>v.k==='nova'||v.k==='lance')");ck(not r,'generic raid AI skipped')
    # ---- snow queen
    await E(f"()=>{{for(const o of [...__g.mobs.values()])if(__g.MT[o.t].bk||__g.MT[o.t].raid===undefined&&0)__g.mobs.delete(o.id);const me=__g.me;me.x=me.tx=1200;me.y=me.ty=1000;me.hp=99999;me.sts={{}};const m=__g.spawnMob({idx['queen']},1330,1000,-1);m.tg=__g.my6();window.__b=m}}")
    ck(await waitk(E,'pillar'),'queen ice pillars');await A.wait_for_timeout(900);await A.screenshot(path='/tmp/merc/c5.png')
    await E("()=>{const me=__g.me;me.sts={};me.hp=99999;__g.bossEvent('pillar',me.x-100,me.y,38,200,window.__b.t,0,400,window.__b.id)}")
    await A.wait_for_timeout(500);r=await E("()=>(__g.me.sts.frz||0)>0");ck(r,'pillar freezes')
    await E("()=>{const me=__g.me;me.sts={};me.hp=99999}");await A.wait_for_timeout(1600)
    await E("()=>__g.bossEvent('chill',window.__b.x,window.__b.y,0,300,window.__b.t,0,0,window.__b.id)")
    await A.wait_for_timeout(600);r=await E("()=>(__g.me.sts.frz||0)>0");ck(r,'standing still during chill → frozen')
    await E("()=>{const me=__g.me;me.sts={};me.hp=99999;window.__b.bc.a=1e15;window.__b.bc.b=1e15;window.__b.bc.c=1e15;__g.lev.length=0;__g.bossEvent('chill',window.__b.x,window.__b.y,0,900,window.__b.t,0,0,window.__b.id)}")
    for i in range(10):
        await E(f"()=>{{const me=__g.me;me.x=me.tx=1200+({i}%2)*40;}}");await A.wait_for_timeout(110)
    r=await E("()=>(__g.me.sts.frz||0)>0");ck(not r,'moving during chill → safe')
    await E("()=>{const m=window.__b;m.hp=__g.MT[m.t].hp*.5;m.bc.b=0}")
    ck(await waitk(E,'wave'),'phase 2 ice wave');ck(await waitk(E,'waver',12),'wave rings follow')
    await A.wait_for_timeout(400);await A.screenshot(path='/tmp/merc/c6.png')
    print('errs',errs[:5]);ck(not errs,'no page errors')
    await b.close()
  print(f'{len(ok)} pass {len(bad)} fail');sys.exit(1 if bad else 0)
asyncio.run(main())
