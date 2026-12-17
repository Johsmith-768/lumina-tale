import asyncio,json,sys,statistics
from playwright.async_api import async_playwright
exec(open('/tmp/t16.py').read().split('async def main')[0])
T=open('/tmp/t80.py').read()
async def run(url,throttle):
  global U
  U=url;exec(T[T.find('async def page2'):T.find('async def main():')],globals())
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--disable-gpu-vsync'] if False else []);errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2);await ctx.add_init_script(path='/tmp/fake3.js')
    await ctx.add_init_script("try{localStorage.setItem('lumina-fps','30')}catch(e){}")
    A=await page2(ctx,errs,'A',sv('Johstar','rk',99,'roomP',[{'u':'w1','id':'wluna','q':1,'r':0,'c':[]}],1000,jlv=50))
    await A.evaluate("()=>{for(const x of [...__g.me.inv])try{__g.equip(x)}catch(e){}}")
    cdp=await ctx.new_cdp_session(A);await cdp.send('Emulation.setCPUThrottlingRate',{'rate':throttle})
    await A.evaluate("()=>{const me=__g.me;me.x=me.tx=1600;me.y=me.ty=1600}")
    await A.wait_for_timeout(3000)
    r=await A.evaluate("""()=>new Promise(res=>{const L=[];let last=-1;const me=__g.me;let dir=1;const iv=setInterval(()=>{dir=-dir;me.tx=me.x+dir*600},1500);
      const f=()=>{const v=__g.lastRaf;if(v!==last){L.push(v);last=v}if(L.length<160)requestAnimationFrame(f);else{clearInterval(iv);res(L)}};requestAnimationFrame(f)})""")
    d=[b2-a for a,b2 in zip(r,r[1:])][5:]
    off=sum(1 for x in d if abs(x-33.33)>4)
    print(url.split('/')[-1],'thr',throttle,'mean %.1f sd %.2f off-grid %d/%d min %.1f max %.1f'%(statistics.mean(d),statistics.pstdev(d),off,len(d),min(d),max(d)))
    await b.close()
async def main():
  for thr in (1,2):
    for u in ('dbg_old.html','dbg.html'):await run('http://localhost:8765/'+u,thr)
asyncio.run(main())
