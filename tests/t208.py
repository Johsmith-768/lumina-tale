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
    A=await page2(ctx,errs,'A',sv('Johstar','kn',60,'roomF',[],1000,jlv=50))
    await A.wait_for_timeout(2000);E=A.evaluate
    r=await E("()=>[50,45,40,35,30,20].map(l=>__g.xpLvK({lv:l}))");print(r)
    ck(r==[1,.7,.4,.1,.1,.1],'level gap multipliers')
    r=await E("()=>{const me=__g.me;me.exp=0;const m=__g.spawnMob(0,me.x+40,me.y,-1);const T=__g.MT[m.t];const e0=me.exp;__g.killMob(m);return [T.lv,T.exp,me.exp-e0]}");print(r)
    ck(r[2]<=max(1,r[1]*0.1*1.6),'low-level kill gives ~10% EXP')
    r=await E("()=>[document.title,getComputedStyle(document.getElementById('sxArt')).display,document.getElementById('start').classList.contains('noart')]");print(r)
    ck(r[0]=='Lumina Tale','title renamed');ck(r[2]==True,'art hidden once in game')
    print('errs',errs[:3]);ck(not errs,'no errors');await b.close()
  print(f'{len(ok)} pass {len(bad)} fail');sys.exit(1 if bad else 0)
asyncio.run(main())
