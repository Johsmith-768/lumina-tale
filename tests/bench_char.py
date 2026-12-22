import asyncio,sys
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();P={}
    for k in('dbg_prev','dbg'):
      h.U=f'http://localhost:8765/{k}.html';ctx=await b.new_context(viewport={'width':390,'height':780},device_scale_factor=2.75);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js');P[k]=await page(ctx,[],'A',sv('x','sw',60,'main',[],100));await P[k].wait_for_timeout(1500)
    F="""()=>{__g['(GFX=2,0)'];const og=__g.g;const S=c=>{};const r=__g.benchChar(['sw','kn','wz','ar','ac','as'],%d);const w=__g["(()=>{const o={f:1,wk:0,mv:false,atkA:-1e9,x:0,y:0,hair:'#c8702a',hs:1,wr:10,ar:10,hrf:10,hv:'crown',wt:'sword'},s=g;g=main;const t0=performance.now();for(let i=0;i<150;i++){g.save();g.setTransform(2.4,0,0,2.4,300,500);drawChar0('kn',o,900+i*33);g.restore()}g=s;main.getImageData(0,0,1,1);return (performance.now()-t0)/150})()"];const f=__g["(()=>{PC.clear();PCBY=0;const t0=performance.now();let n=0;for(const c of['sw','kn','wz','ar','ac','as'])for(let i=0;i<8;i++){PCB=9;pcFrame(c,Object.assign({},me,{c,hair:'#c8702a',hs:1}),{w:1,i,st:0},now());n++}return(performance.now()-t0)/n})()"];return[r,w.toFixed(2),f.toFixed(2)]}"""
    for rep in range(3):
      for k in P:
        await P[k].bring_to_front();print(k,'cached',await P[k].evaluate(F%0),'uncached',(await P[k].evaluate(F%1))[0])
    await b.close()
asyncio.run(m())
async def f():
  async with async_playwright() as p:
    b=await p.chromium.launch();P={}
    for k in('dbg_prev','dbg'):
      h.U=f'http://localhost:8765/{k}.html';ctx=await b.new_context(viewport={'width':390,'height':780},device_scale_factor=2);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js');P[k]=await page(ctx,[],'A',sv('x','sw',60,'main',[],100));await P[k].wait_for_timeout(1500);await P[k].evaluate("()=>{__g['(gUser=true,me.god=1,me.gm=1,0)']}")
    W="""m=>new Promise(res=>{const d=[];let l=0;const t0=performance.now();const iv=setInterval(()=>{if(m==='run'){__g['(me.tx=me.x+(Math.sin(performance.now()/900)>0?80:-80),0)']}if(m==='atk')__g['(me.atkA=now(),0)']},300);const f=t=>{if(l)d.push(t-l);l=t;if(t-t0<5000)requestAnimationFrame(f);else{clearInterval(iv);d.sort((a,b)=>a-b);res([+(d.reduce((a,b)=>a+b)/d.length).toFixed(1),+d[d.length*.95|0].toFixed(1)])}};requestAnimationFrame(f)})"""
    for rep in range(2):
      for m2 in('idle','run','atk'):
        for k in P:
          await P[k].bring_to_front();await P[k].wait_for_timeout(800);print(m2,k,await P[k].evaluate(W,m2))
    await b.close()
asyncio.run(f())
