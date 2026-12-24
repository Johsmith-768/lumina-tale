# v0.9.989 loading screen: visible while the page is still coming in, fades into the title, never blocks taps, goes away even if the game fails, online build too
import asyncio,sys,time
from playwright.async_api import async_playwright
ok=0;bad=0
def chk(c,m):
    global ok,bad
    if c:ok+=1
    else:bad+=1
    print('PASS' if c else 'FAIL',m)
H=open('/tmp/srv/dbg.html','rb').read()
async def slow(cut,wait,r,w):
    # one request: first part at once, the rest after a wait
    try:await r.readuntil(b'\r\n\r\n')
    except Exception:return
    w.write(b'HTTP/1.1 200 OK\r\nContent-Type: text/html; charset=utf-8\r\nConnection: close\r\n\r\n'+H[:cut]);await w.drain();await asyncio.sleep(wait)
    try:w.write(H[cut:]);await w.drain();w.close()
    except Exception:pass
async def m():
  cut=H.index(b'/* ---------- start screens');s=await asyncio.start_server(lambda r,w:slow(cut,4,r,w),'127.0.0.1',8791)
  async with async_playwright() as p:
    b=await p.chromium.launch();er=[]
    async def pg(**k):
        c=await b.new_context(viewport={'width':360,'height':648},**k);A=await c.new_page();A.on('pageerror',lambda e:er.append(str(e)));return A
    A=await pg(locale='th-TH');t0=time.time();await A.goto('http://127.0.0.1:8791/',wait_until='commit');await A.wait_for_timeout(1500)
    r=await A.evaluate("()=>[!!document.getElementById('ldS'),typeof window.__g,document.getElementById('ldT').textContent,(performance.getEntriesByName('first-contentful-paint')[0]||{}).startTime,[...document.querySelectorAll('#ldS .p')].filter(e=>+getComputedStyle(e).opacity>.5).length]")
    chk(r[0] and r[1]=='undefined' and r[2]=='กำลังโหลด…','shows while the page is still loading %s'%r);chk(r[3] and r[3]<1200,'painted early (%s ms)'%r[3]);chk(3<=r[4]<11,'the moon is partly full (%s)'%r[4]);await A.screenshot(path='/tmp/t350_wait.png')
    await A.wait_for_function("()=>!document.getElementById('ldS')",timeout=20000);chk(await A.evaluate("()=>!document.getElementById('sxTitle').hidden"),'then the title screen');chk(await A.evaluate("()=>document.getElementById('ldW').media")=='all','fonts switched on');await A.click('#sxGo');await A.wait_for_timeout(300);chk(await A.evaluate("()=>document.getElementById('sxTitle').hidden"),'tap works');await A.close()
    A=await pg(locale='en-US');await A.goto('http://127.0.0.1:8791/',wait_until='commit');await A.wait_for_timeout(800);chk(await A.inner_text('#ldT')=='Loading…','English text');await A.close()
    # the picture lines up with the title screen at every size
    for w,h in((360,560),(360,648),(390,844),(900,700)):
        A=await pg(locale='th-TH');await A.set_viewport_size({'width':w,'height':h});await A.add_init_script("window.__hold=1;Object.defineProperty(window,'ldDone',{configurable:true,get(){return window.__hold?()=>{}:window.__ld},set(v){window.__ld=v}})");await A.goto('http://localhost:8765/dbg.html');await A.wait_for_timeout(900)
        r=await A.evaluate("()=>{const R=document.getElementById('ldM').getBoundingClientRect(),L=__g['(SX.L)'],k=__g['(SX.k)'],w=__g['(SX.w)'];return[R.left+R.width/2-L.cx*k,R.top+R.height/2-L.my*k,R.width/2-L.mr*k].map(v=>+v.toFixed(2))}");chk(max(map(abs,r))<1,'%dx%d moon in the title moon\'s place %s'%(w,h,r))
        await A.evaluate("()=>{__hold=0;ldDone()}");e=await A.evaluate("()=>{const e=document.elementFromPoint(innerWidth/2,innerHeight*.5);return!!e.closest('#start')}");chk(e,'taps pass through during the fade');await A.close()
    # game code breaks: the picture leaves by itself
    A=await pg();n=len(er);await A.route('**/dbg.html',lambda ro:ro.fulfill(body=(H[:cut]+b'\nthrow new Error("boom");').decode('utf8','ignore')+'</script>',content_type='text/html; charset=utf-8'));await A.goto('http://localhost:8765/dbg.html');await A.wait_for_timeout(7500);chk(await A.evaluate("()=>!document.getElementById('ldS')"),'leaves by itself when the game fails');del er[n:];await A.close()
    # online build: the picture is there before the Firebase part
    o=open('/tmp/srv/fbt.html').read();chk(0<o.index('id="ldS"')<o.index('FBCFG'),'online: loading screen first, Firebase after');A=await pg(locale='th-TH');await A.goto('http://localhost:8765/fbt.html');await A.wait_for_timeout(2500);chk(await A.evaluate("()=>!document.getElementById('ldS')&&!!document.getElementById('fbA')"),'online: sign-in gate shows');await A.close()
    chk(not er,'no page errors %s'%er[:3]);await b.close();print('%d/%d'%(ok,ok+bad))
asyncio.run(m())
