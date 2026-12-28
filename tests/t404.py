# v0.99605 sign "new version, tap to update" on the public shape /st/ (build: cd online && python3 build.py stest /tmp/srv/dbg.html /tmp/srv/st/index.html)
import asyncio,sys,json,os
sys.path.insert(0,'/tmp')
from h import sv
from playwright.async_api import async_playwright
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'FAIL',n,'' if c else x)
SAVE="localStorage.setItem('lumina-lang','th');sessionStorage.__ld||(sessionStorage.__ld=1,localStorage.setItem('lumina-online-v2',%s));"%json.dumps(sv('m','rk',60,'main',[],900))
S='/tmp/srv/st/'
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];src=open(S+'index.html').read();sw=open(S+'sw.js').read();V=sw.split("VER='")[1].split("'")[0];N='0.99999';js=S+f'js/game-{N}.js'
    ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=2);await ctx.add_init_script("window.__fakeAutoLogin=1;window.__swT=300;window.__upT=1e9;"+SAVE);A=await ctx.new_page();A.on('pageerror',lambda x:e.append(str(x)))
    await A.goto('http://localhost:8765/st/');await A.wait_for_timeout(5000);E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    try:
      r=await E("[vNew('0.99605','0.99604'),vNew('0.99604','0.99604'),vNew('0.99604','0.99605'),vNew('0.99605','0.9.9960'),vNew('1.0','0.99605'),vNew('0.99605','1.0')]");T('which one is newer',r==[True,False,False,True,True,False],r)
      await E("updAsk(0)");T('same version: no sign',await E("UPD.v===''&&!UPD.el"))
      open(S+'sw.js','w').write(sw.replace(V,N));await E("updAsk(0)");T('new worker but the page is not there yet: no sign',await E("UPD.v===''"))
      open(js,'w').write(open(S+f'js/game-{V}.js').read().replace(f"VER='{V}'",f"VER='{N}'"));open(S+'index.html','w').write(src.replace(V,N))
      await E("(UPD.q=performance.now(),updAsk(6e5))");T('not asked too often',await E("UPD.v===''"))
      await E("updAsk(0)");T('title screen: the sign',await E(f"UPD.v==='{N}'&&!!UPD.el"));await A.screenshot(path='/tmp/o/t404_title.png')
      hit=lambda s:A.evaluate("s=>{const b=document.querySelector(s),r=b.getBoundingClientRect(),h=document.elementFromPoint(r.x+r.width/2,r.y+r.height/2);return[b===h,r.left>=0&&r.right<=innerWidth]}",s)
      r=await hit('#updS [data-updb=go]');T('button on top, inside the screen',r==[True,True],r)
      await A.click('#updS [data-updb=x]');T('× = gone for 30 minutes',await E("(updTick(),!UPD.el&&UPD.at>Date.now()+17e5)"));await E("(UPD.at=0,0)")
      await A.click('#sxTitle',position={'x':60,'y':600});await A.wait_for_timeout(600);await A.click('#bEnter');await A.click('[data-sx=lcode]');await A.fill('#lbCode','main');await A.click('[data-sx=lcodego]');await A.wait_for_timeout(5000);print('   in game',await E("!!me"))
      await E("(me.tut=9,closeDlg(),$('#prlBox')&&prlClose(),0)");await A.wait_for_timeout(1500);T('in the game: the sign',await E("(updTick(),!!UPD.el)"),await E("[UPD.v,NS.st,dlgKind,!!me&&me.dead,!!me&&inCombat()]"));await A.screenshot(path='/tmp/o/t404_game.png')
      T('hidden in a fight',await E("(()=>{me.atkA=now();updTick();return!UPD.el})()"));T('hidden with a window open',await E("(()=>{me.atkA=-1e9;me.huT=-1e9;statUI&&0;invUI();updTick();const r=!UPD.el;closeDlg();updTick();return r&&!!UPD.el})()"))
      T('hidden while trading and with a shop open',await E("(()=>{TR={};updTick();const a=!UPD.el;TR=null;me.vd={};updTick();const c=!UPD.el;me.vd=null;updTick();return a&&c&&!!UPD.el})()"))
      r=await hit('#updS [data-updb=go]');T('nothing over the button in the game',r==[True,True],r)
      z=await E("(me.z=4321,me.z)");await A.click('#updS [data-updb=go]');await A.wait_for_timeout(6000);r=await A.evaluate("[document.querySelector('#sxVer').textContent,JSON.parse(localStorage.getItem('lumina-online-v2')).slots[0].z]");T('one tap: saved and the new version runs',r==['v'+N,4321],r)
      await E("updAsk(0)");T('then no sign any more',await E("UPD.v===''&&!UPD.el"))
      # a friend with a newer version in the room makes the page ask
      T('a peer with a newer version makes it ask',await E("(()=>{UPD.q=-1e9;ingest('zz0000xx',{s:{},p:{}},{v:'0.999999'});return performance.now()-UPD.q<1000})()"))
    finally:
      open(S+'index.html','w').write(src);open(S+'sw.js','w').write(sw);os.path.exists(js) and os.remove(js)
    await ctx.close();ctx=await b.new_context(viewport={'width':360,'height':748});await ctx.add_init_script(SAVE);A=await ctx.new_page();await A.goto('http://localhost:8765/dbg.html');await A.wait_for_timeout(1500);T('Claude version: never asks',await A.evaluate("s=>__g[s]","(UPD.q=-1e9,updAsk(0),UPD.q)")==-1e9)
    T('no page errors',not e,e[:2]);print(f'{ok} pass {bad} fail');await b.close()
asyncio.run(m())
