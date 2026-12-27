# v0.9.69: plain refine glow back (batching removed), auto glow-off covers weapons + แสงอรุณ wings, paired probe with
# auto 30-lock/glow-off paused, 1x resolution via resize(), perf bar shows the 30 lock, DRS step-back reachable
import asyncio,json
from playwright.async_api import async_playwright
exec(open('/tmp/t16.py').read().split('async def main')[0])
T=open('/tmp/t80.py').read();exec(T[T.find('async def page2'):T.find('async def main():')])
ok=[];bad=[]
def ck(c,m):(ok if c else bad).append(m);print(('PASS ' if c else 'FAIL ')+m)
CNT=r"""(ov)=>{const P=CanvasRenderingContext2D.prototype,M=__g.main,ops=['fill','stroke','fillRect','drawImage','fillText','strokeText'],orig={};let n=0;
 for(const k of ops){orig[k]=P[k];P[k]=function(){if(this.shadowBlur>0)n++;return orig[k].apply(this,arguments)}}
 const o=Object.assign({},__g.me,{mv:false,wk:0,f:1,atkA:-1e9,castP:null,sit:false,dead:false,ey:'',ws:'',skn:'',hv:'',wr:0,ar:0},ov);const sv=__g.g;__g.PCOFF=1;
 try{__g.g=M;M.save();M.setTransform(2,0,0,2,200,400);__g.drawChar(o.c,o,1234);M.restore()}finally{__g.g=sv;__g.PCOFF=0;for(const k of ops)P[k]=orig[k]}return n}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2);await ctx.add_init_script(path='/tmp/fake3.js')
    await ctx.add_init_script("try{localStorage.setItem('lumina-lang','th');localStorage.setItem('lumina-gfx','2');localStorage.setItem('lumina-perf','1')}catch(e){}")
    A=await page2(ctx,errs,'A',sv('Glow','rk',120,'roomG9',[],1000,jlv=70))
    await A.wait_for_timeout(2500);E=A.evaluate
    r=await E("()=>[typeof __g.GB,typeof __g.GBOFF,typeof __g.gbBegin]")
    ck(r==['undefined','undefined','function'],'batching removed '+str(r))
    for lab,ov in [('wr10',{'c':'rk','wt':'sword','wr':10}),('lumina',{'c':'rk','skn':'lumina'})]:
      await E("()=>{__g.NOGLW=0}");on=await E(CNT,ov);await E("()=>{__g.NOGLW=1}");off=await E(CNT,ov);await E("()=>{__g.NOGLW=0}")
      ck(on>=10 and off==0,'%s: glow on %d blur passes, auto glow-off %d'%(lab,on,off))
    # perf bar shows the 30 lock
    await E("()=>{__g.cloud.gm=true;__g.PERF=true;__g.FPSC=1}");await A.wait_for_timeout(2600)
    r=await E("()=>[__g.FPSC,__g.PF.el&&__g.PF.el.textContent.split('ping')[0]]");print(r);r=r[1];await E("()=>{__g.FPSC=0}")
    ck(r and 'ล็อก30' in r,'perf bar shows the 30 lock')
    # 1x resolution through resize()
    r=await E("()=>{__g.GPLR=1;__g.resize();const a=[__g.DPR,__g.cv.width===__g.W];__g.GPLR=0;__g.resize();return a.concat([__g.DPR])}")
    ck(r[0]==1 and r[1] and r[2]>1,'1x test resolution via resize and back '+str(r))
    # probe: paired runs, auto lock + glow-off paused and restored
    await E("()=>{__g.NOGLW=1;__g.FPSC=1;__g.gpuProbe()}");await A.wait_for_timeout(1500)
    r=await E("()=>[__g.GP.on,__g.NOGLW,__g.FPSC]")
    ck(r==[1,0,0],'probe pauses glow-off and 30 lock '+str(r))
    for _ in range(130):
      await A.wait_for_timeout(1000)
      if not await E("()=>__g.GP.on"):break
    print(await E("()=>[__g.NOGLW,__g.FPSC]"))
    r=await E("()=>[__g.GP.on,__g.GP.res.length,__g.GP.base.length,__g.GP.res.map(x=>[x[0],Math.round(x[1]),Math.round(x[2]),Math.round(x[3])]),__g.NOGLW,__g.FPSC,document.getElementById('gpP').textContent]")
    for x in r[3]:print(x)
    ck(r[0]==0 and r[1]==10 and r[2]==10 and all(abs(x[3]-(x[1]-x[2]))<=1 for x in r[3]),'10 setups each paired with a normal run')
    ck(r[4]==1 and r[5]==1,'glow-off and 30 lock restored after the test')
    ck('ตกลง = เครื่องร้อน' in r[6] and 'เสร็จแล้ว' in r[6],'panel shows normal drift line + done')
    await A.screenshot(path='/tmp/t259_panel.png')
    ck(not errs,'page errors: %d %s'%(len(errs),errs[:2]))
    await b.close()
  print('pass %d/%d'%(len(ok),len(ok)+len(bad)))
asyncio.run(main())
