import sys;sys.path.insert(0,'/tmp')
from h import *
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=3,has_touch=True,is_mobile=True,locale='th-TH')
    A=await page(ctx,e,'x',sv('m','rg',120,'main',[{'u':'a','id':'stbow','q':1,'r':9},{'u':'c','id':'darmor','q':1,'r':9},{'u':'w','id':'wprism','q':1}],9000,50,{'basic':9}));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    await E("(me.tut=9,me.eq={...me.eq,weapon:'a',armor:'c',wing:'w'},me._eb=null,warping=false,warp('peak',900,1290),0)");await A.wait_for_timeout(1500);await E("(closeDlg(),HWK='',window.__wm=[],0)")
    await E("(()=>{const f=hWone;hWone=function(...a){const n=HFN,t=performance.now();const r=f.apply(this,a);if(HFN>n)window.__wm.push(+(performance.now()-t).toFixed(1));return r};return 0})()")
    for i in range(6):
      await A.wait_for_timeout(6000);print(await E("[HWI,HWJ.length,window.__wm.length,Math.max(0,...window.__wm),mobs.size,+HMC.toFixed(1)]"))
    print(e[:2]);await b.close()
asyncio.run(main())
