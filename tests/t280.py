# v0.9.88 new Lumina statue: moved to the NW flower garden (SQS 1265,1265), new drawStatue, ground flower bed, no deco in the bed,
# chapter-1 statue spots follow SQS, renders before/after story end without errors.
import asyncio,sys,json
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
ok=0;bad=0
def chk(n,c):
    global ok,bad
    if c:ok+=1
    else:bad+=1
    print(('PASS ' if c else 'FAIL ')+n)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH');await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('รูปปั้น','kn',60,'main',[],100))
    chk('VER 0.9.88+',await A.evaluate("__g['(VER)']>='0.9.88'"))
    r=json.loads(await A.evaluate("__g['(JSON.stringify([SQS,typeof drawStatue0,drawStatue.toString().includes(\\'leaf crown\\')||drawStatue.toString().includes(\\'halo\\')]))']"));print(r)
    chk('SQS moved to 1265,1265',r[0]=={'x':1265,'y':1265})
    chk('new statue drawer active',r[1]=='function' and r[2])
    n=await A.evaluate("__g['(deco.filter(d=>Math.hypot(d.x-SQS.x,(d.y-SQS.y-20)/.5)<110).length)']");print('deco in bed',n)
    chk('no deco inside the flower bed',n==0)
    P=json.loads(await A.evaluate("__g['(JSON.stringify(SQC[1].steps.filter(s=>s.P&&s.map===\\'field\\').map(s=>s.P[0])))']"));print(P)
    chk('chapter-1 statue spots follow the statue',len(P)>0 and all(abs(x-1265)<80 and abs(y-1265)<80 for x,y in P))
    await A.evaluate("()=>{const m=__g.me;m.x=1265;m.y=1380;m.tx=m.x;m.ty=m.y;for(const k of [...__g.mobs.keys()])__g.mobs.delete(k)}");await A.wait_for_timeout(1500)
    await A.screenshot(path='/tmp/t280a.png')
    await A.evaluate("()=>{__g.me.sq={c:9,s:0,n:0,g:0}}");await A.wait_for_timeout(600);await A.screenshot(path='/tmp/t280b.png')
    chk('story done state',await A.evaluate("__g['(sqDone())']"))
    chk('no page errors '+str(errs[:2]),not errs)
    await b.close()
  print(f'{ok}/{ok+bad}')
asyncio.run(main())
