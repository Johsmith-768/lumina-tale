import asyncio,sys
from playwright.async_api import async_playwright
exec(open('/tmp/t16.py').read().split('async def main')[0])
T=open('/tmp/t80.py').read();exec(T[T.find('async def page2'):T.find('async def main():')])
ok=[];bad=[]
def ck(c,m):(ok if c else bad).append(m);print(('PASS ' if c else 'FAIL ')+m)
SH='/tmp/skn/'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2);await ctx.add_init_script(path='/tmp/fake3.js')
    await ctx.add_init_script("try{localStorage.setItem('lumina-lang','th')}catch(e){}")
    A=await page2(ctx,errs,'A',sv('Johstar','sw',20,'roomSQ',[],1000,jlv=30))
    await A.wait_for_timeout(2000);E=A.evaluate
    await E("()=>{__g.me.tut=0;__g.me.god=1}")
    await A.wait_for_timeout(800)
    r=await E("()=>{const e=document.querySelector('[data-sqo]');return e&&e.textContent}");print(r);ck(r and 'บท 1' in r,'HUD shows story line')
    async def lumi(kind='stor'):
      await E(f"()=>{{const n=__g.NPCL.find(n=>n.k==='{kind}');const me=__g.me;me.x=me.tx=n.x-40;me.y=me.ty=n.y+10;__g.storUI(n)}}");await A.wait_for_timeout(300)
    await lumi()
    r=await E("()=>!!document.querySelector('[data-sqt]')");ck(r,'Lumi shows the story box')
    await A.screenshot(path=SH+'sq_lumi.png')
    await A.click('[data-sqt]');await A.wait_for_timeout(200)
    r=await E("()=>[__g.sqS().c,__g.sqS().s]");ck(r==[1,1],'talk -> step 2')
    await E("()=>__g.closeDlg&&__g.closeDlg()")
    await E("()=>{document.querySelector('#dlg').hidden=true;const me=__g.me,S=__g.SQS;me.x=me.tx=S.x-60;me.y=me.ty=S.y+60}");await A.wait_for_timeout(900)
    await A.screenshot(path=SH+'sq_statue.png',clip={'x':60,'y':250,'width':300,'height':320})
    await E("()=>{const me=__g.me,S=__g.SQS;me.x=me.tx=S.x;me.y=me.ty=S.y+18}");await A.wait_for_timeout(800)
    r=await E("()=>[__g.sqS().c,__g.sqS().s]");ck(r==[1,2],'statue spot -> kill step')
    r=await E("()=>{let n=0;for(let i=0;i<8;i++)__g.onKill('sqk'+i,0,__g.me.x,__g.me.y,[__g.my6()],'',0);return [__g.sqS().c,__g.sqS().s]}");ck(r==[1,3],'8 field kills')
    await A.wait_for_timeout(600)
    z0=await E("()=>__g.me.z")
    await E("()=>{const me=__g.me,S=__g.SQS;me.x=me.tx=S.x+60;me.y=me.ty=S.y+80}");await A.wait_for_timeout(300)
    await E("()=>{const me=__g.me,S=__g.SQS;me.x=me.tx=S.x;me.y=me.ty=S.y+18}");await A.wait_for_timeout(800)
    r=await E("()=>[__g.sqS().c,__g.sqS().s]");ck(r==[1,4],'back to statue -> talk')
    await lumi();await A.click('[data-sqt]');await A.wait_for_timeout(300)
    r=await E("()=>[__g.sqS().c,__g.sqS().s,__g.me.z,__g.invCount('red')]");print(r,z0);ck(r[0]==2 and r[1]==0 and r[2]-z0==1500,'chapter 1 done + rewards')
    # chapter 2
    await A.click('[data-sqt]');await A.wait_for_timeout(200)
    r=await E("()=>[__g.sqS().c,__g.sqS().s]");ck(r==[2,1],'ch2 accepted')
    await E("()=>{document.querySelector('#dlg').hidden=true;__g.sqS().nv=1}")
    await A.wait_for_timeout(400);await A.screenshot(path=SH+'sq_arrow_field.png',clip={'x':60,'y':250,'width':300,'height':320})
    await E("()=>__g.warp('forest',650,1560)");await A.wait_for_timeout(2500)
    await A.screenshot(path=SH+'sq_forest.png',clip={'x':40,'y':240,'width':320,'height':340})
    for x,y in [(700,1500),(1650,1150),(1000,720)]:
      await E(f"()=>{{const me=__g.me;me.x=me.tx={x};me.y=me.ty={y}}}");await A.wait_for_timeout(500)
    r=await E("()=>[__g.sqS().c,__g.sqS().s]");ck(r==[2,2],'3 song spots')
    r=await E("()=>{const t=__g.MT.findIndex(T=>T.lv>=13&&!T.boss);for(let i=0;i<15;i++)__g.onKill('sqf'+i,t,__g.me.x,__g.me.y,[__g.my6()],'',0);return [__g.sqS().c,__g.sqS().s]}");ck(r==[2,3],'15 forest kills')
    for x,y in [(1820,620),(480,900)]:
      await E(f"()=>{{const me=__g.me;me.x=me.tx={x};me.y=me.ty={y}}}");await A.wait_for_timeout(500)
    r=await E("()=>[__g.sqS().c,__g.sqS().s]");ck(r==[2,4],'2 stakes')
    hasK=await E("()=>!!__g.NPCL.find(n=>n.k==='kout')");print('forest outpost lumi',hasK)
    if hasK: await lumi('kout')
    else:
      await E("()=>__g.warp('field',1700,1760)");await A.wait_for_timeout(2500);await lumi()
    await A.click('[data-sqt]');await A.wait_for_timeout(300)
    r=await E("()=>[__g.sqS().c,__g.sqS().s,__g.ser().sq.c]");ck(r==[3,0,3],'chapter 2 done, saved')
    await E("()=>__g.sqUI()");await A.wait_for_timeout(300);await A.screenshot(path=SH+'sq_journal.png')
    r=await E("()=>document.querySelectorAll('#dB [style*=radial-gradient]').length");ck(r>=2,'journal shows 2 feathers')
    print('errs',errs[:3]);ck(not errs,'no errors');await b.close()
  print(f'{len(ok)} pass {len(bad)} fail');sys.exit(1 if bad else 0)
asyncio.run(main())
