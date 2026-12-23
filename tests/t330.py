# v0.9.969 map edges: every map, four corners: nothing plain left outside, pictures ready, walking limits unchanged, frame cost at the edge, no errors (arg = picture folder)
import asyncio,sys
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ok=0;n=0
    def chk(c,msg):
      nonlocal ok,n;n+=1;ok+=bool(c);print('OK ' if c else 'FAIL',msg)
    ctx=await b.new_context(viewport={'width':390,'height':780},device_scale_factor=2,locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('มะลิ','kn',120,'main',[],100));EA=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    await EA("(gUser=true,me.tut=9,window.__duskT=0,me.gm=1,me.god=1,0)")
    MS="(()=>{mobs.clear();const f=[];for(let i=0;i<24;i++){const a=performance.now();draw0();g.getImageData(0,0,1,1);f.push(performance.now()-a)}f.sort((a,b)=>a-b);return +f[12].toFixed(1)})()"
    for mp in('field','forest','arena','mushwood','desert','icecastle','volcano','canyon','starfall','abyss','tower','dungeon','cathedral','mfactory','peak'):
      ws=await EA("(setMap('%s'),WS)"%mp);mid=ws//2;out=[];await EA("(me.x=me.tx=%d,me.y=me.ty=%d,0)"%(mid,mid-250));await A.wait_for_timeout(700);[await A.wait_for_timeout(250) for _ in range(40) if await EA("PWQ.length")];c0=await EA(MS)
      for i,(x,y) in enumerate(((60,60),(ws-60,60),(60,ws-60),(ws-60,ws-60))):
        await EA("(me.x=me.tx=%d,me.y=me.ty=%d,cam.x=me.x,cam.y=me.y-26,0)"%(x,y));await A.wait_for_timeout(500);out.append(await EA(MS))
        if len(sys.argv)>1:await A.screenshot(path='%s/e_%s_%d.png'%(sys.argv[1],mp,i))
      q=await EA("({q:PWQ.length,mb:+(Object.values(DCACHE).reduce((a,s)=>a+s.c.width*s.c.height*4,0)/1e6).toFixed(1),n:deco.length})");chk(q['q']==0,'%s middle %s ms, corners %s ms, store %s MB, props %d'%(mp,c0,out,q['mb'],q['n']))
    await EA("(setMap('volcano'),me.gm=0,me.x=300,me.y=300,me.tx=-400,me.ty=300,me.at=0,0)");await A.wait_for_timeout(3500);x=await EA("me.x");chk(0<x<80,'cannot walk into the lava sea (x=%.0f)'%x)
    r=await EA("(()=>{setMap('starfall');setGfx(0);me.x=me.tx=100;me.y=me.ty=100;cam.x=100;cam.y=74;draw0();draw0();const q=DCACHE['v:stars'],w=q?q.T:[Object.keys(DCACHE).length,cam.x,GFX];setGfx(2);return w})()");chk(r==512,'low graphics use the small far view %s'%r)
    chk(not errs,'no page errors %s'%errs[:3]);print(f'{ok}/{n}');await b.close()
asyncio.run(m())
