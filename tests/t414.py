# v0.99615 maps with one tune and one background sound: both start, both loop on the same wave, leaving hands the memory back; prints the memory of the sounds
import asyncio,sys
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);e=[];ok=n=0
    def T(t,c,x=''):
      nonlocal ok,n;n+=1;ok+=bool(c);print('OK  ' if c else 'FAIL',t,'' if c else x)
    ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=1,locale='th-TH');await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,e,'A',sv('l','kn',60,'main',[],900,42));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);await E("(me.tut=9,smoStart(),0)")
    for mp in await E("[...PSN1]"):
      await E(f"(me.hp=9e9,warping=false,warp('{mp}',1300,1300),0)")
      for _ in range(60):
        await A.wait_for_timeout(200);r=await E("[NGM.cur&&NGM.cur.n,PSN.cur&&PSN.cur.n,AU.want]")
        w=await E("[ngmWant(),(psnWant()||[])[0],'']")
        if r==w and w[0]:break
      T(mp+': tune and background',r==w and w[0] and w[1] and await E('MAP.id')==mp,[r,w])
      r=await E("(()=>{const f=(b,L)=>{const r=b.sampleRate,a=Math.round(.4*r),z=Math.round((.4+L)*r),x=b.getChannelData(0);let s=0,q=0,k=0;for(let i=0;i<4000;i++){s+=x[a+i]*x[z+i];q+=x[a+i]**2;k+=x[z+i]**2}return 1-s/Math.sqrt(q*k)};let m=0;for(const B of[PSN.buf,NGM.buf])for(const b of B.values())m+=b.length*b.numberOfChannels*4/1e6;return [f(NGM.buf.get(NGM.cur.n),NGMS[NGM.cur.n]),f(PSN.buf.get(PSN.cur.n),40),m]})()");T(mp+f': loops without a seam ({r[2]:.0f} MB)',r[0]<.05 and r[1]<.05 and r[2]<56,r)
    r=await E("Object.values(MAPS).filter(M=>{const m=MAP;MAP=M;const r=ngmWant()&&(M.id==='field'||psnWant());MAP=m;return !r}).map(M=>M.id)");T('no map without new sounds',not r,r)
    r=await E("smoText(SMOD).split('\\n').find(x=>x.startsWith('snd '))");print(r[:700]);T('the log notes every tune, no failures',r.count('tune_')>=11 and '"e":{}' in r)
    await E("(smoStop(),smoShow(),0)");await A.wait_for_timeout(300);await A.evaluate("document.getElementById('smosum').scrollTo(0,9e9)");await A.screenshot(path='/tmp/o/t414.png');await A.click('[data-smo=x]')
    await E("(PSN1.delete('mfactory'),warping=false,warp('mfactory',1300,1300),0)");await A.wait_for_timeout(2500);T('quiet elsewhere, memory given back',await E("!PSN.cur&&!NGM.cur&&PSN.buf.size+NGM.buf.size===0&&AU.want==='mfactory'"))
    T('no page errors',not e,e[:2]);print(f'{ok}/{n}');await b.close()
asyncio.run(m())
