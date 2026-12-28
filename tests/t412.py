# v0.99613 night music: day tune until the file is here, one tune at a time, back to the day tune at dawn, map changes, mute and volume, missing file, seamless loop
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
    A=await page(ctx,e,'A',sv('l','kn',60,'main',[],900,42));A.on('request',lambda r:'night_' in r.url and rq.append(1));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    st=lambda:E("[NGM.cur&&NGM.cur.n,AU.want,AU.cur]")
    async def till(f,s=12):
      for _ in range(s*5):
        r=await st()
        if f(r):return r
        await A.wait_for_timeout(200)
      return r
    await E("(me.tut=9,window.__duskT=0,window.__pkN=0,0)");await A.wait_for_timeout(6500);r=await st();T('day: the day tune, no night file loaded',r==[None,'field','field'] and not rq,r)
    await E("(window.__duskT=1,0)");await A.wait_for_timeout(1500);g1=await E("AU.bgIn.gain.value");r=await till(lambda r:r[0]=='town' and r[2]=='');T('evening: day tune fades, night tune plays alone',r==['town','',''] and g1<1,[r,g1])
    d=await E("(()=>{const b=NGM.buf.get('town'),r=b.sampleRate,a=Math.round(.4*r),z=Math.round((.4+NGMS.town)*r);let s=0,q=0,k=0;const x=b.getChannelData(0);for(let i=0;i<4000;i++){s+=x[a+i]*x[z+i];q+=x[a+i]**2;k+=x[z+i]**2}return [1-s/Math.sqrt(q*k),r,b.duration]})()");T('the loop closes on the same wave, 24 kHz',d[0]<.03 and d[1]==24000,d)
    await A.wait_for_timeout(600);v=await E("NGM.gn.gain.value");T('follows the music volume',abs(v-.45)<.02,v);await E("(AU.mute=true,auVol(),0)");await A.wait_for_timeout(1200);T('mute',await E("NGM.gn.gain.value")<.01);await E("(AU.mute=false,auVol(),0)")
    await E("(window.__duskT=0,0)");r=await till(lambda r:r[2]=='field');await A.wait_for_timeout(1200);T('dawn: the day tune is back at full loudness',r==[None,'field','field'] and await E("AU.bgIn.gain.value")>.95,[r,await E("AU.bgIn.gain.value")])
    await E("(window.__duskT=1,0)");await A.wait_for_timeout(1000);await E("(window.__duskT=0,0)");await A.wait_for_timeout(2500);r=await st();T('a change of mind in the middle of the fade leaves the day tune loud',r==[None,'field','field'] and await E("AU.bgIn.gain.value")>.95,r)
    await E("(window.__pkN=1,warping=false,warp('peak',1200,1500),0)");r=await till(lambda r:r[0]=='peak');T('straight into the night of the mountain top',r[0]=='peak' and r[1]=='',r);T('one tune in memory',await E("NGM.buf.size")==1)
    await E("(warping=false,warp('desert',1300,1300),0)");r=await till(lambda r:r[2]=='desert');T('other maps keep their tune',r==[None,'desert','desert'],r)
    await E("(PSN.dir='nosuch/',NGM.bad={},warping=false,warp('peak',1200,1500),0)");r=await till(lambda r:r[2]=='peak',14);T('no file: the day tune plays instead',r==[None,'peak','peak'],r)
    await E("(PSN.dir='snd/',NGM.bad={},0)");r=await till(lambda r:r[0]=='peak');T('and changes over once the file is there',r[0]=='peak',r);await E("(NGT='off',0)");await A.wait_for_timeout(1500);r=await till(lambda r:r[2]=='peak');T('night switched off in the settings: day tune',r==[None,'peak','peak'],r)
    T('no page errors',not e,e[:2]);print(f'{ok}/{n}');await b.close()
asyncio.run(m())
