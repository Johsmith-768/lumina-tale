# v0.9.948 Santa's friendship card: request in the festival, after the festival, gift box once a day, card art and name when Santa is gone.
import asyncio,sys,json
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ok=0;n=0
    ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH',device_scale_factor=2);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    def chk(c,msg):
      nonlocal ok,n;n+=1;ok+=bool(c);print('OK ' if c else 'FAIL',msg)
    A=await page(ctx,errs,'A',sv('มะลิ','kn',40,'sx',[],100));EA=lambda s:A.evaluate("s=>__g['(('+s+'))']",s);W=A.wait_for_timeout;await W(1200)
    ev=lambda v:EA("(GMS.xm='%s',xmApply(),XMA)"%v)
    go=lambda k:EA("(()=>{const n=NPC.find(n=>n.k==='%s');me.x=me.tx=n.x;me.y=me.ty=n.y+40;openNpc(n);return 1})()"%k)
    await EA("(gUser=true,me.tut=9,window.__duskT=0,setInterval(()=>mobs.clear(),30),0)")
    chk(await ev('on')==1,'festival on');await go('santa');await W(300);await A.click('#ncTb');await W(200);await A.screenshot(path='/tmp/t309_q.png');await A.click('[data-ncq="go:santa"]')
    await EA("(addItem('xsock',15),0)");await go('santa');await W(150);await A.click('#ncTb');await A.click('[data-ncq="give:santa"]');await W(150);chk(await EA("[me.nc.q.santa.s,invCount('xsock')]")==[2,0],'15 stockings handed over')
    await go('stor');await W(200);t=await A.inner_text('#ncTb');await A.click('#ncTb');await W(150);await A.screenshot(path='/tmp/t309_lumi.png');await A.click('[data-ncq="talk:santa"]');chk('ซานต้า' in t,f'Lumi gets the box: {t}')
    # festival ends in the middle: progress is kept
    await ev('off');r=await EA("[!!NPC.find(n=>n.k==='santa'),ncLock('santa'),me.nc.q.santa.s]");await EA("(ncUI(),0)");await W(200);x=await A.inner_text('#dB');chk(r[0]==False and 'คริสต์มาส' in r[1] and r[2]==2 and 'ช่วงคริสต์มาส' in x and 'ซานต้าลูมินา' in x,f'festival over: says so, step kept {r}')
    chk(await EA("(()=>{const m=migrate(JSON.parse(JSON.stringify(ser())));return m.nc.q.santa.s===2&&m.nc.q.santa.k===1})()"),'progress saved');await ev('on')
    await go('santa');await W(150);await A.click('#ncTb');await A.click('[data-ncq="give:santa"]');await W(150);await EA("(()=>{for(let i=0;i<25;i++)ncKill(3);return 1})()");await go('santa');await W(150);await A.click('#ncTb');await A.click('[data-ncq="give:santa"]');await W(600);await A.screenshot(path='/tmp/t309_card.png')
    chk(await EA("me.nc.h.santa===1&&me.nc.e==='santa'"),'card received')
    r=await EA("(()=>{const f=e=>{me.nc.e=e;me._eb=null;const D=der(me);return[D.s.luk,D.eb.expP||0]};return[f(''),f('santa')]})()");chk(r[1][0]-r[0][0]==3 and r[1][1]-r[0][1]==3,f'LUK +3 EXP +3% {r}')
    # after the festival: card still has art, name, stats, box
    await ev('off');await EA("(delete NCC.santa,delete NCT.santa,ncUI(),0)");await W(400);await A.screenshot(path='/tmp/t309_list.png');g0=await EA("invCount('xgift_r')");await A.click('[data-ncc=gift]');await W(200)
    r=await EA("(ncGift(),ncGift(),[invCount('xgift_r'),ncName('santa')])");dis=await A.evaluate("()=>document.querySelector('[data-ncc=gift]').disabled");chk(r==[g0+1,'ซานต้าลูมินา'] and dis,f'one box a day, all year {r}')
    chk(await EA("(()=>{const m=migrate(JSON.parse(JSON.stringify(ser())));return m.nc.g===dayKey()&&m.nc.e==='santa'})()"),'taking it is saved (no second box after a reload)')
    r=await EA("(me.nc.g='x',ncGift(),me.nc.e='',me.nc.g='x',ncGift(),invCount('xgift_r'))");chk(r==g0+2,f'next day again; only while worn {r}')
    r=await EA("(()=>{const s0=invCount('xsock');for(let i=0;i<300;i++)xmOpen('xgift_r');return invCount('xsock')-s0})()");chk(r==0,f'no useless stockings from boxes outside the festival {r}');await ev('on');r=await EA("(()=>{const s0=invCount('xsock');for(let i=0;i<60;i++)xmOpen('xgift_r');return invCount('xsock')-s0})()");chk(r>0,'stockings as before in the festival')
    r=await EA("(()=>{const c=document.createElement('canvas');c.width=500;c.height=760;ncCard(c.getContext('2d'),'santa',0,0,1);const d=c.getContext('2d').getImageData(170,190,160,230).data;let k=0;for(let i=0;i<d.length;i+=4)if(d[i]<90&&d[i+1]<60)k++;return k})()");chk(r>800,f'Santa is drawn on the card {r}')
    chk(not errs,'no page errors %s'%errs[:3]);print(f'{ok}/{n}');await b.close()
asyncio.run(m())
