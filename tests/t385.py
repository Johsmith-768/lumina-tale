# v0.9.9943 weak phones: low graphics keeps ready pictures, changing the level throws the other level's away, level remembered / tried again / not touched when chosen by hand, no blur when the processor is the slow part
import asyncio,sys,json
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'FAIL',n,x)
AND='Mozilla/5.0 (Linux; Android 13; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Mobile Safari/537.36'
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[]
    async def new(init='',ua=None):
      kw={'user_agent':ua} if ua else {}
      ctx=await b.new_context(viewport={'width':360,'height':648},device_scale_factor=2,**kw);await ctx.add_init_script(path='/tmp/fake3.js')
      if init:await ctx.add_init_script(init)
      A=await page(ctx,e,'A',sv('m','rk',120,'main',[],900000,70));return ctx,A,lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    # 1. low level: pictures are kept
    ctx,A,E=await new("localStorage.setItem('lumina-gfx','0')")
    await E("""(()=>{me.tut=9;me.god=1;me.x=me.tx=TOWN.x;me.y=me.ty=TOWN.y+150;const C=['rk','kn','pr','wz'];for(let i=0;i<4;i++){const pr={n:'เพื่อน'+i,c:C[i],lv:60,hr:i,hs:i,wr:8,ar:0,wt:DEFW[C[i]]||'sword',ey:'',hp:80,mhp:100,x:TOWN.x+(i-1.5)*70,y:TOWN.y+90};others.set('zz'+i+'abcdef',{p:pr,by:null,lu:now()+1e9,rx:pr.x,ry:pr.y,s:{},f:1,wk:i,bub:'',bt:0,atkA:0,shout:null,emo:'',et:0})}window.N0=0;const d=drawCharBase;drawCharBase=function(){N0++;return d.apply(this,arguments)};return 0})()""")
    await A.wait_for_timeout(9000);await E("(N0=0,window.F0=0,(()=>{const d=draw0;draw0=function(){F0++;return d()}})(),0)");await A.wait_for_timeout(4000);r=await E("[N0,F0,GFX,HFS.size+HFO.size]")
    T('low graphics: people are copied, not painted again each frame',r[1]>10 and r[0]<r[1]*2 and r[2]==0 and r[3]>3,r)
    r=await E("(()=>{const a=[...HFS.keys()][0]||'';setGfx(2);const n=[HFS.size,HFO.size,HLD.size,HFB,HOB];return[a.includes('L'),n]})()");T('changing the level empties the picture shelves',r[1]==[0,0,0,0,0],r)
    await A.wait_for_timeout(2500);r=await E("[HFS.size+HFO.size,HFB>=0,GFX]");T('filled again on the new level',r[0]>0 and r[1] and r[2]==2,r);await ctx.close()
    # 2. starting level
    for name,init,ua,want in(('new weak phone starts at middle',"Object.defineProperty(navigator,'deviceMemory',{get:()=>2})",AND,1),('new good phone starts at high',"Object.defineProperty(navigator,'deviceMemory',{get:()=>8});Object.defineProperty(navigator,'hardwareConcurrency',{get:()=>8})",AND,2),('computer with few cores starts at high',"",None,2),
      ('remembered level used',"localStorage.setItem('lumina-gfxa',JSON.stringify({g:0,t:Date.now()+1e8,n:1}))",AND,0),('after the time one higher',"localStorage.setItem('lumina-gfxa',JSON.stringify({g:0,t:Date.now()-5,n:1}))",AND,1),('chosen by hand wins',"localStorage.setItem('lumina-gfx','2');localStorage.setItem('lumina-gfxa',JSON.stringify({g:0,t:Date.now()+1e8,n:1}))",AND,2),('broken note ignored',"localStorage.setItem('lumina-gfxa','{x');Object.defineProperty(navigator,'hardwareConcurrency',{get:()=>8})",AND,2)):
      c0=await b.new_context(viewport={'width':360,'height':648},**({'user_agent':ua} if ua else {}));await c0.add_init_script(path='/tmp/fake3.js')
      if init:await c0.add_init_script(init)
      P=await c0.new_page();P.on('pageerror',lambda x:e.append(str(x)));await P.goto('http://localhost:8765/dbg.html');await P.wait_for_timeout(700);g=await P.evaluate("()=>__g['GFX']");T(name,g==want,g);await c0.close()
    # 3. slow frames: level goes down once warm, is remembered; warm-up does not count
    ctx,A,E=await new("if(!localStorage.getItem('lumina-gfxa'))window.__first=1;Object.defineProperty(navigator,'hardwareConcurrency',{get:()=>8})")
    await E("(()=>{me.god=1;me.tut=9;draw0=()=>{const a=performance.now();while(performance.now()-a<38);};FPA.st=performance.now();return 0})()");await A.wait_for_timeout(9500);r=await E("[GFX,localStorage.getItem('lumina-gfxa')]");T('time right after entering does not count',r==[2,None],r)
    await A.wait_for_timeout(11000);r=await E("[GFX,JSON.parse(localStorage.getItem('lumina-gfxa')),Date.now()]");T('then one lower and remembered 2 days',r[0]<2 and r[1] and r[1]['g']==r[0] and r[1]['n']>=1 and r[1]['t']>r[2]+1.5*864e5,r);await ctx.close()
    # 4. sharpness: processor slow -> sharp again; pixels slow -> stays coarse
    for name,cost,want in(('processor slow: sharp again','40',1),('pixels slow: stays coarse','(6+44*DRS*DRS)',None)):
      ctx,A,E=await new("localStorage.setItem('lumina-gfx','1')")
      await E("(()=>{me.god=1;me.tut=9;draw0=()=>{if(DRSP){DRSP=0;resize()}const a=performance.now();while(performance.now()-a<%s);};FPA.st=performance.now()-20000;return 0})()"%cost);lo=1;s=[]
      for _ in range(34):
        await A.wait_for_timeout(1000);d=await E('DRS');s.append(d);lo=min(lo,d)
      T(name,lo<=.85 and (s[-1]==1 and s[-4]==1 and lo==.5 if want else s[-1]<1),s[::3]);await ctx.close()
    T('no errors',not e,e[:3]);await b.close()
  print('PASS' if not bad else 'FAILED',ok,'/',ok+bad)
asyncio.run(m())
