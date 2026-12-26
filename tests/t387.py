# v0.9.9945 app on the home screen (public shape /st/): manifest, icons, worker keeps one release together, starts without a line; card, how-to; net sign; nothing of guild/market is sent without a line
import asyncio,sys,json,re
sys.path.insert(0,'/tmp')
from h import sv
from playwright.async_api import async_playwright
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'FAIL',n,x)
SAVE="localStorage.setItem('lumina-lang','th');sessionStorage.__ld||(sessionStorage.__ld=1,localStorage.setItem('lumina-online-v2',%s));"%json.dumps(sv('m','rk',60,'main',[],900))
IOS='Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.5 Mobile/15E148 Safari/604.1'
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];U='http://localhost:8765/st/'
    # 1. manifest and worker
    ctx=await b.new_context(viewport={'width':360,'height':648});await ctx.add_init_script("window.__swT=300;window.__fakeAutoLogin=1;"+SAVE);A=await ctx.new_page();A.on('pageerror',lambda x:e.append(str(x)))
    await A.goto(U);await A.wait_for_timeout(5000);c=await ctx.new_cdp_session(A);r=await c.send('Page.getAppManifest');T('manifest has no faults',r['url'].endswith('manifest.webmanifest') and not r['errors'],r['errors'])
    try:r=(await c.send('Page.getInstallabilityErrors'))['installabilityErrors'];T('the browser finds it installable',[x['errorId'] for x in r if x['errorId']!='in-incognito']==[],r)
    except Exception as x:print('   installability not asked',str(x)[:80])
    r=await A.evaluate("async()=>{const k=await caches.keys(),c=await caches.open(k[0]);return[k,(await c.keys()).map(x=>x.url.split('/st/')[1])]}");V=r[0][0].split('-')[1]
    T('one box with page, code, icon',len(r[0])==1 and set(r[1])>={'','js/game-'+V+'.js','manifest.webmanifest','icons/icon-192.png'},r)
    await ctx.set_offline(True);await A.reload();await A.wait_for_timeout(4500);T('opens without a line',await A.evaluate("()=>!!document.querySelector('#sxGo')&&!document.querySelector('#start').hidden&&document.querySelector('#sxVer').textContent.includes('%s')"%V));await A.screenshot(path='/tmp/o/t387_off.png')
    await ctx.set_offline(False)
    # a new release: page always from the net; old box goes when the new worker is in
    async def newp(rt):
        r=await rt.fetch();t=(await r.text()).replace(V,'9.9.9');await rt.fulfill(status=200,body=t,headers={'content-type':r.headers.get('content-type','text/html')})
    src=open('/tmp/srv/st/index.html').read();sw=open('/tmp/srv/st/sw.js').read();js='/tmp/srv/st/js/game-%s.js'%V
    try:
      open('/tmp/srv/st/js/game-9.9.9.js','w').write(open(js).read().replace("VER='%s'"%V,"VER='9.9.9'"));open('/tmp/srv/st/index.html','w').write(src.replace(V,'9.9.9'))
      await A.reload();await A.wait_for_timeout(3500);T('with a line the new page comes at once',await A.evaluate("()=>document.querySelector('#sxVer').textContent.includes('9.9.9')"))
      k=await A.evaluate("()=>caches.keys()");T('old box still whole until the new worker',k==['lumina-'+V],k)
      open('/tmp/srv/st/sw.js','w').write(sw.replace(V,'9.9.9'));await A.evaluate("async()=>{const r=await navigator.serviceWorker.getRegistration();await r.update()}");await A.wait_for_timeout(2500);k=await A.evaluate("()=>caches.keys()");T('then only the new box',k==['lumina-9.9.9'],k)
    finally:
      open('/tmp/srv/st/index.html','w').write(src);open('/tmp/srv/st/sw.js','w').write(sw);import os;os.remove('/tmp/srv/st/js/game-9.9.9.js')
    await ctx.close()
    # 2. card and how-to (debug page as the public one)
    D='http://localhost:8765/fbt.html'
    async def new(init='',**kw):
      ctx=await b.new_context(viewport={'width':360,'height':648},**kw);await ctx.add_init_script("window.LUMI_PUB=1;window.__fakeAutoLogin=1;"+SAVE+init);A=await ctx.new_page();A.on('pageerror',lambda x:e.append(str(x)));await A.goto(D);await A.wait_for_timeout(3800);return ctx,A,lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    BIP="window.LUMI_BIP={prompt(){window.PR=1},userChoice:Promise.resolve({outcome:'accepted'})};"
    ctx,A,E=await new(BIP);T('no card before 10 minutes of play',await A.evaluate("()=>!document.getElementById('apCard')"));await E("(AP.m=11,apSave(),apCard(),0)")
    r=await A.evaluate("()=>{const c=document.getElementById('apCard').getBoundingClientRect(),g=document.getElementById('sxGo').getBoundingClientRect(),i=document.querySelector('#apCard img');return[c.bottom<g.top,c.left>=0&&c.right<=innerWidth]}");T('card above the start button',all(r),r);await A.screenshot(path='/tmp/o/t387_card.png')
    await A.click('#apCard .g');await A.wait_for_timeout(300);r=await A.evaluate("()=>[window.PR,!document.getElementById('apCard'),!document.querySelector('#sxTitle').hidden]");T('button asks the browser, start screen untouched',r==[1,True,True],r);await ctx.close()
    ctx,A,E=await new(BIP+"sessionStorage.__ap||(sessionStorage.__ap=1,localStorage.setItem('lumina-app','{\"m\":20}'));");await A.wait_for_timeout(1500);await A.click('#apCard .x');await A.reload();await A.wait_for_timeout(5000);T('closed once, never again',await A.evaluate("()=>!document.getElementById('apCard')"));await ctx.close()
    ctx,A,E=await new("localStorage.setItem('lumina-app','{\"m\":20}');",user_agent=IOS);await A.wait_for_timeout(1500);await A.click('#apCard .g');await A.wait_for_timeout(200);t=await A.inner_text('#apHelp');T('iPhone: how-to with the save warning','Safari' in t and 'เซฟแยก' in t,'');await A.screenshot(path='/tmp/o/t387_ios.png');await A.click('#apHelp [data-ap=bak]');await A.wait_for_timeout(300);T('and a way to back up',await A.evaluate("()=>!!document.getElementById('bakUI')&&!document.getElementById('apHelp')"));await ctx.close()
    # 3. sign
    ctx,A,E=await new();await A.click('#sxTitle');await A.wait_for_timeout(500);await A.click('#bEnter');await A.click('[data-sx=lcode]');await A.fill('#lbCode','main');await A.click('[data-sx=lcodego]');await A.wait_for_timeout(3500)
    st="[NS.st,NS.el?NS.el.innerText:'']";T('no sign while the line is fine',await E("[online,NS.st]")==[True,0],await E("[online,NS.st]"))
    await A.evaluate("()=>{window.__fbDown=1;__fakefbNet(false)}");await A.wait_for_timeout(1200);T('a hiccup shows nothing',(await E(st))[0]==0);await A.wait_for_timeout(2600);r=await E(st);T('lost: sign',r[0]==1 and 'เน็ตหลุด' in r[1],r);await A.screenshot(path='/tmp/o/t387_s1.png')
    r=await E("(()=>{const x=me.x;me.tx=me.x+60;return 1})()");await A.wait_for_timeout(600);T('the game goes on',await E("Math.abs(me.x-me.tx)<60"))
    r=await E("(async()=>{const t=performance.now(),g=await guildP;try{await g.upd({'gwk/x':1});return'sent'}catch(e){return[e.code,Math.round((performance.now()-t)/1000)]}})()");T('guild, market, trade: refused, not kept for later',r==['unavailable',6],r)
    await E("(NS.h=-1e9,NS.t-=30000,nsTick(),0)");w=await A.evaluate("()=>{const r=document.getElementById('netS').getBoundingClientRect(),q=document.querySelector('#netS button');return[r.left>=0,r.right<=innerWidth,r.height<70,q.scrollWidth<=q.clientWidth]}");T('sign fits, in two lines',all(w),w);r=await E(st);T('30 s: red with a button',r[0]==2 and 'ลองใหม่' in r[1] and 'แลกของ' in r[1],r);await A.screenshot(path='/tmp/o/t387_s2.png')
    await A.click('#netS button');T('button asks for the line again',await A.evaluate("()=>window.__fbGo")==1)
    await A.evaluate("()=>{window.__fbDown=0;__fakefbNet(true)}");await A.wait_for_timeout(700);r=await E(st);T('back: green',r[0]==3 and 'กลับมา' in r[1],r);await A.screenshot(path='/tmp/o/t387_s3.png');await A.wait_for_timeout(2600);T('and away',(await E(st))[0]==0)
    r=await E("(async()=>{const g=await guildP;const t=performance.now();try{await g.upd({'gwk/x':1})}catch(e){if(e.code==='unavailable')return 'no'}return performance.now()-t<1500})()");T('writes go again',r is True,r)
    await ctx.set_offline(True);await A.wait_for_timeout(1700);T('phone says no net: sign soon',(await E(st))[0]==1);await ctx.set_offline(False);await A.wait_for_timeout(800);T('back again',(await E(st))[0]==3);await ctx.close()
    T('no errors',not e,e[:3]);await b.close()
  print('PASS' if not bad else 'FAILED',ok,'/',ok+bad)
asyncio.run(m())
