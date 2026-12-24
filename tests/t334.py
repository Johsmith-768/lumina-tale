# v0.9.973 automatic 30 fps lock: loading time after entering / changing map is not counted, a phone that recovers is unlocked after ~25 s, a slow one is tried less and less often, sharpness comes back
import asyncio,sys
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ctx=await b.new_context(viewport={'width':360,'height':780},device_scale_factor=2,locale='th-TH');await ctx.add_init_script("window.__fpaT=1;localStorage.setItem('lumina-gfx','2');localStorage.removeItem('lumina-fps')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('มะลิ','kn',90,'main',[],100));EA=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);ok=n=0
    def chk(c,l):
      nonlocal ok,n
      n+=1;ok+=bool(c);print('OK ' if c else 'FAIL',l,flush=True)
    # simulated clock: feed frames at a chosen rate; while locked only every other frame reaches the counter, as in draw()
    await EA("""(()=>{const o=fpsAuto;window.__real=o;fpsAuto=()=>{};window.__fm=fpMap;fpMap=()=>{};window.__go=(S,fps)=>{const lg=[];let last=FPSC;for(const e=S.t+S.sec*1000;S.t<e;S.t+=1000/fps(S.t-S.t0)){__fm(S.t);__real(S.t);if(FPSC!==last){lg.push([+((S.t-S.t0)/1000).toFixed(0),FPSC]);last=FPSC}}return lg};window.__new=()=>{Object.assign(FPA,{t0:0,n:0,cap:0,probe:0,test:0,slow:0,st:0,map:null,w:25000,ok:0});FPSC=0;return{t:1e6,t0:1e6,sec:0}};return 0})()""")
    r=await EA("(()=>{const S=__new();S.sec=120;return __go(S,t=>t<10000?35:60)})()");chk(r==[],'10 slow seconds after entering do not lock %s'%r)
    r=await EA("(()=>{const S=__new();S.sec=20;__go(S,t=>60);const m0=MAP;MAP=MAPS.dungeon;const t1=S.t-S.t0;S.sec=60;const l=__go(S,t=>t-t1<10000?35:60);MAP=m0;return l})()");chk(r==[],'10 slow seconds after a map change do not lock %s'%r)
    r=await EA("(()=>{const S=__new();S.sec=120;return __go(S,t=>t<30000?38:60)})()");chk(len(r)==2 and r[0][1]==1 and 15<=r[0][0]<=24 and r[1][1]==0 and r[1][0]-r[0][0]<=32,'slow, then fine: locked and free again in about 25-30 s %s'%r)
    r=await EA("(()=>{const S=__new();S.sec=900;return __go(S,t=>40)})()");L=[a for a,v in r if v==1];g=[L[i+1]-L[i] for i in range(len(L)-1)];chk(len(L)>=5 and g==sorted(g) and g[-1]>=175 and sum((r[i+1][0]-r[i][0]) for i in range(1,len(r)-1,2))<=5*len(L),'always slow: tries get rarer %s'%g)
    r=await EA("(()=>{const S=__new();S.sec=60;__go(S,t=>40);setFpm('60');const a=[FPSC,FPA.w];setFpm('auto');return a})()");chk(r==[0,25000],'choosing 60 lifts the lock %s'%r)
    # sharpness, real clock: a busy page drops it, a free one brings it back
    await EA("(FPA.st=-1e6,window.__b=1,(function f(){if(window.__b===1){const t=performance.now();while(performance.now()-t<34);}if(window.__b)requestAnimationFrame(f)})(),0)");await A.wait_for_timeout(16000);lo=await EA("DRS")
    await EA("(window.__b=0,0)");hi=lo
    for i in range(16):
      await A.wait_for_timeout(5000);hi=await EA("DRS")
      if hi==1:break
    chk(lo<1,'slow frames lower the sharpness (%.2f)'%lo);print('   back to %.2f after %d s (needs a machine that draws under 18 ms)'%(hi,(i+1)*5));chk(hi>lo,'sharpness comes back (%.2f)'%hi)
    chk(not errs,'no page errors %s'%errs[:2]);print('%d/%d'%(ok,n));await b.close()
asyncio.run(m())
