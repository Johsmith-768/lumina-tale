import asyncio,json,sys
from playwright.async_api import async_playwright
exec(open('/tmp/t16.py').read().split('async def main')[0])
T=open('/tmp/t80.py').read();exec(T[T.find('async def page2'):T.find('async def main():')])
ok=[];bad=[]
def ck(c,m):(ok if c else bad).append(m);print(('PASS ' if c else 'FAIL ')+m)
async def waitk(E,k,n=48,ms=250):
    for i in range(n):
        if k in await E("()=>__g.lev.map(v=>v.k)"):return True
        await asyncio.sleep(ms/1000)
    return False
CLR="for(const o of [...__g.mobs.values()])if(__g.MT[o.t].bk||__g.MT[o.t].bmin||__g.MT[o.t].shd)__g.mobs.delete(o.id);"
async def boss(E,i):
    await E(f"()=>{{{CLR}const me=__g.me;me.dead=false;me.gm=1;me.god=1;me.x=me.tx=1200;me.y=me.ty=1000;me.hp=99999;me.sts={{}};const m=__g.spawnMob({i},1330,1000,-1);m.tg=__g.my6();window.__b=m}}")
    for i in range(20):
        if await E("()=>!!window.__b.bc"):break
        await asyncio.sleep(.15)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2);await ctx.add_init_script(path='/tmp/fake3.js')
    await ctx.add_init_script("try{localStorage.setItem('lumina-lang','th')}catch(e){}")
    A=await page2(ctx,errs,'A',sv('Johstar','rk',99,'roomD',[],1000,jlv=50))
    await A.wait_for_timeout(2500);E=A.evaluate
    idx=await E("()=>{const r={};__g.MT.forEach((x,i)=>{if(x.bk)r[x.bk]=i});return r}");print(idx)
    ck(all(k in idx for k in ['corpse','adragon','levi','fking','astral']),'all bosses tagged')
    # corpse king: curse
    await boss(E,idx['corpse'])
    ck(await E("()=>new Promise(r=>{let n=0;const iv=setInterval(()=>{const S=__g.BST.get(window.__b.id);if(S&&S.cu&&S.cu.length){clearInterval(iv);r(true)}if(++n>60){clearInterval(iv);r(false)}},200)})"),'curse mark on player')
    await A.wait_for_timeout(1500);await A.screenshot(path='/tmp/merc/d1.png')
    h0=await E("()=>{__g.me.god=0;__g.me.gm=0;__g.me.hp=99999;return __g.me.hp}")
    await A.wait_for_timeout(3000)
    h=await E("()=>__g.me.hp");ck(h<h0,'curse explodes on cursed player')
    ck(await waitk(E,'drain'),'life drain')
    await E("()=>{const m=window.__b;m.hp=__g.MT[m.t].hp*.5}");await A.wait_for_timeout(700)
    n=await E("()=>{let n=0;for(const o of __g.mobs.values())if(o.t===__g.BWRA)n++;return n}");ck(n>=3,'wraiths '+str(n))
    # ancient dragon (world boss is removed by wbHost on the field outside its hour → test elsewhere)
    await E("()=>__g.warp('volcano',1200,1000)");await A.wait_for_timeout(3000)
    await boss(E,idx['adragon'])
    ck(await waitk(E,'fcone'),'dragon fire breath cone');await A.wait_for_timeout(1500);await A.screenshot(path='/tmp/merc/d2.png')
    ck(await waitk(E,'tail'),'tail swipe')
    await E("()=>{const m=window.__b;m.hp=__g.MT[m.t].hp*.5;m.bc.b=0}");ck(await waitk(E,'meteor'),'meteor rain')
    await A.wait_for_timeout(700);await A.screenshot(path='/tmp/merc/d3.png')
    # leviathan
    await boss(E,idx['levi'])
    ck(await waitk(E,'tidal'),'tidal wave line')
    await E("()=>{window.__b.bc.c=0}");ck(await waitk(E,'burst',20),'dive + burst')
    await A.wait_for_timeout(600)
    r=await E("()=>{const m=window.__b,S=__g.BST.get(m.id)||{};return [S.hide>0,__g.bHitMod(m,1000),!!__g.bOff(m,performance.now())]}");print(r)
    ck(r[0] and r[1]==1 and r[2],'submerged: untouchable + faded')
    await A.screenshot(path='/tmp/merc/d4.png')
    await A.wait_for_timeout(2600)
    r=await E("()=>{const m=window.__b;return [Math.round(m.x),Math.round(m.y),!!m.chg]}");print('levi pos',r);ck(not r[2],'resurfaced')
    await E("()=>{const m=window.__b;m.hp=__g.MT[m.t].hp*.5;m.bc.b=0;const me=__g.me;me.x=me.tx=m.x+300;me.y=me.ty=m.y}")
    ck(await waitk(E,'whirl'),'whirlpool')
    x0=await E("()=>{const me=__g.me;me.tx=me.x;me.ty=me.y;return Math.abs(me.x-window.__b.x)}");await A.wait_for_timeout(1200)
    x1=await E("()=>Math.abs(__g.me.x-window.__b.x)");print('pull',x0,x1);ck(x1<x0-40,'pulled toward the center')
    # fire dragon king
    await boss(E,idx['fking'])
    await E("()=>{window.__b.bc.c=0}");ck(await waitk(E,'lava'),'lava eruptions')
    await A.wait_for_timeout(2400)
    nb=await E("()=>0");await A.screenshot(path='/tmp/merc/d5.png')
    await E("()=>{const me=__g.me;me.god=0;me.gm=0;me.hp=99999;__g.bossEvent('lava',me.x,me.y,80,100,window.__b.t,0,0,window.__b.id)}");await A.wait_for_timeout(400)
    h0=await E("()=>{__g.me.hp=99999;return 99999}");await A.wait_for_timeout(1200);h=await E("()=>__g.me.hp");ck(h<h0,'burning ground ticks')
    await E("()=>{const m=window.__b;m.hp=__g.MT[m.t].hp*.5;m.bc.b=0}");ck(await waitk(E,'slam'),'fly + slam')
    await E("()=>{const m=window.__b;m.hp=__g.MT[m.t].hp*.25}");await A.wait_for_timeout(700)
    n=await E("()=>{let n=0;for(const o of __g.mobs.values())if(o.t===__g.BEGG)n++;return n}");ck(n==2,'dragon eggs '+str(n))
    # astral
    await boss(E,idx['astral'])
    ck(await waitk(E,'beam'),'sweeping beams');await A.wait_for_timeout(800);await A.screenshot(path='/tmp/merc/d6.png')
    await E("()=>{window.__b.bc.c=0}");ck(await waitk(E,'star'),'star ring')
    await E("()=>{const m=window.__b;m.hp=__g.MT[m.t].hp*.5}");await A.wait_for_timeout(700)
    r=await E("()=>{const m=window.__b,S=__g.BST.get(m.id)||{};let n=0;for(const o of __g.mobs.values())if(o.t===__g.BSHD)n++;return [n,S.shade>0,__g.bHitMod(m,1000)]}");print(r)
    ck(r[0]==2 and r[1] and r[2]==400,'shadow clones guard the dragon')
    await E("()=>{for(const o of [...__g.mobs.values()])if(o.t===__g.BSHD)__g.killMob(o)}");await A.wait_for_timeout(700)
    r=await E("()=>{const m=window.__b,S=__g.BST.get(m.id)||{};return [S.shade,__g.bHitMod(m,1000)]}");print(r);ck(not r[0] and r[1]==1500,'clones gone → guard off + dizzy')
    await E("()=>{const m=window.__b;m.hp=__g.MT[m.t].hp*.25}");await A.wait_for_timeout(900)
    r=await E("()=>[__g.bDarkOn(),__g.bDarkR()]");print(r);ck(r[0] and r[1]>=150,'darkness on')
    await A.wait_for_timeout(300);await A.screenshot(path='/tmp/merc/d7.png')
    print('errs',errs[:5]);ck(not errs,'no page errors')
    await b.close()
  print(f'{len(ok)} pass {len(bad)} fail');sys.exit(1 if bad else 0)
asyncio.run(main())
