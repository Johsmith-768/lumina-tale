# v0.99612 sound of a place: right sound at the right place and time, seamless loop, fades with distance, off means no download, missing file is harmless, setting is kept
import asyncio,sys
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);e=[];ok=n=0;rq=[]
    def T(t,c,x=''):
      nonlocal ok,n;n+=1;ok+=bool(c);print('OK  ' if c else 'FAIL',t,'' if c else x)
    ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=1,locale='th-TH');await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,e,'A',sv('l','kn',60,'main',[],900,42));A.on('request',lambda r:'snd/' in r.url and 'night_' not in r.url and rq.append(r.url.split('/')[-1]));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    await E("(me.tut=9,window.__duskT=0,window.__pkN=0,me.x=me.tx=1600,me.y=me.ty=1700,0)")
    async def cur(w,s=9):
      for _ in range(s*4):
        r=await E("PSN.cur&&PSN.cur.n")
        if r==w:return r
        await A.wait_for_timeout(250)
      return r
    r=await cur('town_d');T('town by day',r=='town_d',r);T('full loudness in town',await E("PSN.k")==1)
    d=await E("(()=>{let w=0,m=0;for(const b of PSN.buf.values())for(let c=0;c<2;c++){const x=b.getChannelData(c),r=b.sampleRate,a=Math.round(.4*r),z=Math.round(40.4*r);let s=0,q=0,k=0;for(let i=0;i<2000;i++){s+=x[a+i]*x[z+i];q+=x[a+i]**2;k+=x[z+i]**2}m=s/Math.sqrt(q*k);w=Math.max(w,1-m)}return w})()");T('the loop closes on the same wave',d<.03,d)
    await E("(window.__duskT=1,0)");r=await cur('town_n');T('town in the evening',r=='town_n',r)
    await E("(window.__duskT=0,me.x=me.tx=1600,me.y=me.ty=2350,0)");await A.wait_for_timeout(1200);k=await E("PSN.k");T('softer outside the town',0<k<.8,k)
    await E("(me.y=me.ty=2900,0)");r=await cur(None,3);T('silent far out in the field',r is None,r)
    for mp,q,w in(('forest','RPST',''),('peak','window.__pkN=0','peak_d'),('peak','window.__pkN=1','peak_n')):
      await E(f"(({q}),MAP.id==='{mp}'||(warping=false,warp('{mp}',1200,1500)),0)")
      if not w:w=await E("'forest_'+(spNight()?'n':'d')")
      await A.wait_for_timeout(1200);await E("(closeDlg(),0)");r=await cur(w);T(w,r==w,r)
    r=await E("PSN.buf.size");T('at most two sounds in memory',r<=2,r)
    await E("(PSN1.delete('mfactory'),warping=false,warp('mfactory',1300,1300),0)");await A.wait_for_timeout(2500);T('quiet elsewhere, memory given back',await E("!PSN.cur&&PSN.buf.size===0"))
    await E("(wS='snd',soundUI(),0)");await A.wait_for_timeout(300);await A.screenshot(path='/tmp/o/t411.png');T('slider is there at 75',await A.evaluate("document.getElementById('va').value")=='75')
    await A.evaluate("(()=>{const v=document.getElementById('va');v.value=0;v.dispatchEvent(new Event('input',{bubbles:true}))})()");T('kept on the device','"amb":0' in await A.evaluate("localStorage.getItem('lumina-audio')"));T('music and effects unchanged',await E("AU.vol.bgm===.45&&AU.vol.sfx===.7"))
    rq.clear();await E("(closeDlg(),warping=false,warp('peak',1200,1500),0)");await A.wait_for_timeout(4000);T('off: nothing is downloaded',not rq and await E("!PSN.cur"),rq)
    await E("(AU.vol.amb=.75,PSN.dir='nosuch/',0)");await A.wait_for_timeout(4500);T('a missing file is harmless and tried three times only',await E("!PSN.cur&&Object.values(PSN.bad).some(v=>v===3)"),await E("JSON.stringify(PSN.bad)"))
    await E("(PSN.bad={},PSN.dir='snd/',0)");r=await cur('peak_n');T('back again',r=='peak_n',r);await E("(AU.mute=true,auVol(),0)");r=await cur(None,3);T('mute stops it',r is None,r)
    T('no page errors',not e,e[:2]);print(f'{ok}/{n}');await b.close()
asyncio.run(m())
