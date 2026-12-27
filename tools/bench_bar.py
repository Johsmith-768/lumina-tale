# what the bottom row costs the page in a fight (touch phone 360x748, quarter speed): python3 tools/bench_bar.py PAGE PAGE… ; ms a second for style, layout, paint of the page's own parts, and frames
import asyncio,sys,json
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
async def one(p,PG):
    b=await p.chromium.launch();h.U='http://localhost:8765/%s.html'%PG;e=[]
    ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=2,has_touch=True,is_mobile=True,locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-lang','th')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,e,'A',sv('m','rk',120,'main',[],900000,70,None,{'str':99,'agi':80,'vit':90,'int':90,'dex':80,'luk':20}));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    await E("(()=>{me.tut=9;setMap('volcano');overW=()=>false;for(const k of['hsp','ib','thq','end','prov','bb','bash','pierce'])me.sk[k]=10;['hsp','ib','thq','end','prov','bash','bb','pierce'].forEach((k,i)=>me.hot[i]=k);renderBar();me._eb=null;return 0})()");await A.wait_for_timeout(5000)
    await E("(()=>{let k=0;window.RB_=0;const r0=renderBar;renderBar=()=>{RB_++;return r0()};window.TY_=[...new Set([...mobs.values()].map(m=>m.t))].slice(0,5);window.FT_=setInterval(()=>{me.hp=9e4;me.dead=false;k++;me.sp=k%8<2?5:800;let n=0;for(const m of mobs.values())if(!m.dead&&Math.hypot(m.x-me.x,m.y-me.y)<260)n++;for(let i=n;i<7;i++)spawnMob(TY_[i%TY_.length],me.x+R()*240-120,me.y+R()*200-100);const m=nearestMob(300);if(m)me.at=m.id;try{useSk(me.hot[k%8])}catch(e){}},700);return 1})()")
    c=await ctx.new_cdp_session(A);await c.send('Emulation.setCPUThrottlingRate',{'rate':4});await c.send('Performance.enable');await A.wait_for_timeout(2000)
    ev=[];c.on('Tracing.dataCollected',lambda d:ev.extend(d['value']));dn=asyncio.Event();c.on('Tracing.tracingComplete',lambda d:dn.set())
    await A.evaluate("()=>{window.N_=0;window.L_=0;let l=performance.now();const f=t=>{N_++;if(t-l>50)L_++;l=t;requestAnimationFrame(f)};requestAnimationFrame(f)}")
    await c.send('Tracing.start',{'categories':'devtools.timeline','transferMode':'ReportEvents'});await A.wait_for_timeout(15000);n=await A.evaluate('[N_,L_,RB_]');await c.send('Tracing.end');await dn.wait()
    S={};
    for x in ev:
        if x.get('ph')=='X' and x['name'] in('UpdateLayoutTree','Layout','PrePaint','Paint','Layerize','Commit','RasterTask','ParseHTML','FireAnimationFrame'):S[x['name']]=S.get(x['name'],0)+x.get('dur',0)/1000/15
    print(PG,{k:round(v,1) for k,v in S.items()},'| page parts',round(sum(S.get(k,0) for k in('UpdateLayoutTree','Layout','PrePaint','Paint','Layerize','ParseHTML')),1),'ms/s | frames/s',round(n[0]/15,1),'over 50 ms',n[1],'renderBar',n[2],e[:1],flush=True);await b.close()
async def m():
  async with async_playwright() as p:
    for r in range(2):
      for PG in sys.argv[1:]:await one(p,PG)
asyncio.run(m())
