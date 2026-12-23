import asyncio,sys
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
from PIL import Image
D='/home/claude/mock/scene4/'
s=open('/tmp/srv/dbg.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:70]);s=s.replace(a,b)
r("const NEWS=[",open(D+'edge.js').read()+"\nconst NEWS=[")
r("g.fillRect(ax,ay,Math.min(WS,x1)-ax,Math.min(WS,y1)-ay);","if(!(window.__new&&edgeBack())){if(GNT[MAP.id])g.fillStyle=grdPat(GNT[MAP.id]);g.fillRect(ax,ay,Math.min(WS,x1)-ax,Math.min(WS,y1)-ay)}if(window.__new)edgeRim();")
r("pfm(2);tpOver(t,vis);","pfm(2);if(window.__new)edgeFog();tpOver(t,vis);")
r("genWorld(MAP);tpGen();","genWorld(MAP);if(window.__new)edgeGen();tpGen();")
s=s.replace('xmSnowOn=()=>XMA===1&&','xmSnowOn=()=>!window.__ns&&XMA===1&&')
open('/tmp/srv/sc4.html','w').write(s);h.U='http://localhost:8765/sc4.html'
MP={'field':(1500,130),'field2':(3090,2300),'forest':(120,1900),'desert':(120,150),'icecastle':(2290,140),'mushwood':(130,2280),'volcano':(130,2480),'canyon':(2280,2290),'starfall':(140,2480),'abyss':(140,160),'tower':(150,170),'dungeon':(900,140),'cathedral':(1000,150),'mfactory':(130,140),'dungeon2':(2290,2300),'arena':(1860,1880)}
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ctx=await b.new_context(viewport={'width':390,'height':780},device_scale_factor=2,locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('มะลิ','kn',90,'main',[],100));EA=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);await EA("(gUser=true,me.tut=9,window.__duskT=0,window.__ns=1,me.gm=1,me.god=1,0)")
    await A.add_style_tag(content='body>*:not(canvas):not(#game){visibility:hidden!important}')
    for k in (sys.argv[1:] or MP):
      x,y=MP[k];T=Image.new('RGB',(1580,1300),(255,255,255));mp=k.rstrip('2')
      for i in(0,1):
        await A.evaluate("v=>{window.__new=v}",i);await EA("(setMap('%s'),me.x=me.tx=%d,me.y=me.ty=%d,0)"%(mp,x,y));await A.wait_for_timeout(1700);await A.screenshot(path='/tmp/s.png');T.paste(Image.open('/tmp/s.png').convert('RGB').crop((0,130,780,1430)),(i*800,0))
      T.save(D+k+'.png')
    print(errs[:3]);await b.close()
asyncio.run(m())
