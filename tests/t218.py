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
    A=await page2(ctx,errs,'A',sv('Johstar','kn',30,'roomSQ3',[],1000,jlv=30))
    await A.wait_for_timeout(1500);E=A.evaluate
    await E("()=>{const me=__g.me;me.tut=0;me.god=1;me.sq={c:3,s:0,n:0,g:0,nv:1}}")
    st=lambda: E("()=>[__g.sqS().c,__g.sqS().s,__g.sqS().g]")
    async def lumi():
      await E("()=>{const n=__g.NPCL.find(n=>n.k==='stor'||n.k==='kout');const me=__g.me;me.x=me.tx=n.x-40;me.y=me.ty=n.y+10;__g.storUI(n)}");await A.wait_for_timeout(300)
      await A.click('[data-sqt]');await A.wait_for_timeout(300);await E("()=>{document.querySelector('#dlg').hidden=true}")
    async def go(x,y,w=450):
      await E(f"()=>{{const me=__g.me;me.x=me.tx={x};me.y=me.ty={y}}}");await A.wait_for_timeout(w)
    await lumi();ck(await st()==[3,1,0],'ch3 accepted')
    await E("()=>__g.warp('desert',1100,760)");await A.wait_for_timeout(2500)
    await go(1100,600);ck(await st()==[3,2,0],'temple reached -> pillar puzzle')
    await go(1100,420,300)
    await A.screenshot(path=SH+'sq3_pillars.png',clip={'x':20,'y':200,'width':350,'height':380})
    await go(890,340);ck((await st())[2]==0,'starting from west does nothing')
    await go(1310,340);ck((await st())[2]==1,'east lit')
    await go(890,340);ck((await st())==[3,2,0],'wrong order resets')
    for x,y in [(1310,340),(1100,480),(890,340)]:await go(x,y)
    await go(1100,420,300);await A.screenshot(path=SH+'sq3_pillars_lit.png',clip={'x':20,'y':200,'width':350,'height':380})
    await go(1100,190);ck(await st()==[3,3,0],'4 pillars in order')
    await E("()=>{for(let i=0;i<12;i++)__g.onKill('d3_'+i,8,__g.me.x,__g.me.y,[__g.my6()],'',0)}");ck((await st())[:2]==[3,4],'12 desert kills')
    await go(1100,420);await go(1100,330,600)
    r=await E("()=>[document.querySelector('#dlg').hidden,document.querySelector('#dT').textContent]");print(r);ck(r[0]==False,'mural dialog opens')
    await A.screenshot(path=SH+'sq3_mural.png');ck((await st())[:2]==[3,5],'mural read')
    await E("()=>__g.warp('field',1700,1760)");await A.wait_for_timeout(2500)
    await lumi();ck((await st())[:2]==[4,0],'chapter 3 done')
    await lumi();ck((await st())[:2]==[4,1],'ch4 accepted')
    await E("()=>__g.warp('dungeon',1200,2100)");await A.wait_for_timeout(2500)
    for x,y in [(820,1560),(1620,1320),(1200,980)]:await go(x,y)
    ck((await st())[:2]==[4,2],'3 graves read')
    await E("()=>{for(let i=0;i<20;i++)__g.onKill('d4_'+i,11,__g.me.x,__g.me.y,[__g.my6()],'',0)}");ck((await st())[:2]==[4,3],'20 undead')
    await E("()=>{__g.onKill('d4_b',8,__g.me.x,__g.me.y,[__g.my6()],'',0)}");ck((await st())[:2]==[4,3],'other kills do not finish the boss step')
    await E("()=>{__g.onKill('d4_boss',__g.MAPS.dungeon.boss.t,__g.me.x,__g.me.y,[__g.my6()],'',0)}");ck((await st())[:2]==[4,4],'boss defeated')
    await E("()=>__g.warp('field',1700,1760)");await A.wait_for_timeout(2500)
    await lumi();ck((await st())[:2]==[5,0],'chapter 4 done')
    await E("()=>__g.sqUI()");await A.wait_for_timeout(300);await A.screenshot(path=SH+'sq4_journal.png')
    print('errs',errs[:3]);ck(not errs,'no errors');await b.close()
  print(f'{len(ok)} pass {len(bad)} fail');sys.exit(1 if bad else 0)
asyncio.run(main())
