# ms per frame of whole-map drawing at fixed spots (run on two builds to compare)
import asyncio,sys
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ctx=await b.new_context(viewport={'width':390,'height':780},device_scale_factor=2,locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('มะลิ','kn',90,'main',[],100));EA=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);await EA("(gUser=true,me.tut=9,me.gm=1,me.god=1,0)");o={}
    for mp,x,y in(('field',1600,1690),('forest',1100,1700),('volcano',1400,1500),('mushwood',1200,1100),('canyon',1200,1300),('abyss',1300,1500),('dungeon',1200,1200),('cathedral',1300,1330),('tower',700,700),('starfall',1300,1500),('mfactory',1130,1000)):
      await EA("(setMap('%s'),me.x=me.tx=%d,me.y=me.ty=%d,0)"%(mp,x,y));await A.wait_for_timeout(2500)
      o[mp]=await EA("(()=>{const f=[],h=[];mobs.clear();for(let i=0;i<40;i++){const a=performance.now();draw0();const c=performance.now();g.getImageData(0,0,1,1);f.push(performance.now()-a);h.push(c-a)}f.sort((a,b)=>a-b);h.sort((a,b)=>a-b);return[+f[20].toFixed(1),+h[20].toFixed(1)]})()")
    print(o);await b.close()
asyncio.run(m())
