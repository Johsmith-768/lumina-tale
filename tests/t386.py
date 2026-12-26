# v0.9.9944 hard hit: picture stands still a moment while the game runs on, not on a slow phone, not twice in 0.9 s; buzz; screen stays on; three sizes fit every window and touching still hits the right spot
import asyncio,sys
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'FAIL',n,x)
INIT="""window.VBL=[];Object.defineProperty(navigator,'vibrate',{value:p=>{VBL.push(p);return true},configurable:true});window.WKN=0;window.WKR=0;Object.defineProperty(navigator,'wakeLock',{value:{request:async()=>{WKN++;const L=[];return{addEventListener:(k,f)=>L.push(f),release:async()=>{WKR++;L.forEach(f=>f())}}}},configurable:true});"""
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[]
    async def new(w=360,hh=648,extra=''):
      ctx=await b.new_context(viewport={'width':w,'height':hh},device_scale_factor=1);await ctx.add_init_script(path='/tmp/fake3.js');await ctx.add_init_script(INIT+extra)
      A=await page(ctx,e,'A',sv('m','rk',120,'main',[],900000,70));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);await E("(me.tut=9,me.god=1,0)");return ctx,A,E
    ctx,A,E=await new()
    # 1. hold: rules
    r=await E("(()=>{const o=[];vPerf=16;HS.l=-1e9;dAvg=100;const n=()=>{const t=HS.b>performance.now();return t};feelHit(120,1,0);o.push(n());feelHit(110,0,0);o.push(n());feelHit(160,1,0);o.push(n());const b0=HS.b;feelHit(900,0,0);o.push(HS.b===b0);HS.l=-1e9;HS.a=HS.b=0;vPerf=30;feelHit(900,1,0);o.push(HS.b===0);vPerf=16;feelHit(900,0,0);o.push(HS.b>0);FEEL.hs=0;HS.l=-1e9;HS.b=0;feelHit(900,1,0);o.push(HS.b===0);FEEL.hs=1;return o})()")
    T('only hard hits, once in 0.9 s, not when slow, can be off',r==[False,False,True,True,True,True,True],r)
    r=await E("(()=>{let d=0,l=0;const d0=draw0,l0=logic;draw0=()=>{d++;return d0()};logic=()=>{l++;return l0()};HS.a=performance.now()-1;HS.b=HS.a+60000;draw(performance.now()+0);const a=[d,l];HS.a=HS.b=0;draw(performance.now());draw0=d0;logic=l0;return[a,d,l]})()")
    T('held frame: game step runs, nothing painted; afterwards normal',r==[[0,1],1,2],r)
    await A.wait_for_timeout(300)
    # a real fight reaches it
    await E("(setMap('field'),0)");await A.wait_for_timeout(800);await E("(VBL.length=0,HS.n=0,HS.l=-1e9,window.FI=setInterval(()=>{vPerf=16;const m=[...mobs.values()].filter(m=>!m.dead).sort((a,b)=>Math.hypot(a.x-me.x,a.y-me.y)-Math.hypot(b.x-me.x,b.y-me.y))[0];if(!m)return;pushFx('sw',me.x,me.y-20,m.x,m.y,dAvg*3|0,1)},300),0)");await A.wait_for_timeout(3500);r=await E("(clearInterval(FI),[HS.n,VBL.length,VBL[0]])")
    T('hits in the game stop the picture and buzz lightly',r[0]>=1 and r[1]>=2 and r[2]==12,r)
    r=await E("(()=>{FEEL.vb=0;VBL.length=0;feelBuzz(30,1);const a=VBL.length;FEEL.vb=1;feelBuzz(30,1);feelBuzz(30);return[a,VBL.length]})()");T('buzz: off means off, not more than one in 0.35 s',r==[0,1],r)
    # 2. screen
    await A.wait_for_timeout(5500);r=await E("[WKN,!!WK.s,WKR]");T('screen kept on while playing',r[0]>=1 and r[1] and r[2]==0,r)
    await E("(WK.t-=7e5,wkTick(),0)");await A.wait_for_timeout(100);r=await E("[!!WK.s,WKR]");T('given back after 10 minutes without a touch',r==[False,1],r)
    await A.mouse.click(180,300);await A.wait_for_timeout(200);T('a touch brings it back',await E("!!WK.s"))
    await E("(FEEL.wk=0,wkTick(),0)");await A.wait_for_timeout(100);T('off in the settings',not await E("!!WK.s"));await E("(FEEL.wk=1,0)")
    # 3. settings page: buttons work and are remembered
    await E("(wS='play',soundUI(),0)");await A.wait_for_timeout(200);await A.evaluate("()=>{document.querySelector('#dB [data-uiz=\"2\"]').click()}");await A.evaluate("()=>{document.querySelector('#dB [data-feel=hs]').click()}");r=await E("[UZ,FEEL.hs,localStorage.getItem('lumina-feel')]");T('chosen in the settings and saved',r[0]==1.15 and r[1]==0 and '"uz":2' in r[2] and '"hs":0' in r[2],r);await ctx.close()
    # 4. sizes: windows inside the screen, nothing sticks out, hit spots right
    for w,hh in((360,648),(320,568),(800,360),(1280,720)):
      ctx,A,E=await new(w,hh)
      for i in(0,1,2):
        await E("(closeDlg(),uzSet(%d),0)"%i);await A.wait_for_timeout(700);o=[]
        for q in("invUI()","skillUI()","statUI()","soundUI()","achUI()","guildUI()","lfUI()","friendUI()","logUI()","albumUI()"):
          await E("(closeDlg(),%s,0)"%q);await A.wait_for_timeout(130)
          v=await A.evaluate("()=>{const d=document.querySelector('#dlg');if(d.hidden)return 'closed';const r=d.getBoundingClientRect();if(r.left<-1||r.top<-1||r.right>innerWidth+1||r.bottom>innerHeight+1)return 'out '+[r.left,r.top,r.right,r.bottom].map(Math.round);if(d.scrollWidth>d.clientWidth+1)return 'wide '+(d.scrollWidth-d.clientWidth);return 0}")
          if v:o.append((q,v))
        await E("(closeDlg(),0)");await A.evaluate("()=>document.querySelector('#iMenu').click()");await A.wait_for_timeout(250)
        v=await A.evaluate("()=>{const d=document.querySelector('#menupop'),r=d.getBoundingClientRect(),b=document.querySelector('#bar').getBoundingClientRect();return[r.left>=-1,r.right<=innerWidth+1,r.top>=0,r.bottom<=innerHeight+1,b.left>=-1,b.right<=innerWidth+1,b.bottom<=innerHeight+1]}");await A.evaluate("()=>document.querySelector('#iMenu').click()")
        T(f'{w}x{hh} size {i}',not o and all(v),[o,v] if o or not all(v) else '')
      if w==360:
        await A.mouse.click(30,30);await A.wait_for_timeout(300);T('large: a finger on the menu button opens the menu',await A.evaluate("()=>!document.querySelector('#menupop').hidden"))
      await ctx.close()
    # remembered at the next start
    ctx,A,E=await new(extra="localStorage.setItem('lumina-feel',JSON.stringify({hs:1,vb:0,wk:1,uz:0}))");T('used at the next start',await E("[UZ,FEEL.vb]")==[.88,0]);await ctx.close()
    ctx,A,E=await new(extra="localStorage.setItem('lumina-feel','{bad')");T('broken note ignored',await E("[UZ,FEEL.hs]")==[1,1]);await ctx.close()
    T('no errors',not e,e[:3]);await b.close()
  print('PASS' if not bad else 'FAILED',ok,'/',ok+bad)
asyncio.run(m())
