import asyncio,json,sys
from playwright.async_api import async_playwright
exec(open('/tmp/pf8.py').read().split('async def run')[0])
async def run(page,thr):
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':412,'height':860},device_scale_factor=2.6,has_touch=True,is_mobile=True,locale='th-TH');await ctx.add_init_script(path='/tmp/fake3.js');await ctx.add_init_script("localStorage.setItem('lumina-hint-menu','1')")
    globals()['U']='http://localhost:8765/'+page
    ids=['dagger','blade','cotton','hood','sandal','catband','ring','tsword85','w4swd','c_gloop','red','jel']
    inv=[{'u':'x%d'%i,'id':ids[i%len(ids)],'q':1 if i%12<10 else 50,'r':i%11 if i%12<9 else 0,'c':[]} for i in range(200)]
    st={'inv':[{'u':'s%d'%i,'id':ids[i%10],'q':1,'r':i%11,'c':[]} for i in range(550)],'z':5,'ts':1,'cap':600}
    await ctx.add_init_script("localStorage.setItem('lumina-storage',"+json.dumps(json.dumps(st))+")")
    P=await page2(ctx,errs,'A',sv('ทดสอบ','gx',110,'roomPFc',inv,0,jlv=50),keepstor=True)
    cdp=await ctx.new_cdp_session(P);await cdp.send('Emulation.setCPUThrottlingRate',{'rate':thr})
    await P.wait_for_timeout(12000)
    await P.evaluate("()=>{for(const k in __T)delete __T[k]}")
    print(await P.evaluate(FT,15000))
    r=await P.evaluate("()=>__T");
    for k,v in sorted(r.items(),key=lambda x:-x[1]['m']):print('%-12s n=%4d avg=%6.2f max=%7.1f'%(k,v['n'],v['s']/v['n'],v['m']))
    print(await P.evaluate("()=>JSON.stringify((window.__MB||[]).slice(-60))"));print(errs[:2]);await b.close()
asyncio.run(run(sys.argv[1],int(sys.argv[2])))
