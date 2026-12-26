# v0.9.9937 glowing small things (garden, oasis) and particles are copied pictures: no blurred shadow per frame on any map, stores bounded, faster than before
import asyncio,sys
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
PG=sys.argv[1] if len(sys.argv)>1 else 'dbg'
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'FAIL',n,x)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();h.U='http://localhost:8765/%s.html'%PG;e=[]
    ctx=await b.new_context(viewport={'width':360,'height':648},device_scale_factor=3);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,e,'A',sv('m','rk',120,'main',[],900000,70));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    await E("(gUser=true,me.tut=9,me.gm=1,me.god=1,fpWarm=()=>true,0)")
    await E("(()=>{window.SH_=0;const P=CanvasRenderingContext2D.prototype;for(const n of['fill','stroke','fillRect','fillText']){const o=P[n];P[n]=function(...a){if(this.canvas===main.canvas&&this.shadowBlur>0)SH_++;return o.apply(this,a)}}return 1})()")
    for mp in await E("Object.keys(MAPS)"):
      await E("(()=>{setMap('%s');const s=MAP.garden||MAP.oasis;me.x=me.tx=s?s.x:WS/2;me.y=me.ty=s?s.y+40:WS/2;me.hp=9e4;return 1})()"%mp);await A.wait_for_timeout(2200)
      r=await E("(()=>{const L=[];for(let i=0;i<30;i++)draw0();SH_=0;for(let i=0;i<30;i++){const a=performance.now();draw0();g.getImageData(0,0,1,1);L.push(performance.now()-a)}L.sort((a,b)=>a-b);return[SH_/30,+L[15].toFixed(1),typeof GLOP==='object'?GLOP.size:-1,typeof DOTC==='object'?DOTC.size:-1]})()")
      T(mp,r[0]<1 and r[2]<=141 and r[3]<=61,r)
      if mp in('forest','desert'):
        await E("(()=>{window.draw0_=draw0;const t=now();now=()=>t-t%1e4+4321;for(let i=0;i<25;i++)draw0();draw0=()=>{};return 1})()");await A.wait_for_timeout(100);await A.screenshot(path=f'/tmp/o/t379_{PG}_{mp}.png');await E("(()=>{draw0=draw0_;now=()=>performance.now();return 1})()")
    T('no errors',not e,e[:2]);await b.close()
  print('PASS' if not bad else 'FAILED',ok,'/',ok+bad)
asyncio.run(m())
