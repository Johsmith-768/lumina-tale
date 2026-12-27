"""The first 40 s in the game after WAIT seconds at the character list, 4x slower processor: walking, then fighting.
python3 tools/bench_first.py PAGE WAIT [nopw] -> per 5 s: frames, frames over 34 ms of script, pictures made (own poses, monsters)"""
import asyncio,sys,json
sys.path.insert(0,'/tmp')
from h import sv
from playwright.async_api import async_playwright
async def m():
  PG,W=sys.argv[1],float(sys.argv[2]);NO=len(sys.argv)>3
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=2);await ctx.add_init_script(path='/tmp/fake3.js');d=json.loads(sv('m','rk',120,'main',[],900000,70,{'basic':9,'aid':1,'hsp':10,'bb':10}));d['slots'][0]['map']='desert'
    await ctx.add_init_script("window.__noent=0;%swindow.CN_=0;const c_=document.createElement;document.createElement=function(n){if(n==='canvas')CN_++;return c_.apply(this,arguments)};if(!sessionStorage.getItem('__ld')){sessionStorage.setItem('__ld','1');localStorage.setItem('lumina-gfx','2');localStorage.setItem('lumina-online-v2',%s)}"%('window.__nopw=1;' if NO else '',json.dumps(json.dumps(d))))
    A=await ctx.new_page();A.on('pageerror',lambda x:e.append(str(x)));await A.goto('http://localhost:8765/%s.html'%PG);await A.wait_for_timeout(500);c=await ctx.new_cdp_session(A);await c.send('Emulation.setCPUThrottlingRate',{'rate':4});await A.click('#sxTitle');E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);await A.wait_for_timeout(int(W*1000))
    await A.click('#bEnter');await A.wait_for_timeout(300);await A.click('[data-sx=lcode]');await A.fill('#lbCode','main')
    await E("(()=>{window.D_=[0,0,0,0];const d=draw0;draw0=function(){const t=performance.now();try{return d.apply(this,arguments)}finally{const x=performance.now()-t;if(!ENT.on){D_[0]++;D_[1]+=x;if(x>34)D_[2]++;if(x>D_[3])D_[3]=x}}};return 0})()")
    await A.click('[data-sx=lcodego]');await A.wait_for_function("()=>__g.me&&__g.MAP");t0=await A.evaluate("()=>performance.now()")
    await E("(()=>{me.tut=9;me.god=1;let i=0;window.K_=setInterval(()=>{i++;if(i<30){me.tx=me.x+Math.cos(i/3)*150;me.ty=me.y+Math.sin(i/3)*150}else{let q=null,z=1e9;for(const m of mobs.values())if(!m.dead){const l=Math.hypot(m.x-me.x,m.y-me.y);if(l<z){z=l;q=m}}if(q)me.at=q.id}},400);return 0})()")
    out=[]
    for k in range(8):
      a=await E("[HFN,MSPR.size,CN_]");await A.evaluate("()=>{D_.fill(0)}");await A.wait_for_timeout(5000);z=await E("[HFN,MSPR.size,CN_]");r=await A.evaluate("()=>D_");out.append(f"{r[0]:3d}f avg{r[1]/max(1,r[0]):5.1f} >34:{r[2]:2d} max{r[3]:4.0f} poses{z[0]-a[0]:3d} mobs{z[1]-a[1]:3d}")
    print('##',PG,'wait',W,'no prewarm' if NO else '');[print('  ',5*i,o) for i,o in enumerate(out)];print(e[:2]);await b.close()
asyncio.run(m())
