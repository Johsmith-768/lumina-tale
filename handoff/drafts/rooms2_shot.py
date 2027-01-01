import sys,base64;sys.path.insert(0,'/tmp')
import h
from h import *
P='/home/claude/src/proj/';d=open(P+'handoff/drafts/rooms_draft.js').read()+open(P+'handoff/drafts/rooms2_draft.js').read();s=open('/tmp/srv/dbg.html').read();k=s.rindex("sxFit();renderSlots();");open('/tmp/srv/rooms2.html','w').write(s[:k]+"{"+d+"}\n"+s[k:]);h.U='http://localhost:8765/rooms2.html'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=3,locale='th-TH');A=await page(ctx,e,'x',sv('คุณ','kn',60,'main',[],486000,50));await A.wait_for_timeout(2000)
    await A.evaluate("s=>__g['(('+s+'))']","(me.tut=9,xmCalc=()=>0,xmApply(),0)");await A.wait_for_timeout(1500)
    for n,q in(('ra','__ra(3.4,1)'),('rb','__rb(3.4)'),('rc','__rc(3.4)')):open(f'/tmp/o/{n}.png','wb').write(base64.b64decode((await A.evaluate("()=>"+q)).split(',')[1]))
    print(await A.evaluate("()=>window.__re"),e[:2]);await b.close()
asyncio.run(main())
