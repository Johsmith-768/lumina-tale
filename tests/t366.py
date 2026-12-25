# v0.9.9924 paintings on the tomb's top wall: twelve, all different, drawn quickly, other maps unchanged
import asyncio,sys
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'FAIL',n,x)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[]
    for gfx in('2','0'):
      ctx=await b.new_context(viewport={'width':360,'height':700},device_scale_factor=3,locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-lang','th');localStorage.setItem('lumina-gfx','%s')"%gfx);await ctx.add_init_script(path='/tmp/fake3.js')
      A=await page(ctx,e,'A',sv('มะลิ','kn',90,'main',[],3000));await A.wait_for_timeout(1200);E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
      r=await E("(()=>{const H=new Set();let ms=0;for(let i=0;i<12;i++){const t=performance.now(),c=WL12(i,null,0,2);ms+=performance.now()-t;const d=c.getContext('2d').getImageData(0,0,c.width,c.height).data;let h='',s=0;for(let k=0;k<d.length;k+=388){h+=d[k]>>4;s+=d[k+3]>40}H.add(h);if(s<150)H.add('x')}return[H.size,ms/12]})()")
      T('12 different pictures (gfx %s)'%gfx,r[0]==12,r);T('time for one',r[1]<60,round(r[1],1))
      await E("(gUser=true,me.tut=9,me.gm=1,me.god=1,setMap('dungeon'),0)");n0=len(e);S=set()
      for x in(60,700,1040,1800,2340):
        await E("(me.x=me.tx=%d,me.y=me.ty=110,0)"%x);await A.wait_for_timeout(700);S.add(await E("Object.keys(DCACHE).filter(k=>k.startsWith('e:dungeont')).length"))
        px=await E("(()=>{const v=DCACHE['e:dungeont'+Math.floor(%d/512)];if(!v)return 0;const d=v.c.getContext('2d').getImageData(0,0,v.c.width,v.c.height).data;let n=0;for(let i=3;i<d.length;i+=4)n+=d[i]>0;return n/(d.length/4)})()"%x);T('wall is there at x=%d'%x,px>.7,round(px,2))
      print('pieces',S)
      for k in('cathedral','desert','tower'):
        await E("(setMap('%s'),me.x=me.tx=600,me.y=me.ty=130,0)"%k);await A.wait_for_timeout(500)
      T('no errors',len(e)==0,e[:2]);await ctx.close()
    await b.close()
  print('PASS' if not bad else 'FAILED',ok,'/',ok+bad)
asyncio.run(m())
