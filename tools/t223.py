import asyncio,json
from playwright.async_api import async_playwright
exec(open('/tmp/t16.py').read().split('async def main')[0])
T=open('/tmp/t80.py').read();exec(T[T.find('async def page2'):T.find('async def main():')])
ok=[];bad=[]
def ck(c,m):(ok if c else bad).append(m);print(('PASS ' if c else 'FAIL ')+m)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':844});await ctx.add_init_script(path='/tmp/fake3.js')
    d=json.loads(sv('Johstar','wl',120,'roomWK',[{'u':'w1','id':'astaff','q':1,'r':10}],1000,jlv=50))
    d['slots'][0]['wk']={'k':'old','have':1,'need':1,'cl':0};d['slots'][0]['eq']={'weapon':'w1'}
    A=await page2(ctx,errs,'A',json.dumps(d))
    await A.wait_for_timeout(1500);E=A.evaluate
    await E("()=>{__g.MAP.dark=1;__g.GFX=2;__g.me.tut=0}")
    await E("()=>{__g.me.wk={k:'old',have:1,need:1,cl:0}}")
    await E("()=>{const me=__g.me;me.tx=me.x+300}");await A.wait_for_timeout(800)
    r=await E("()=>[typeof __g.me.wk,isFinite(__g.me.wk),__g.me.wkq&&__g.me.wkq.have,__g.ERRL.length]");print(r)
    ck(r[0]=='number' and r[1] and r[3]==0,f'walking works with an old weekly save {r}')
    ck(r[2]==1,'weekly progress moved to wkq')
    r=await E("()=>{const s=__g.ser();return [!!s.wkq,'wk' in s]}");ck(r==[True,False],f'saved as wkq {r}')
    # weekly UI path after the fix keeps walking intact
    await E("()=>{const me=__g.me;me.wkq=null}");await E("()=>{const me=__g.me;me.tx=me.x-300}");await A.wait_for_timeout(800)
    r=await E("()=>[typeof __g.me.wk,__g.ERRL.length]");ck(r==['number',0],f'still fine {r}')
    ck(not errs,f'no page errors {errs[:2]}')
    await b.close()
  print(f'\n{len(ok)} pass, {len(bad)} fail');print('ERR',bad)
asyncio.run(main())
