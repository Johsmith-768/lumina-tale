# v0.9.9926 prologue: comes once when a new character is made, tap / back / skip / keys, again from both menus, both languages, small and wide screens
import asyncio,sys,json
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
U='http://localhost:8765/dbg.html';ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'FAIL',n,x)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    async def fresh(w,h,lang='th',touch=True):
        e=[];c=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=2,locale='th-TH',has_touch=touch,reduced_motion='reduce');await c.add_init_script("window.__noprol=0;localStorage.setItem('lumina-lang','%s')"%lang);await c.add_init_script(path='/tmp/fake3.js')
        P=await c.new_page();P.on('pageerror',lambda x:e.append(str(x)));await P.goto(U);await P.wait_for_timeout(900);return c,P,e
    on="()=>[...document.querySelectorAll('#prl figure')].findIndex(f=>f.classList.contains('on'))"
    for w,h in((360,640),(360,780),(412,915),(1280,720),(740,360)):
        c,P,e=await fresh(w,h);n='%dx%d '%(w,h)
        T(n+'not on the title',not await P.query_selector('#prl'))
        await P.click('#sxTitle');await P.wait_for_timeout(500);T(n+'comes with the first character',await P.evaluate(on)==0)
        bad0=[]
        for i in range(5):
            r=await P.evaluate("""()=>{const f=document.querySelector('#prl figure.on'),q=s=>f.querySelector(s).getBoundingClientRect(),im=f.querySelector('img'),n=document.querySelector('#prl .n').getBoundingClientRect(),x=document.querySelector('#prl .x').getBoundingClientRect(),sp=[...f.querySelectorAll('p>*')].map(s=>s.getBoundingClientRect()),c=document.querySelector('#prl .c').getBoundingClientRect();return{img:im.complete&&im.naturalWidth,txt:Math.max(...sp.map(s=>s.bottom))<=n.top+2,wide:sp.every(s=>s.left>=c.left&&s.right<=c.right),btn:n.bottom<=innerHeight&&n.height>=44,x:x.height===0||x.height>=44,one:sp.every(s=>s.height<60)}}""")
            if not(r['img']==720 and r['txt'] and r['wide'] and r['btn'] and r['x']):bad0.append((i,r))
            if (w,h)in((360,640),(360,780),(1280,720)):await P.screenshot(path='/tmp/o/au/pr_%d_%d_%d.png'%(w,h,i))
            await P.wait_for_timeout(260)
            if i<4:await P.mouse.click(w/2+20,h*.3);await P.wait_for_timeout(120)
        T(n+'picture and words fit on all five',not bad0,bad0[:1]);T(n+'five in a row',await P.evaluate(on)==4)
        await P.wait_for_timeout(260);await P.click('#prl .n');await P.wait_for_timeout(300);T(n+'last button leads to the new character',not await P.query_selector('#prl') and await P.is_visible('#sxNew'))
        if (w,h)==(360,780):
            await P.click('#sxNew [data-sx=back]');await P.wait_for_timeout(200);await P.click('#bNewC');await P.wait_for_timeout(300);T('only once',not await P.query_selector('#prl'))
            await P.click('#bGo');await P.wait_for_timeout(2500);T('the character is made and enters',await P.evaluate("()=>!!__g.me"))
            await P.evaluate("()=>{__g['((shOpen(),document.querySelector(\"[data-shm=prl]\").click(),0))']}");await P.wait_for_timeout(300);T('again from the book shelf',await P.evaluate(on)==0)
            x0=await P.evaluate("()=>[__g.me.tx,__g.me.ty]");await P.mouse.click(200,300);await P.wait_for_timeout(300);T('a tap does not walk the character',x0==await P.evaluate("()=>[__g.me.tx,__g.me.ty]") and await P.evaluate(on)==1)
            await P.mouse.click(20,300);await P.wait_for_timeout(300);T('left edge = back',await P.evaluate(on)==0)
            for k,v in(('ArrowRight',1),('Enter',2),('ArrowLeft',1)):await P.keyboard.press(k);await P.wait_for_timeout(300);T('key '+k,await P.evaluate(on)==v)
            await P.click('#prl .x');await P.wait_for_timeout(200);T('skip closes',not await P.query_selector('#prl'))
            await P.evaluate("()=>{const m=document.querySelector('#menupop');m.hidden=false}");await P.wait_for_timeout(200);await P.screenshot(path='/tmp/o/au/pr_menu.png')
        T(n+'no errors',not e,e[:2]);await c.close()
    c,P,e=await fresh(360,700,'en');await P.click('#sxTitle');await P.wait_for_timeout(500);tx=await P.evaluate("()=>document.querySelector('#prl').innerText");import re;T('English has no Thai left',not re.search('[ก-๙]',tx),tx[:60]);await P.screenshot(path='/tmp/o/au/pr_en.png');await P.keyboard.press('Escape');await P.wait_for_timeout(200);T('Esc closes',not await P.query_selector('#prl'));await c.close()
    # somebody with a character: never in the way, but in the menu on the character screen
    c,P,e=await fresh(360,700);await P.evaluate("s=>localStorage.setItem('lumina-online-v2',s)",sv('มะลิ','kn',45,'main',[],3000));await P.reload();await P.wait_for_timeout(900);await P.click('#sxTitle');await P.wait_for_timeout(400);T('old players are not stopped',not await P.query_selector('#prl') and await P.is_visible('#bPlay'))
    await P.click('#sxMore');await P.wait_for_timeout(200);await P.click('[data-sx=prl]');await P.wait_for_timeout(300);T('from the ... menu',await P.evaluate(on)==0);await P.click('#prl .x');await P.wait_for_timeout(200);await P.click('#bPlay');await P.wait_for_timeout(2500);await P.evaluate("()=>{document.querySelector('#menupop').hidden=false}");await P.wait_for_timeout(300);await P.screenshot(path='/tmp/o/au/pr_menu2.png');T('in the full menu',await P.is_visible('#menupop [data-act=shelf]'));T('the menu fits',await P.evaluate("()=>document.querySelector('#menupop').getBoundingClientRect().bottom<=innerHeight"));T('no errors',not e,e[:2]);await c.close();await b.close()
  print('PASS' if not bad else 'FAILED',ok,'/',ok+bad)
asyncio.run(m())
