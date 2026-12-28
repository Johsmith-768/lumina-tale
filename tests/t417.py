# v0.99620: changing the sharpness must not redraw my own poses (was ~30 per step); then node tests/t417_sharp.js
import asyncio,sys,json
sys.path.insert(0,'/tmp')
from h import sv
from playwright.async_api import async_playwright
async def m():
  PG='dbg'
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=3);await ctx.add_init_script(path='/tmp/fake3.js')
    d=json.loads(sv('m','bs',99,'main',[{'u':'w1','id':'mace','q':1,'r':10,'c':[]},{'u':'a1','id':'cotton','q':1,'r':10,'c':[]}],900000,50,{'basic':9,'aid':1}));d['slots'][0]['map']='field';d['slots'][0]['eq']={'weapon':'w1','armor':'a1'}
    await ctx.add_init_script("if(!sessionStorage.getItem('__ld')){sessionStorage.setItem('__ld','1');localStorage.setItem('lumina-gfx','2');localStorage.setItem('lumina-online-v2',%s)}"%json.dumps(json.dumps(d)))
    A=await ctx.new_page();A.on('pageerror',lambda x:e.append(str(x)));await A.goto('http://localhost:8765/%s.html'%PG);await A.wait_for_timeout(500);await A.click('#sxTitle');E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);await A.wait_for_timeout(12000)
    await A.click('#bEnter');await A.wait_for_timeout(300);await A.click('[data-sx=lcode]');await A.fill('#lbCode','main');await A.click('[data-sx=lcodego]');await A.wait_for_function("()=>__g.me&&__g.MAP")
    await E("(me.tut=9,me.god=1,0)");await A.wait_for_timeout(9000)
    await E("(()=>{window.O_=0;window.OM_=0;const d=drawPlayer;drawPlayer=function(o){const t=performance.now();try{return d.apply(this,arguments)}finally{const x=performance.now()-t;if(HFN!==window.H_){O_+=x;OM_=Math.max(OM_,x);window.H_=HFN}}};return 0})()")
    print('##',PG);tot=[0]
    async def w(tag):
      a=await E("[HFN,MSPR.size,CN()]" if 0 else "[HFN,MSPR.size]");await A.evaluate("()=>{O_=0;OM_=0}");await A.wait_for_timeout(5000);z=await E("[HFN,MSPR.size,cv.width,HFS.size]");o=await A.evaluate("()=>[O_|0,OM_|0]");tot[0]+=(z[0]-a[0]) if tag!='calm' else 0;print(f"{tag:22s} new poses {z[0]-a[0]:3d}  ms {o[0]:4d} max {o[1]:3d}  mobs {z[1]-a[1]}  canvas {z[2]} kept {z[3]}")
    await w('calm')
    for g,d in ((1,1),(1,.85),(1,.72),(1,.6),(1,.5),(1,1),(0,1)):
      await E(f"(NOGLW={g},DRS={d},DRSP=1,0)");await w(f'sharpness {d} glow {1-g}')
    await A.screenshot(path=f'/tmp/drs_{PG}.png');await E("(DRS=.5,DRSP=1,0)");await A.wait_for_timeout(1500);await A.screenshot(path=f'/tmp/drs5_{PG}.png');print('ok' if tot[0]<=12 and not e else 'BAD','new poses after 7 steps',tot[0],e[:2]);await b.close()
asyncio.run(m())
