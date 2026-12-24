exec(open('/tmp/t80.py').read().split('\nasync def main')[0])
# v0.8.24: endless tower (NPC tab, start floor, floors, mods sync, rewards, record) + daily/weekly challenges + coin exchange
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':844});await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page2(ctx,errs,'A',sv('Alice','gx',120,'roomET',[],1000,jlv=50))
    B=await page2(ctx,errs,'B',sv('Bob','ab',120,'roomET',[],1000,jlv=50),slot=1)
    await A.wait_for_timeout(1500)
    for P in (A,B):await P.evaluate("()=>{__g.me.gm=1;__g.me.god=1;__g.me.cn=__g.me.cn||{};__g.me.cn.etb=24}")
    # NPC tab
    await A.evaluate("()=>__g.openNpc(__g.NPC.find(n=>n.k==='tower'))");await A.wait_for_timeout(200)
    await A.evaluate("()=>document.querySelector('[data-twm=e]').click()");await A.wait_for_timeout(200)
    st=await A.evaluate("()=>[...document.querySelectorAll('[data-etgo]')].map(e=>+e.dataset.etgo)");print('start options',st);assert sorted(st)==[1,11,21]
    await A.screenshot(path='/tmp/vx/t184_npc.png')
    await A.evaluate("()=>document.querySelector('[data-etgo=\"21\"]').click()")
    await B.evaluate("()=>{__g.me.etSel=21;__g.warp('etower',720,1180)}")
    await A.wait_for_timeout(15000)
    hud=await A.evaluate("()=>document.querySelector('#bossI').textContent");print('HUD',hud);assert 'ชั้น 21' in hud or 'Floor' in hud or '21' in hud
    hudB=await B.evaluate("()=>document.querySelector('#bossI').textContent");print('HUD B',hudB);assert '21' in hudB
    host=await A.evaluate("()=>__g.isHost()");H=A if host else B
    for f in range(21,26):
        for k in range(30):
            n=await H.evaluate("()=>{let n=0;for(const m of [...__g.mobs.values()]){hostHit(m.id,9e7,'zz');n++}return __g.mobs.size}")
            if n==0:break
            await H.wait_for_timeout(300)
        await A.wait_for_timeout(7500)
        print('floor',f,'HUD',await A.evaluate("()=>document.querySelector('#bossI').textContent"))
    r=await A.evaluate("()=>[__g.me.cn.etb,__g.invCount('tcoin'),__g.invCount('pshard')]");print('record/coins',r);assert r[0]>=25 and r[1]>0
    await A.screenshot(path='/tmp/vx/t184_floor.png')
    # challenges
    await A.evaluate("()=>{__g.warp('field',1600,1700)}");await A.wait_for_timeout(2000)
    await A.evaluate("()=>{qTab='c';__g.openNpc(__g.NPC.find(n=>n.k==='quest'))}");await A.wait_for_timeout(300)
    await A.evaluate("()=>document.querySelector('[data-qtab=c]').click()");await A.wait_for_timeout(200)
    rows=await A.evaluate("()=>document.querySelectorAll('[data-chdo]').length+document.querySelectorAll('.qr .ok').length");print('challenge rows',rows);assert rows==3
    await A.screenshot(path='/tmp/vx/t184_ch.png')
    c0=await A.evaluate("()=>__g.invCount('acoin')")
    await A.evaluate("()=>{for(const q of __g.me.chd.list){q.have=q.need};for(let i=0;i<3;i++)chClaim(i)}")
    c1=await A.evaluate("()=>__g.invCount('acoin')");print('coins',c0,c1);assert c1-c0>=90+50
    await A.evaluate("()=>{chEv('unique');wkClaim()}");c2=await A.evaluate("()=>__g.invCount('acoin')");print('after weekly',c2);assert c2-c1==150
    # coin shop + monthly limit (open + click in one go: walking away from the NPC closes the dialog)
    await A.wait_for_timeout(1500)
    r=await A.evaluate("""()=>{__g.me.gm=0;__g.me.tx=__g.me.x;__g.me.ty=__g.me.y;__g.addItem('acoin',2000);__g.openNpc(__g.NPC.find(n=>n.k==='craft'));document.querySelector('[data-crt=coin]').click();
      [...document.querySelectorAll('[data-wcs]')].find(r=>/Morpho|มอร์โฟ/.test(r.getAttribute('aria-label'))).click();const btn=()=>document.querySelector('[data-crm]');btn().click();const a=__g.invCount('wluna'),lab=btn().textContent;btn().click();return [a,__g.invCount('wluna'),lab]}""")
    print('wing',r);assert r[0]==1 and r[1]==1
    await A.screenshot(path='/tmp/vx/t184_shop.png')
    print('ERR',errs[:5]);assert not errs;await b.close()
asyncio.run(main())
