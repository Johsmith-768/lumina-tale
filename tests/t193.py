exec(open('/tmp/t80.py').read().split('\nasync def main')[0])
# v0.8.35: resolution change never shows a blank frame; no ping-pong under a steady load
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2.6);await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page2(ctx,errs,'A',sv('Alice','kn',99,'roomT93',[],1000,jlv=50))
    await A.wait_for_timeout(1500)
    # sample the canvas centre every animation frame: a resize between frames leaves it fully transparent/blank
    r=await A.evaluate("""()=>new Promise(res=>{const c=document.querySelector('canvas');const x=document.createElement('canvas');x.width=x.height=1;const xx=x.getContext('2d');let blank=0,n=0,ws=new Set();
      const busy=()=>{const e=performance.now()+(n<400?30:2);while(performance.now()<e){}};
      function f(){busy();xx.clearRect(0,0,1,1);xx.drawImage(c,c.width/2,c.height/2,1,1,0,0,1,1);const d=xx.getImageData(0,0,1,1).data;if(d[3]===0)blank++,ws.add('B'+n+':'+c.width);ws.add(c.width);n++;if(n<700)requestAnimationFrame(f);else res([blank,[...ws]])}requestAnimationFrame(f)})""")
    print('blank frames, canvas widths seen',r);assert r[0]==0
    print('errs',errs);assert not errs
    await b.close();print('PASS t193')
asyncio.run(main())
