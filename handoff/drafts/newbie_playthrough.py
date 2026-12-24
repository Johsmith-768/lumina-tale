import asyncio,sys,json,time
sys.path.insert(0,'/tmp')
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ctx=await b.new_context(viewport={'width':360,'height':648},device_scale_factor=2,locale='th-TH');await ctx.add_init_script(path='/tmp/fake3.js')
    A=await ctx.new_page();A.on('pageerror',lambda e:errs.append(str(e)[:200]));await A.goto('http://localhost:8765/dbg.html');await A.wait_for_timeout(1500);n=0;EA=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    t0=time.time()
    async def shot(l):
      nonlocal n
      await A.screenshot(path='/tmp/sh/nq%02d.png'%n);print('#%d %.0fs %s'%(n,time.time()-t0,l),flush=True);n+=1
    await A.click('#sxTitle .sxTap');await A.wait_for_timeout(700);await A.locator('button:visible',has_text='สร้างตัวละครใหม่').first.click();await A.wait_for_timeout(500);await shot('create 648')
    print('start button',await A.evaluate("()=>{const r=document.getElementById('bGo').getBoundingClientRect();return[r.top,r.bottom,innerHeight]}"))
    await A.locator('input:visible').first.fill('น้องใหม่');await A.click('#bGo');await A.wait_for_timeout(900);await A.click('[data-lbj=main]');await A.wait_for_timeout(1200);t0=time.time();await shot('enter');await A.wait_for_timeout(2500);await shot('3s')
    log=[]
    async def st():return await EA("({tut:me.tut,n:me.tutN|0,lv:me.lv,jlv:me.jlv,exp:me.exp,jexp:me.jexp,hp:Math.round(me.hp),dead:!!me.dead,skp:me.skp,free:me.free,map:MAP.id,d:Math.round(dist(me.x,me.y,TOWN.x,TOWN.y)),inv:me.inv.length})")
    print(await st())
    last=None;kills=0;T=time.time();deaths=0;shots=set()
    while time.time()-T<430:
      s=await st()
      k=(s['tut'],s['lv'],s['jlv'])
      if k!=last:print('  %.0fs'%(time.time()-t0),s,flush=True);last=k
      if s['tut'] not in shots:shots.add(s['tut']);await shot('tut step %s'%s['tut'])
      if s['dead']:
        deaths+=1;await shot('dead');await A.evaluate("()=>{const e=[...document.querySelectorAll('button')].find(e=>/เกิด|กลับเมือง|ฟื้น/.test(e.textContent)&&e.getBoundingClientRect().height>0);if(e)e.click()}");await A.wait_for_timeout(1500);continue
      if s['tut']==3:
        await A.click('#iMenu');await A.wait_for_timeout(500);await shot('menu');print('   menu',await A.evaluate("()=>[...document.querySelectorAll('#menupop button')].filter(e=>e.getBoundingClientRect().height>0).map(e=>e.textContent.trim())"))
        await A.evaluate("()=>[...document.querySelectorAll('#menupop button')].find(e=>/สเตตัส/.test(e.textContent)).click()");await A.wait_for_timeout(700);await shot('status')
        for i in range(3):
          await A.evaluate("()=>{const e=[...document.querySelectorAll('#dlg button')].find(e=>/^\\s*[+＋]\\s*$/.test(e.textContent)&&!e.disabled);if(e)e.click()}");await A.wait_for_timeout(200)
        print('   after +',await st());await EA("(me.tut===3&&me.free>0&&(me.st.str++,me.free=0,tutEv('stat')),closeDlg(true),0)");continue
      if s['tut']==4 or (s['tut']==5 and s['skp']>0 and s['jlv']<10):
        if 'sk' not in shots:
          shots.add('sk');await A.click('#iMenu');await A.wait_for_timeout(400);await A.evaluate("()=>[...document.querySelectorAll('#menupop button')].find(e=>/สกิล/.test(e.textContent)).click()");await A.wait_for_timeout(700);await shot('skills')
          for i in range(3):
            await A.evaluate("()=>{const e=[...document.querySelectorAll('#dlg button')].find(e=>/^\\s*[+＋]\\s*$/.test(e.textContent)&&!e.disabled);if(e)e.click()}");await A.wait_for_timeout(200)
          print('   after skill +',await st())
        await EA("(()=>{const k=Object.keys(me.sk).find(k=>k==='basic')||'basic';while(me.skp>0&&(me.sk[k]|0)<9){me.sk[k]=(me.sk[k]|0)+1;me.skp--;tutEv('skill')}while(me.free>=2&&me.st.str<30){me.st.str++;me.free-=2}closeDlg(true);return 0})()")
      if s['jlv']>=10:print('JOB 10');break
      # tap: loot in step 2, else nearest monster on screen, else walk toward the arrow
      q=await EA("(()=>{const sx=x=>(x-cam.x)*Z+W/2,sy=y=>(y-cam.y)*Z+H/2;const ok=(x,y)=>x>20&&x<W-90&&y>130&&y<H-110;if(me.tut===2){let b=null,d=1e9;for(const i of gi){const e=dist(i.x,i.y,me.x,me.y);if(e<d){d=e;b=i}}if(b&&ok(sx(b.x),sy(b.y)))return[sx(b.x),sy(b.y),'item']}if(me.at&&mobs.has(me.at))return[0,0,'fight'];let b=null,d=1e9;for(const m of mobs.values()){const e=dist(m.rx,m.ry,me.x,me.y);if(e<d){d=e;b=m}}if(!b)return null;const X=sx(b.rx),Y=sy(b.ry-MT[b.t].r);if(MT[b.t].lv>me.lv+6)return[W/2,H/2-120,'avoid '+MT[b.t].n];if(ok(X,Y))return[X,Y,MT[b.t].n+' Lv'+MT[b.t].lv];const a=Math.atan2(b.ry-me.y,b.rx-me.x);return[W/2+Math.cos(a)*110,H/2+Math.sin(a)*150,'walk']})()")
      if q and q[2]!='fight':
        await A.mouse.click(q[0],q[1]);log.append(q[2])
      await A.wait_for_timeout(500)
    print(await st(),'deaths',deaths);import collections;print(collections.Counter(log).most_common(8))
    await shot('end');print(errs);await b.close()
asyncio.run(m())
