import sys,base64;sys.path.insert(0,'/tmp')
import h
from h import *
D='/home/claude/src/proj/handoff/drafts/'
s=open('/tmp/srv/dbg.html').read();k=s.rindex("sxFit();renderSlots();");open('/tmp/srv/town5.html','w').write(s[:k]+"{"+open(D+"town4_draft.js").read()+"}\n"+s[k:]);page.__globals__['U']='http://localhost:8765/town5.html'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':900,'height':900},device_scale_factor=2,locale='th-TH');A=await page(ctx,e,'x',sv('คุณ','kn',60,'main',[],1000,50))
    await A.evaluate("()=>__g['((me.tut=9,me.x=me.tx=1600,me.y=me.ty=1700,0))']");await A.wait_for_timeout(5000)
    for k in 'FBLGMS':open(f'/tmp/o/fk{k}.png','wb').write(base64.b64decode((await A.evaluate("k=>window.__fk(k,7)",k)).split(',')[1]))
    for n,N in(('f1',0),('f2',1)):
      if len(sys.argv)>1:break
      u=await A.evaluate("n=>{window.__folk=1;window.__night=n;return window.__town(2,1560,1580)}",N);open(f'/tmp/o/{n}.png','wb').write(base64.b64decode(u.split(',')[1]))
    print(await A.evaluate("()=>[window.__te,window.__ie]"),e[:3]);await b.close()
asyncio.run(main())
