# v0.9.975 first steps: a bot that only follows the green ring and the green arrow gets from the title screen to its first job. Args: picture folder, "full" = no EXP help
import asyncio,sys,time
sys.path.insert(0,'/tmp')
from playwright.async_api import async_playwright
OUT=sys.argv[1] if len(sys.argv)>1 else None;FULL='full' in sys.argv
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ok=n=0
    def chk(c,l):
      nonlocal ok,n
      n+=1;ok+=bool(c);print('OK ' if c else 'FAIL',l,flush=True)
    ctx=await b.new_context(viewport={'width':360,'height':648},device_scale_factor=2,locale='th-TH');await ctx.add_init_script(path='/tmp/fake3.js')
    A=await ctx.new_page();A.on('pageerror',lambda e:errs.append(str(e)[:200]));EA=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);seen=set()
    async def shot(k):
      if OUT and OUT!='full' and k not in seen:seen.add(k);await A.screenshot(path=OUT+'/f_%s.png'%k)
    await A.goto('http://localhost:8765/dbg.html');await A.wait_for_timeout(1800)
    await A.mouse.click(180,324);await A.wait_for_timeout(900);chk(await A.evaluate("()=>!document.getElementById('sxNew').hidden&&!document.getElementById('newsAll')"),'a tap in the middle of the title goes to making a character')
    r=await A.evaluate("()=>{const r=document.getElementById('bGo').getBoundingClientRect(),e=document.elementFromPoint(r.left+r.width/2,r.top+r.height/2);return[r.top,r.bottom,e&&e.id]}");chk(r[1]<=648 and r[2]=='bGo','start button is on screen without scrolling %s'%[round(r[0]),round(r[1])]);await shot('create')
    await A.fill('#nm','น้องใหม่');await A.click('#bGo');await A.wait_for_timeout(1800);chk(await EA("!!me&&me.code==='main'"),'straight into the common room')
    V="()=>[...document.querySelectorAll('#menupop [data-act]')].filter(e=>e.getBoundingClientRect().height>0).map(e=>e.dataset.act)"
    H="()=>['#nyI','#mlI','#bossI','#pchip','#log','#mhint'].filter(s=>{const e=document.querySelector(s);return e&&e.getBoundingClientRect().height>0})"
    await A.wait_for_timeout(1500);chk((await A.evaluate(H))==[],'quiet screen');await shot('start')
    t0=time.time();log=[];last=None;deaths=0;taps=0;bad=[];sawPot=sawMenu=False
    while time.time()-t0<(560 if FULL else 150):
      s=await EA("({t:me.tut|0,lv:me.lv,j:me.jlv,b:L(me,'basic'),c:me.c,d:!!me.dead,hp:Math.round(me.hp),r:gsReady()})");k=(s['t'],s['j'],s['b'])
      if k!=last:print('  %3.0fs'%(time.time()-t0),s,flush=True);last=k
      if s['d']:
        deaths+=1;await shot('dead');await A.locator('#dead button:visible, button:visible:has-text("ฟื้นที่เมือง")').first.click();await A.wait_for_timeout(900);continue
      if s['r'] or s['c']!='nv':break
      if not FULL and s['t']==5 and s['j']<10:await EA("(gainExp(0,Math.ceil(jneed(me.c,me.jlv)*.34)),0)")
      R=await A.evaluate("()=>{const e=document.getElementById('gsR'),t=document.getElementById('gsT');if(!e||e.hidden)return null;const r=e.getBoundingClientRect(),q=t.getBoundingClientRect();return[r.left+r.width/2,r.top+r.height/2,t.textContent,e.className,q.left>=0&&q.right<=innerWidth&&q.top>=0&&q.bottom<=innerHeight&&(q.bottom<=r.top+2||q.top>=r.bottom-2)]}")
      if R:
        taps+=1;await shot('ring%d_%s'%(s['t'],R[2][:14].replace(' ','')));sawPot|='ขวดยา' in R[2]
        if not R[4]:bad.append(R[2])
        vis=await A.evaluate(V)
        if vis:sawMenu=True;(sorted(vis)!=sorted(['inv','skill','stat','sound','bak','leave'])) and bad.append(str(vis))
        await A.mouse.click(R[0],R[1]);await A.wait_for_timeout(420);continue
      q=await EA("(()=>{const T=tutTarget();if(me.at&&mobs.has(me.at))return[0,0,'f'];if(!T)return null;const X=(T.x-cam.x)*Z+W/2,Y=(T.y-14-cam.y)*Z+H/2;if(X>20&&X<W-95&&Y>140&&Y<H-80)return[X,Y,'t'];const a=Math.atan2(T.y-me.y,T.x-me.x);return[W/2+Math.cos(a)*105,H/2+Math.sin(a)*140,'w']})()")
      if q and q[2]!='f':await A.mouse.click(q[0],q[1])
      await A.wait_for_timeout(450)
      if await A.evaluate("()=>!document.getElementById('dlg').hidden") and s['t'] not in(3,4,5):await A.click('#dX')
    s=await EA("({t:me.tut|0,j:me.jlv,b:L(me,'basic'),r:gsReady(),st:me.st.str,z:me.z})");print('  end %.0fs'%(time.time()-t0),s,'deaths',deaths,'ring taps',taps,'potion ring',sawPot)
    chk(s['r'],'reached "choose a job" by following ring and arrow only');chk(s['st']>1,'the ring led through adding STR');chk(sawMenu and not bad,'menu had six buttons, tips on screen and beside their button %s'%bad[:3])
    await A.wait_for_timeout(700);await shot('ready')
    # job master, then everything opens by level
    await EA("(()=>{const n=NPC.find(n=>n.k==='job');me.x=me.tx=n.x+20;me.y=me.ty=n.y+34;me.at=0;closeDlg();return 0})()");await A.wait_for_timeout(900);c=await EA("(()=>{const n=NPC.find(n=>n.k==='job');return[(n.x-cam.x)*Z+W/2,(n.y-30-cam.y)*Z+H/2]})()");await A.mouse.click(*c);await A.wait_for_timeout(1300)
    await A.locator('#dlg button',has_text='นักดาบ').first.click();await A.wait_for_timeout(600);h=await A.locator('#dlg button',has_text='กดค้าง').first.bounding_box();await A.mouse.move(h['x']+40,h['y']+20);await A.mouse.down();await A.wait_for_timeout(2600);await A.mouse.up();await A.wait_for_timeout(1500)
    chk(await EA("me.c==='sw'&&!nqOn()"),'became a swordsman, quiet mode over');await EA("(closeDlg(),renderBar(),0)");await A.wait_for_timeout(500);await A.click('#iMenu');await A.wait_for_timeout(300);v=await A.evaluate(V);lv=await EA("me.lv");chk('friend' in v if lv>=5 else 'friend' not in v,'menu follows the level again (Lv%d: %d buttons)'%(lv,len(v)));chk('vend' not in v and 'star' not in v,'locked menus stay locked after the bar is redrawn');await shot('after')
    chk(not errs,'no page errors %s'%errs[:2]);print('%d/%d'%(ok,n));await b.close()
asyncio.run(m())
