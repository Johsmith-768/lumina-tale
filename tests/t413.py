# v0.99614 day and night music: title, day, night, dawn, map changes, classic choice kept, mute and volume, missing files, seamless loops, memory (replaces t412)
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
    A=await ctx.new_page();import h,json;A.on('pageerror',lambda x:e.append(str(x)[:200]));A.on('request',lambda r:'snd/' in r.url and rq.append(r.url.split('/')[-1]))
    await A.add_init_script("if(!sessionStorage.getItem('__ld')){sessionStorage.setItem('__ld','1');localStorage.setItem('lumina-online-v2',"+json.dumps(sv('l','kn',60,'main',[],900,42))+")}")
    E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);st=lambda:E("[NGM.cur&&NGM.cur.n,AU.want,AU.cur]")
    async def till(f,s=12):
      for _ in range(s*5):
        r=await st()
        if f(r):return r
        await A.wait_for_timeout(200)
      return r
    async def enter():
      await A.wait_for_timeout(300);await A.click('#bEnter');await A.click('[data-sx=lcode]');await A.fill('#lbCode','main');await A.click('[data-sx=lcodego]');await A.wait_for_timeout(700);await E("(me.tut=9,window.__duskT=0,window.__pkN=0,0)")
    await A.goto(h.U);await A.wait_for_timeout(500);await A.click('#sxTitle');r=await till(lambda r:r[0]);T('title screen: the new day tune',r[0]=='day_town' and r[1]=='',r);s0=await E("(window.S0=NGM.cur.s,1)")
    await enter();await A.wait_for_timeout(1500);T('goes on into the town without starting again',await E("NGM.cur&&NGM.cur.s===window.S0"))
    r=await E("(()=>{const o=[];for(const[n,b]of NGM.buf){const r=b.sampleRate,a=Math.round(.4*r),z=Math.round((.4+NGMS[n])*r),x=b.getChannelData(0);let s=0,q=0,k=0;for(let i=0;i<4000;i++){s+=x[a+i]*x[z+i];q+=x[a+i]**2;k+=x[z+i]**2}o.push(1-s/Math.sqrt(q*k))}return o})()");T('loop without a seam',len(r)==1 and r[0]<.04,r)
    await E("(window.__duskT=1,0)");await A.wait_for_timeout(300);r=await till(lambda r:r[0]=='night_town');T('evening: night tune, live tune silent',r==['night_town','',''],r);T('one tune in memory',await E("NGM.buf.size")==1)
    await E("(window.__duskT=0,0)");await A.wait_for_timeout(300);r=await till(lambda r:r[0]=='day_town');T('dawn: day tune',r[0]=='day_town',r)
    await A.wait_for_timeout(700);v=await E("NGM.gn.gain.value");T('follows the music volume',abs(v-.45)<.02,v);await E("(AU.mute=true,auVol(),0)");await A.wait_for_timeout(1200);T('mute',await E("NGM.gn.gain.value")<.01);await E("(AU.mute=false,auVol(),0)")
    f=await E("'forest'&&(spNight()?'night_forest':'day_forest')")
    for mp,w in(('forest',f),('peak','day_peak')):
      await E(f"(warping=false,warp('{mp}',1200,1500),0)");r=await till(lambda r:r[0]==w);T(w,r[0]==w and r[1]=='',r)
    await E("(PSN1.delete('mfactory'),warping=false,warp('mfactory',1300,1300),window.LG=[],window.LI=setInterval(()=>LG.push([Math.round(performance.now()),NGM.cur&&NGM.cur.n,AU.want,AU.cur].join()),100),0)");r=await till(lambda r:r[2]=='mfactory' and not r[0],4);print(await E("[clearInterval(LI),LG.join(' | ')][1]"));T('other maps keep their live tune',r==[None,'mfactory','mfactory'],r)
    await E("(warping=false,warp('peak',1200,1500),0)");await till(lambda r:r[0]=='day_peak')
    await E("(wS='snd',soundUI(),0)");await A.wait_for_timeout(300);await A.click('[data-mus=c]');await A.wait_for_timeout(1500);r=await till(lambda r:r[2]=='peak');T('classic: the live tune comes back',r==[None,'peak','peak'],r);await A.wait_for_timeout(1000);T('at full loudness',await E("AU.bgIn.gain.value")>.95);await A.screenshot(path='/tmp/o/t413.png')
    await E("(window.__pkN=1,0)");await A.wait_for_timeout(3000);r=await st();T('classic at night too',r==[None,'peak','peak'],r)
    rq.clear();await E("(save(true),0)");await A.reload();await A.wait_for_timeout(600);await A.click('#sxTitle');await A.wait_for_timeout(2500);r=await st();T('classic is remembered, no tune is downloaded',r==[None,'field','field'] and not [x for x in rq if 'day_' in x or 'night_' in x],[r,rq])
    await enter();await E("(PSN.dir='nosuch/',AU.old=0,0)");await A.wait_for_timeout(6000);r=await st();T('files missing: the live tune plays',r==[None,'peak','peak'],r)
    await E("(PSN.dir='snd/',NGM.bad={},0)");r=await till(lambda r:r[0]=='day_peak');T('and changes over once they are there',r[0]=='day_peak',r)
    T('no page errors',not e,e[:2]);print(f'{ok}/{n}');await b.close()
asyncio.run(m())
