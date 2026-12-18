# v0.9.66 GM device test: buttons, 7 setups measured, every patch undone afterwards, opaque canvas flag after reload
import asyncio,json,sys
from playwright.async_api import async_playwright
exec(open('/tmp/t16.py').read().split('async def main')[0])
T=open('/tmp/t80.py').read();exec(T[T.find('async def page2'):T.find('async def main():')])
ok=[];bad=[]
def ck(c,m):(ok if c else bad).append(m);print(('PASS ' if c else 'FAIL ')+m)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2);await ctx.add_init_script(path='/tmp/fake3.js')
    await ctx.add_init_script("try{localStorage.setItem('lumina-lang','th');localStorage.setItem('lumina-perf','1')}catch(e){}")
    A=await page2(ctx,errs,'A',sv('Gpu','kn',60,'roomGP',[],1000,jlv=50))
    await A.wait_for_timeout(2500);E=A.evaluate
    await E("()=>{__g.me.tut=0;__g.me.god=1;__g.cloud.gm=true;__g.PERF=true}")
    # unit: patches switch and restore
    r=await E("""()=>{const c=document.createElement('canvas').getContext('2d');__g.gpSet({ns:1,nl:1,na:1,nh:1});c.shadowBlur=9;c.globalCompositeOperation='lighter';
      const a=[c.shadowBlur,c.globalCompositeOperation,__g.atmo===__g.GPO.atmo,document.body.classList.contains('gpNoHud'),document.getElementById('atmo').style.visibility];
      __g.gpSet({});c.shadowBlur=9;c.globalCompositeOperation='lighter';return a.concat([c.shadowBlur,c.globalCompositeOperation,__g.atmo===__g.GPO.atmo,__g.darkness===__g.GPO.darkness,__g.emiPass===__g.GPO.emiPass,document.body.classList.contains('gpNoHud'),document.getElementById('atmo').style.visibility])}""")
    ck(r==[0,'source-over',False,True,'hidden',9,'lighter',True,True,True,False,''],'setups switch on and fully restore '+str(r))
    # GM buttons
    await E("()=>{__g.gmTab='say';__g.gmUI2()}");await A.wait_for_timeout(400)
    r=await E("()=>[!!document.querySelector('[data-gmgpu]'),(document.querySelector('[data-gmcvop]')||{}).textContent]")
    ck(r[0] and r[1] and 'ปิด' in r[1],'GM shows test + opaque-canvas buttons '+str(r))
    await A.click('[data-gmgpu]');await A.wait_for_timeout(1500)
    r=await E("()=>[__g.GP.on,!!document.getElementById('gpP'),__g.dlgKind||'']")
    ck(r[0]==1 and r[1] and r[2]!='gmt','probe starts, dialog closed, panel shown '+str(r))
    await A.wait_for_timeout(39000)
    r=await E("()=>[__g.GP.on,__g.GP.res.map(x=>[x[0],Math.round(x[1]),+x[2].toFixed(1),+x[3].toFixed(1),Math.round(x[4])]),document.getElementById('gpP').textContent.includes('เสร็จแล้ว'),!!localStorage.getItem('lumina-gpuprobe')]")
    for row in r[1]:print(row)
    ck(r[0]==0 and len(r[1])==7 and all(x[1]>0 for x in r[1]),'7 setups measured')
    ck(r[2] and r[3],'panel says done + result saved')
    r=await E("()=>{const c=document.createElement('canvas').getContext('2d');c.shadowBlur=4;return [c.shadowBlur,document.body.classList.contains('gpNoHud'),__g.atmo===__g.GPO.atmo,__g.cv.width===Math.round(__g.W*__g.DPR)||__g.cv.width===(__g.W*__g.DPR|0)]}")
    ck(r==[4,False,True,True],'everything restored after the run '+str(r))
    await A.screenshot(path='/tmp/t256_panel.png')
    await A.click('#gpX');await A.wait_for_timeout(200)
    ck(not await E("()=>!!document.getElementById('gpP')"),'close button removes panel')
    # opaque canvas toggle + reload
    await E("()=>{__g.gmTab='say';__g.gmUI2()}");await A.wait_for_timeout(300)
    await A.click('[data-gmcvop]');await A.wait_for_timeout(300)
    r=await E("()=>[localStorage.getItem('lumina-cvop'),(document.querySelector('[data-gmcvop]')||{}).textContent]")
    ck(r[0]=='1' and 'เปิด' in r[1],'opaque toggle saved '+str(r))
    B=await page2(ctx,errs,'B',sv('Gpu2','kn',60,'roomGP2',[],1000,jlv=50))
    await B.wait_for_timeout(3000)
    r=await B.evaluate("()=>{const a=__g.main.getContextAttributes();const d=__g.main.getImageData(__g.cv.width>>1,__g.cv.height>>1,1,1).data;return [a.alpha,__g.CVOP,d[0]+d[1]+d[2]]}")
    ck(r[0]==False and r[1]==1 and r[2]>30,'after reload: canvas opaque and drawing '+str(r))
    await B.screenshot(path='/tmp/t256_opaque.png')
    ck(not errs,'page errors: %d %s'%(len(errs),errs[:2]))
    await b.close()
  print('pass %d/%d'%(len(ok),len(ok)+len(bad)))
asyncio.run(main())
