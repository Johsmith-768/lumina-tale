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
    import json as _j
    _o=_j.loads(sv('Johstar','kn',99,'roomE',[],1000,jlv=50));_o['slots'][0]['exp']=60000;sav=_j.dumps(_o)
    A=await page2(ctx,errs,'A',sav)
    await A.wait_for_timeout(2500);E=A.evaluate
    r=await E("()=>[__g.need(10)===__g.need0(10),__g.need(20)===__g.need0(20),__g.need(99),__g.need(119),__g.me.lv,__g.me.exp]");print(r)
    ck(r[0] and r[1],'levels 1-20 unchanged');ck(r[2]==1897700,'Lv99 bar');ck(r[4]==99 and r[5]==60000,'saved level and exp kept')
    r=await E("()=>{const me=__g.me;me.c='kn';me.lv=50;me.exp=0;__g.gainExp(75000,0);const a=me.lv;__g.gainExp(800,0);return [a,me.lv]}");print(r)
    ck(r==[50,51],'level up uses new bar')
    print('errs',errs[:3]);ck(not errs,'no errors');await b.close()
  print(f'{len(ok)} pass {len(bad)} fail');sys.exit(1 if bad else 0)
asyncio.run(main())
