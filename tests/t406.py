# v0.99607 mountain top: day and night pictures, change of the time of day, pond, tree, memory, without a background thread
import asyncio,sys
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ok=n=0
    def T(t,c,x=''):
      nonlocal ok,n;n+=1;ok+=bool(c);print('OK  ' if c else 'FAIL',t,'' if c else x)
    async def new(init=''):
      ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=2,locale='th-TH');await ctx.add_init_script("window.__pkN=0;localStorage.setItem('lumina-lang','th');"+init);await ctx.add_init_script(path='/tmp/fake3.js')
      A=await page(ctx,e,'A',sv('ลูน่า','rk',120,'main',[],900000,42));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);await E("(me.tut=9,AUTORT=false,0)");return ctx,A,E
    ctx,A,E=await new();await E("(me.x=me.tx=1600,me.y=me.ty=3000,0)");await A.wait_for_timeout(5000);r=await E("[MAP.id,!!PKM.O,!!PKM.C,!!PKM.R,PKM.T.size]");T('near the way up: made ahead',r[1] and r[2] and r[3] and r[4]>=4,r)
    await E("(warping=false,warp('peak',900,1290),0)");await A.wait_for_timeout(2500);await E("(closeDlg(),0)")
    full="['PV','O','C','F','R','W'].every(k=>!!PKM[k])";T('all pictures of the day',await E(f"PKM.n===0&&{full}&&!PKM.B"))
    # night: made while the day still shows, then faded, then the day is given back
    await E("(window.PXL=[],window.__pkN=1,0)");r=[]
    for i in range(40):
      await A.wait_for_timeout(200);r.append(await E("[PKM.n,!!PKM.B,+((PKM.fa&&now()-PKM.fa)||0).toFixed(0)]"))
      if r[-1][0]==1:break
    T('night comes: other pictures ready first, then a fade',any(x[1] and x[2]>0 and x[0]==0 for x in r) and r[-1][0]==1,r[-6:]);T('then only the night is kept',await E(f"PKM.n===1&&{full}&&!PKM.B&&!PKM.fa"))
    await E("(window.__pkN=0,0)");await A.wait_for_timeout(700);await E("(window.__pkN=1,0)");await A.wait_for_timeout(6000);T('changed its mind: still in order',await E(f"{full}&&PKM.n===1&&!PKM.B&&!PKM.fa"),await E("[PKM.n,!!PKM.B,PKM.fa]"))
    # clock
    r=await E("(()=>{delete window.__pkN;const D=Date.now,o=[];for(const m of[0,14,15,15.5,19.5,19.9]){Date.now=()=>1e9*6e4*20+m*6e4;o.push(pkNight(),pkNight(20000))}const q=NGT;NGT='off';Date.now=()=>1e9*6e4*20+17*6e4;o.push(pkNight());NGT=q;Date.now=D;window.__pkN=1;return o})()");T('clock of the field, 20 s ahead, off by the setting',r==[0,0,0,0,0,1,1,1,1,0,0,0,0],r)
    # pond
    r=await E("(()=>{const o=[];for(const[x,y,X,Y]of[[300,1060,760,1060],[500,900,500,1250],[760,1100,280,1040]]){me.x=x;me.y=y;me.tx=X;me.ty=Y;let inn=0,k=0;for(;k<900;k++){const dx=me.tx-me.x,dy=me.ty-me.y,d=Math.hypot(dx,dy);if(d<4)break;me.x+=dx/d*4;me.y+=dy/d*4;pkClamp();if(pkPondK(me.x,me.y)<.995)inn++}o.push([inn,k<900])}me.tx=500;me.ty=1060;pkClamp();o.push(pkPondK(me.tx,me.ty)>=.999);return o})()");T('round the pond, never through it, never stuck',r==[[0,True],[0,True],[0,True],True],r)
    T('no small tree in the pond, the stream or below the big tree',await E("deco.every(d=>pkPondK(d.x,d.y)>1.2&&!PKC.near(d.x,d.y,30))"))
    await E("(me.x=me.tx=800,me.y=me.ty=520,cam.x=800,cam.y=520,0)");await A.wait_for_timeout(1200);a=await E("PKM.ta");await E("(me.y=me.ty=720,0)");await A.wait_for_timeout(1200);c=await E("PKM.ta");T('the tree lets you see who is behind it',a<.5 and c==1,[a,c])
    # the top of the screen is sky, not a dark strip
    await E("(me.x=me.tx=880,me.y=me.ty=430,window.__pkN=0,0)");await A.wait_for_timeout(8000);r=await E("(()=>{const d=g.getImageData(cv.width*.55|0,4,1,1).data;return[...d]})()");T('sky up to the top',r[2]>180 and r[2]>=r[0]-6,r);await A.screenshot(path='/tmp/o/t406.png')
    await E("(warping=false,warp('forest',900,900),0)");await A.wait_for_timeout(1500);r=await E("(PKM.free(),[!!PKM.O,PKM.T.size,!!PKM.B])");T('given back after leaving',r==[False,0,False],r);await ctx.close()
    # made by day near the way, but night when I go up
    ctx,A,E=await new();await E("(me.x=me.tx=1600,me.y=me.ty=3000,0)");await A.wait_for_timeout(4000);await E("(window.__pkN=1,0)");await A.wait_for_timeout(4000);T('evening came while I waited below: night pictures',await E("PKM.n===1&&!!PKM.O"));await ctx.close()
    ctx,A,E=await new("window.OffscreenCanvas=undefined;");await E("(warping=false,warp('peak',900,1290),0)");await A.wait_for_timeout(9000);T('without a background thread: in small steps',await E(f"PKM.wk()===false&&{full}"),await E("[PKM.wk(),!!PKM.O,!!PKM.C,PKM.T.size]"));await ctx.close()
    T('no page errors',not e,e[:2]);print(f'{ok}/{n}');await b.close()
asyncio.run(m())
