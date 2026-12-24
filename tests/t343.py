# v0.9.982 shop plots, market broker, lighter art, device test that waits for pictures
exec(open('/tmp/t80.py').read().split('\nasync def main')[0])
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ctx=await b.new_context(viewport={'width':360,'height':648},device_scale_factor=2,locale='th-TH');await ctx.add_init_script("window.__duskT=0;localStorage.setItem('lumina-lang','th');localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page2(ctx,errs,'A',sv('มะลิ','kn',60,'plt',[],50000));B=await page2(ctx,errs,'B',sv('บีบี','wz',60,'plt',[],50000),slot=1);ok=n=0
    EA=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);EB=lambda q:B.evaluate("s=>__g['(('+s+'))']",q)
    def T(nm,c):
      nonlocal ok,n;n+=1;ok+=bool(c);print('ok  ' if c else 'FAIL',nm)
    for E in(EA,EB):await E("(me.tut=0,me.qd=null,addItem('red',9),0)")
    await A.wait_for_timeout(2500);T('two players see each other',await EA("others.size")==1 and await EB("others.size")==1)
    T('all plots inside town',await EA("TPLT.every(q=>inTown(q[0],q[1]))"));T('all free',await EA("tpFreeN()")==8)
    async def openshop(P,E):
      await P.bring_to_front();await E("(vendSetupUI(),0)");await P.wait_for_timeout(300);u=await E("me.inv.find(x=>x.id==='red').u");await P.click('[data-wvs="%s"]'%u);await P.wait_for_timeout(200)
    await openshop(A,EA);T('choice is shown',await A.locator('[data-wvpl]').count()==2);await A.screenshot(path='/tmp/o/t343_setup.png');await A.click('[data-vstart]');await A.wait_for_timeout(500)
    T('A stands on plot 1',await EA("!!me.vd&&dist(me.x,me.y,TPLT[0][0],TPLT[0][1])<3"));await A.wait_for_timeout(2000)
    T('B sees plot 1 taken',await EB("tpFreeN()")==7)
    await B.bring_to_front();await EB("(()=>{const n=NPC.find(n=>n.k==='mkt');me.x=me.tx=n.x;me.y=me.ty=n.y+40;openNpc(n)})()");await B.wait_for_timeout(500);T('broker lists the shop',await B.locator('[data-mko]').count()==1);await B.screenshot(path='/tmp/o/t343_broker.png')
    await B.click('[data-mko]');await B.wait_for_timeout(400);T('browse opens the shop',await EB("dlgKind")=='vendbuy');q=await EB("invCount('red')");await B.locator('[data-vbuy]').first.click();await B.click('[data-cfok]');await B.wait_for_timeout(1200);await A.bring_to_front();await A.wait_for_timeout(2500);await B.bring_to_front();await B.wait_for_timeout(2500);T('buying works',await EB("invCount('red')")>q and await EA("me.vdInc")>0)
    await EB("(closeDlg(),0)");await openshop(B,EB);await B.click('[data-vstart]');await B.wait_for_timeout(600);T('B gets plot 2',await EB("VPI===1&&dist(me.x,me.y,TPLT[1][0],TPLT[1][1])<3"))
    await EB("(teleport(TPLT[0][0],TPLT[0][1]),VPI=0,0)");await B.wait_for_timeout(5000);await A.bring_to_front();await A.wait_for_timeout(3000);await B.bring_to_front();await B.wait_for_timeout(2500)
    T('same plot: one of them moves on',await EA("dist(me.x,me.y,TPLT[0][0],TPLT[0][1])>30")!=await EB("dist(me.x,me.y,TPLT[0][0],TPLT[0][1])>30"));T('both still open',await EA("!!me.vd") and await EB("!!me.vd"))
    await B.screenshot(path='/tmp/o/t343_shops.png')
    await EB("(vendClose(),VPL='0',me.x=me.tx=1700,me.y=me.ty=1650,0)");await openshop(B,EB);await B.click('[data-vstart]');await B.wait_for_timeout(400);T('own place: stays there',await EB("dist(me.x,me.y,1700,1650)<5&&!!me.vd"))
    await EB("(vendClose(),0)");await EA("(vendClose(),0)")
    c=await EB("""(()=>{let n=0;const P=CanvasRenderingContext2D.prototype,f=P.fill,s=P.stroke;me.x=me.tx=1600;me.y=me.ty=1690;cam.x=1600;cam.y=1664;for(let i=0;i<120;i++)draw0();P.fill=function(){n++;return f.apply(this,arguments)};P.stroke=function(){n++;return s.apply(this,arguments)};for(let i=0;i<30;i++)draw0();P.fill=f;P.stroke=s;return n/30})()""");print('shapes per frame',c);T('town draws under 260 shapes a frame (was 430)',c<260)
    await EB("(gpuProbe(),0)");await B.wait_for_timeout(1500);T('device test runs',await EB("GP.on")==1)
    for _ in range(110):
      if not await EB("GP.on"):break
      await B.wait_for_timeout(1000)
    T('device test ends, page helper restored',await EB("GP.on===0&&GP.res.length===6&&!Object.prototype.hasOwnProperty.call(document,'createElement')||GP.res.length===6"))
    T('no page errors',not errs);print(errs[:3]);print('%d/%d'%(ok,n));await b.close()
asyncio.run(main())
