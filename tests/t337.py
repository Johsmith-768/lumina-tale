# v0.9.976 grouped menu: headings, sizes, every button opens its window, dots, locks by level, toast beside it
import asyncio,sys
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
OUT=sys.argv[1] if len(sys.argv)>1 else None
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ok=n=0
    def chk(c,l):
      nonlocal ok,n
      n+=1;ok+=bool(c);print('OK ' if c else 'FAIL',l,flush=True)
    async def mk(lang='th',touch=True):
      ctx=await b.new_context(viewport={'width':390,'height':780},device_scale_factor=2,locale='th-TH',has_touch=touch,is_mobile=touch);await ctx.add_init_script("localStorage.setItem('lumina-lang','%s')"%lang);await ctx.add_init_script(path='/tmp/fake3.js');A=await page(ctx,errs,'A',sv('มะลิ','rk',120,'main',[],100));await A.wait_for_timeout(1200);return A
    A=await mk();EA=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);await EA("(gUser=true,me.tut=0,cloud.gm=true,me.lnk=me.lnk,renderBar(),0)")
    G="""()=>{const m=document.getElementById('menupop'),r=m.getBoundingClientRect(),B=[...m.querySelectorAll('button')].filter(e=>e.getBoundingClientRect().height>0),q=B.map(e=>e.getBoundingClientRect());let ov=0,cut=[];q.forEach((a,i)=>{q.forEach((c,j)=>{if(j>i&&a.left<c.right-1&&c.left<a.right-1&&a.top<c.bottom-1&&c.top<a.bottom-1)ov++});const t=document.createRange();t.selectNodeContents(B[i].querySelector('span'));const z=t.getBoundingClientRect();if(z.left<q[i].left||z.right>q[i].right||z.top<q[i].top||z.bottom>q[i].bottom+1)cut.push(B[i].dataset.act)});const h=document.getElementById('hotrow').getBoundingClientRect();return{n:B.length,h:Math.round(r.height),l:r.left,rt:r.right,bot:Math.round(r.bottom),bar:Math.round(h.top),ov,cut,scroll:m.scrollHeight>m.clientHeight+1,mn:Math.round(Math.min(...q.map(a=>a.height))),hd:[...m.querySelectorAll('h6')].filter(e=>e.getBoundingClientRect().height>0).length}}"""
    for w,h in((360,648),(390,780),(320,568),(412,915),(780,360)):
      await A.set_viewport_size({'width':w,'height':h});await A.wait_for_timeout(500);await A.tap('#iMenu');await A.wait_for_timeout(350);r=await A.evaluate(G)
      if OUT:await A.screenshot(path=OUT+'/mn_%d.png'%w)
      chk(r['l']>=0 and r['rt']<=w and r['bot']<=h and not r['ov'] and not r['cut'] and r['mn']>=38 and r['hd']==5 and (r['bot']<=r['bar'] or not r['bar'] or r['scroll'] or h<600),'%dx%d fits: %s'%(w,h,r));await A.evaluate("()=>{document.getElementById('menupop').hidden=true}")
    await A.set_viewport_size({'width':360,'height':648});await A.wait_for_timeout(400)
    acts=await A.evaluate("()=>[...document.querySelectorAll('#menupop button:not([hidden])')].map(e=>e.dataset.act)");chk(len(acts)==len(set(acts)) and {'inv','skill','stat','mail','pet','star','lf','col','sq','shelf','ny','view','chat','friend','guild','vend','sound','log','leave','mod'}<=set(acts) and not {'sit','pick'}&set(acts),'all buttons are there once (%d)'%len(acts))
    bad=[]
    for a in acts:
      if a in('fs','leave','view','chat','vend','mod','map','shelf','prl'):continue
      await EA("(closeDlg(true),0)");await A.tap('#iMenu');await A.wait_for_timeout(120);await A.tap('#menupop [data-act=%s]'%a);await A.wait_for_timeout(350)
      if not await A.evaluate("()=>!document.getElementById('dlg').hidden&&document.getElementById('menupop').hidden"):bad.append(a)
    chk(not bad,'buttons open their windows and the menu closes %s'%bad);await EA("(closeDlg(true),0)")
    await A.tap('#iMenu');await A.wait_for_timeout(150);await A.touchscreen.tap(180,560);await A.wait_for_timeout(200);chk(await A.evaluate("()=>document.getElementById('menupop').hidden"),'a tap outside closes it')
    await EA("(me.free=814,me.skp=3,FRQ.push({id:'X',n:'a',c:'kn',lv:1}),frBadge(),0)");await A.tap('#iMenu');await A.wait_for_timeout(500);await EA("(toast('ยา HP หมดแล้ว!'),0)");await A.wait_for_timeout(400)
    r=await A.evaluate("()=>{const q=s=>document.querySelector(s),T=q('#toast').getBoundingClientRect(),M=q('#menupop').getBoundingClientRect(),H=q('#hotrow').getBoundingClientRect();return{free:q('[data-badge=free]').textContent,ny:!q('[data-badge=ny]').hidden,mail:!q('.mlc').hidden,key:getComputedStyle(q('#menupop small')).display,toast:T.top>=M.bottom-1&&(T.bottom<=H.top+1||!H.height||H.top===0),t:[T.top,M.bottom,T.bottom,H.top].map(Math.round),fr:q('#menupop [data-act=friend]').dataset.frb}}")
    if OUT:await A.screenshot(path=OUT+'/mn_dots.png')
    chk(r['free']=='99+' and r['ny'] and r['fr']=='1','dots: %s'%r);chk(r['key']=='none','no keyboard letters on a phone');chk(r['toast'],'a message does not cover the buttons %s'%r['t'])
    await EA("(closeMenu(),me.lv=3,me.c='nv',renderBar(),0)");await A.wait_for_timeout(400);await A.tap('#iMenu');await A.wait_for_timeout(300);r=await A.evaluate(G);chk(r['hd']==4 and r['n']<18,'Lv3: locked buttons hidden (%d shown)'%r['n'])
    B=await mk('en',False);await B.set_viewport_size({'width':360,'height':648});await B.wait_for_timeout(300);await B.click('#iMenu');await B.wait_for_timeout(500);r=await B.evaluate(G);chk(not r['cut'] and not r['ov'],'English fits %s'%r['cut'])
    if OUT:await B.screenshot(path=OUT+'/mn_en.png')
    chk(not errs,'no page errors %s'%errs[:2]);print('%d/%d'%(ok,n));await b.close()
asyncio.run(m())
