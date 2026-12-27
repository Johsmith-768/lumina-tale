# v0.9.9959 resolution follows hiccups: helps -> stays; does not help -> sharp again and rest; back to sharp after a calm time
import asyncio,sys
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ok=n=0
    def T(t,c,x=''):
      nonlocal ok,n;n+=1;ok+=bool(c);print('OK  ' if c else 'FAIL',t,'' if c else x)
    ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=3,locale='th-TH',has_touch=True,is_mobile=True);await ctx.add_init_script("localStorage.setItem('lumina-lang','th')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,e,'A',sv('ลูน่า','rk',120,'main',[],900000,42));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);await A.wait_for_timeout(1500)
    SIM="""(()=>{const Z0=()=>Object.assign(SG,{L:[],s0:0,nst:0,m:1,on:0,up:-1e9,hold:0});const run=(f,N,k0)=>{let k=k0||1,o=[],t=(window.TT_=(window.TT_||1e6));for(let i=0;i<N;i++){t+=2000;const r=sgStep(f(k,i),t,k,18);if(r>=0){k=r;o.push([i,r])}}window.TT_=t;return o};const R={};
      Z0();R.calm=run(()=>1,60);Z0();R.helps=run(k=>k>=3?0:4,20);R.back=run(k=>0,60,3);Z0();R.useless=run(()=>4,130);Z0();R.need5=run(k=>k>=5?0:4,20);Z0();R.osc=run((k,i)=>k>=3?0:4,400);Z0();return R})()"""
    r=await E(SIM);print('  ',{k:v[:8] for k,v in r.items()})
    T('one hiccup now and then: nothing changes',r['calm']==[]);T('hiccups that end at .72: it stays there',r['helps']==[[2,3]],r['helps'])
    T('sharp again after a calm minute',len(r['back'])==1 and r['back'][0][1]==1 and 10<=r['back'][0][0]<=16,r['back'])
    u=r['useless'];T('does not help: .72, .5, sharp again, then 3 min rest',[x[1] for x in u[:3]]==[3,5,1] and u[3][0]-u[2][0]>=90,u);T('.72 is not enough: .5',[x[1] for x in r['need5']]==[3,5],r['need5'])
    o=r['osc'];T('comes back each time: waits grow, few changes in 13 min',len(o)<=12,[len(o),o])
    # the real loop
    await E("(me.tut=9,me.god=1,window.sgT=0,window.__sgT=1,warp('desert',1500,1950),0)");await A.wait_for_timeout(1500);await E("(FPM='60',0)")
    await A.evaluate("()=>{window.BZ_=1;window.BI_=setInterval(()=>{if(!BZ_||BZ_===2&&__g.DRS<.9)return;const t=performance.now();while(performance.now()-t<60);},350)}")
    await A.wait_for_timeout(1000);await A.evaluate('BZ_=2')
    r=None
    for i in range(24):
      await A.wait_for_timeout(1500);r=await E("[DRS,SG.on,cv.width,DMS]")
      if r[0]<1:break
    await A.wait_for_timeout(400);r=await E("[DRS,SG.on,cv.width]")
    T('in the game: hiccups make the scene coarser',r[0]==.72 and r[2]==int(360*2*.72),r);await A.wait_for_timeout(12000);r=await E("[DRS,SG.on,SG.s0]");T('it helped: kept',r[0]==.72 and r[1]==1 and r[2]==0,r);await A.screenshot(path='/tmp/t399.png')
    await E("(SG.hold=0,0)")
    for i in range(12):
      await A.wait_for_timeout(1500);r=await E("[DRS,SG.on,cv.width]")
      if r[0]==1:break
    T('calm: sharp again',r[0]==1 and r[2]==720,r)
    r=await E("(()=>{const o=[];for(const v of[1.7,1.44,1.2,1]){GPLR=v;resize();o.push(cv.width)}GPLR=0;resize();return[o,cv.width,GPF.length]})()");T('test tool: resolutions in steps',r==[[612,518,432,360],720,8],r)
    T('no page errors',not e,e[:2]);print(f'{ok}/{n}');await b.close()
asyncio.run(m())
