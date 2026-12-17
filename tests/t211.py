import asyncio,json,sys
from playwright.async_api import async_playwright
exec(open('/tmp/t16.py').read().split('async def main')[0])
T=open('/tmp/t80.py').read();exec(T[T.find('async def page2'):T.find('async def main():')])
ok=[];bad=[]
def ck(c,m):(ok if c else bad).append(m);print(('PASS ' if c else 'FAIL ')+m)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':844});await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page2(ctx,errs,'A',sv('Johstar','kn',40,'roomBK',[],1000,jlv=50))
    await A.wait_for_timeout(2000);E=A.evaluate
    await E("()=>localStorage.removeItem('lumina-snap')")
    r=await E("()=>{__g.save(true);const a=__g.snapAll().length;__g.save(true);const b=__g.snapAll().length;const d=__g.ser();__g.snapTake(d,true);const c=__g.snapAll().length;const d2=__g.ser();d2.lv=10;const x=__g.snapTake(d2,true);return [a,b,c,x,__g.snapAll().length]}");print(r)
    ck(r==[1,1,2,False,2],'snapshot every 10 min, forced, skip level drop')
    r=await E("()=>{const d=__g.ser();for(let i=0;i<5;i++)__g.snapTake(d,true);return __g.snapAll().filter(x=>x.n==='Johstar').length}");ck(r==3,'max 3 per character')
    # hit feel
    r=await E("()=>{const me=__g.me;const m=__g.spawnMob(0,me.x+40,me.y,-1);m.crT=performance.now();__g.hitFeel(m);return [!!m.kbT,m.hsD]}");print(r);ck(r[1]==95,'crit hit-stop longer')
    await A.wait_for_timeout(300)
    r=await E("()=>{const S={c:document.createElement('canvas')};S.c.width=10;S.c.height=10;const w=__g.mobWhite(S);return w.width}");ck(r==10,'white silhouette')
    # restore a lost character from a snapshot on the select screen
    await A.evaluate("()=>location.reload()");await A.wait_for_timeout(2500)
    r=await A.evaluate("()=>{const sl=__g.slots;const i=sl.findIndex(x=>x&&x.n==='Johstar');sl[i]=null;__g.writeLocal();__g.bakUI(false);const bt=document.querySelector('#bakUI [data-bk=snap]');if(!bt)return 'nobtn';bt.click();const sl2=__g.slots;return sl2.some(x=>x&&x.n==='Johstar')}")
    print(r);ck(r==True,'restore lost character from automatic backup')
    print('errs',errs[:3]);ck(not errs,'no errors');await b.close()
  print(f'{len(ok)} pass {len(bad)} fail');sys.exit(1 if bad else 0)
asyncio.run(main())
