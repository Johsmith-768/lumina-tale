# v0.9.988 new start screens: title, select, create, lobby at phone, small and desktop sizes; direct play; menu, delete, swipe, keyboard, language, two players
import asyncio,sys,json
sys.path.insert(0,'/tmp')
from h import sv
from playwright.async_api import async_playwright
ok=0;bad=0
def chk(c,m):
    global ok,bad
    if c:ok+=1
    else:bad+=1
    print('PASS' if c else 'FAIL',m)
def slots(L):
    L=[[x for x in json.loads(sv(a,c,l,'main',[],50000))['slots'] if x][0] for a,c,l in L];return json.dumps({'sel':0,'slots':L+[None]*(12-len(L))})
T=[('เรด','rk',120),('มะลิ','wz',62),('น้องฟ้า','ht',41)]
HIT="(q)=>{const e=document.querySelector(q);if(!e)return null;const r=e.getBoundingClientRect(),h=document.elementFromPoint(r.left+r.width/2,r.top+r.height/2);return[Math.round(r.left),Math.round(r.top),Math.round(r.right),Math.round(r.bottom),!!h&&(h===e||e.contains(h)),innerWidth,innerHeight]}"
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();er=[]
    async def new(L,w=360,h=648,ctx=None,lang='th',net=0):
        if not ctx:
            ctx=await b.new_context(viewport={'width':w,'height':h},locale='th-TH')
            if net:await ctx.add_init_script(path='/tmp/fake3.js')
        A=await ctx.new_page();A.on('pageerror',lambda e:er.append(str(e)));A.on('console',lambda c:er.append(c.text) if c.type=='error' and 'ERR_' not in c.text and '404' not in c.text else 0)
        await A.add_init_script("if(!sessionStorage.getItem('__ld')){sessionStorage.setItem('__ld','1');localStorage.setItem('lumina-online-v2',"+json.dumps(slots(L))+");localStorage.setItem('lumina-lang','"+lang+"')}window.__drawBg=0")
        await A.goto('http://localhost:8765/dbg.html');await A.wait_for_timeout(900);return ctx,A
    E=lambda A,x:A.evaluate("x=>__g[x]",'('+x+')')
    async def hit(A,q,t):
        r=await A.evaluate(HIT,q);chk(r and r[4] and r[0]>=0 and r[1]>=0 and r[2]<=r[5] and r[3]<=r[6],t+' '+q+' visible and tappable %s'%r)
    for w,h in((360,560),(360,648),(390,844),(1100,700),(740,360)):
        t='%dx%d'%(w,h);c,A=await new(T,w,h)
        for q in('#sxGo','#sxNewsAll','#sxLang','#sxFs','#sxSnd'):await hit(A,q,t)
        await A.click('#sxGo');await A.wait_for_timeout(400)
        for q in('#bPlay','#bEnter','#sxMore','[data-snv="1"]','[data-sx=ttl]','#slots .on'):await hit(A,q,t)
        await A.click('#sxMore');await A.wait_for_timeout(150);await hit(A,'#bDel',t)
        await A.click('#sxMore');await A.click('#bEnter');await A.wait_for_timeout(700)
        for q in('#lbMain [data-lbj=main]','[data-sx=lnew]','[data-sx=lcode]','[data-sx=lback]','[data-sx=lfr]'):await hit(A,q,t)
        await A.click('[data-sx=lback]');await A.evaluate("()=>document.querySelector('#slots [data-new]').click()");await A.wait_for_timeout(300)
        for q in('#nm','#bGo','[data-ntb=es]','[data-hs="4"]','[data-h="7"]','[data-sx=back]'):await hit(A,q,t)
        chk(await A.evaluate("()=>document.documentElement.scrollWidth<=innerWidth"),t+' no sideways scroll');await c.close()
    # behaviour
    c,A=await new(T,net=1);await A.click('#sxNewsAll');await A.wait_for_timeout(300);chk(await E(A,"!$('#sxTitle').hidden&&!!document.querySelector('#newsAll')"),'the news line opens the news, not the game');await A.evaluate("()=>document.getElementById('newsAll').remove()")
    await A.click('#sxLang');await A.wait_for_timeout(1200);chk('Tap' in await A.inner_text('#sxGo') and await A.inner_text('#sxLang')=='ไทย','English title');await A.click('#sxLang');await A.wait_for_timeout(1200);chk(await A.inner_text('#sxLang')=='EN','back to Thai')
    m0=await E(A,"!!AU.mute");await A.click('#sxSnd');chk(await E(A,"!!AU.mute")!=m0 and not await E(A,"$('#sxTitle').hidden"),'sound button toggles, stays on the title')
    await A.click('#sxGo');await A.wait_for_timeout(500);n=lambda:A.inner_text('#sxPl .n')
    chk(await n()=='เรด','plate shows the chosen character');await A.click('[data-snv="1"]');chk(await n()=='มะลิ','arrow: next');await A.click('[data-snv="-1"]');await A.click('[data-snv="-1"]');chk(await n()=='น้องฟ้า','arrow wraps around')
    await A.mouse.move(120,250);await A.mouse.down();await A.mouse.move(250,255,steps=4);await A.mouse.up();chk(await n()=='มะลิ','swipe right: previous')
    await A.click('#slots [data-slot="0"]');chk(await n()=='เรด','a portrait selects');chk(await A.locator('#slots .xav').count()==12,'12 slots')
    await A.click('#sxMore');await A.click('#bDel');chk(await E(A,"valid(slots[0])&&$('.sxLinks').classList.contains('open')"),'delete asks once more, menu stays');await A.mouse.click(60,200);chk(await E(A,"!$('.sxLinks').classList.contains('open')&&!delArm&&valid(slots[0])"),'a tap outside closes the menu and cancels')
    await A.click('#sxMore');await A.click('#bDel');await A.click('#bDel');await A.wait_for_timeout(300);chk(await E(A,"!valid(slots[0])&&slots.filter(valid).length===2"),'second tap deletes');chk(await E(A,"!!$('#bNewC')&&$('#sxPl').textContent.length>3"),'empty slot offers to create')
    await A.screenshot(path='/tmp/t349_empty.png');await A.click('#bNewC');await A.wait_for_timeout(300);chk(await E(A,"!$('#sxNew').hidden&&selSlot===0"),'create in that slot')
    await A.click('[data-ntb=es]');await A.click('[data-es="2"]');await A.click('[data-ntb=hs]');await A.click('[data-hs="3"]');await A.click('[data-h="4"]');chk(await E(A,"hsel===13&&hr===4"),'hair, eyes, colour chosen')
    await A.focus('#nm');await A.set_viewport_size({'width':360,'height':330});await A.wait_for_timeout(500);r=await A.evaluate(HIT,'#nm');chk(r[1]>=0 and r[3]<=330 and r[4],'name box stays above the keyboard %s'%r);await A.screenshot(path='/tmp/t349_kb.png');await A.evaluate("()=>document.activeElement.blur()");await A.set_viewport_size({'width':360,'height':648});await A.wait_for_timeout(500);await hit(A,'#bGo','after keyboard')
    await A.click('[data-sx=back]');await A.click('[data-sx=ttl]');chk(await E(A,"!$('#sxTitle').hidden"),'back to the title');await A.click('#sxGo');await A.click('#slots [data-slot="1"]')
    # lobby with another player
    B=(await new([('สมชาย','rk',70)],ctx=c))[1]
    await B.evaluate("()=>{localStorage.setItem('x','1')}")
    await B.evaluate("x=>{slots=JSON.parse(x)}",slots([('สมชาย','rk',70)])) if False else None
    await E(A,"(sxShow('lobby'),0)");await B.click('#sxGo');await B.wait_for_timeout(300);await B.click('#bEnter');await B.click('[data-sx=lnew]');await B.wait_for_timeout(300);await B.screenshot(path='/tmp/t349_mk.png')
    await B.evaluate("()=>{const g=[...document.querySelectorAll('#lbModal button')].find(b=>b.dataset.sx==='lcreate'||/สร้าง/.test(b.textContent));g.click()}");await B.wait_for_timeout(2500)
    chk(await E(B,"!!me&&me.code!=='main'"),'B made a room');await A.wait_for_timeout(4500);k=await E(A,"$('#lbList').querySelectorAll('.lbRm').length");chk(k==1,'A sees it in the list (%s)'%k);await A.screenshot(path='/tmp/t349_lobby2.png')
    await A.click('#lbLast');chk(await E(A,"!$('#lbChat').hidden"),'chat opens');await A.fill('#lbMsg','สวัสดี');await A.click('[data-sx=lsend]');await A.wait_for_timeout(500);chk('สวัสดี' in await E(A,"$('#lbLog').textContent+$('#lbLast').textContent"),'message shows');await A.screenshot(path='/tmp/t349_chat.png');await A.evaluate("()=>document.querySelector('#lbChat [data-sx=lchat]').click()");chk(await E(A,"$('#lbChat').hidden"),'chat closes')
    if k:await A.click('#lbList .lbRm');await A.wait_for_timeout(2500);chk(await E(A,"!!me&&me.code!=='main'&&$('#start').hidden"),'A joins the room');await A.screenshot(path='/tmp/t349_in.png')
    await c.close()
    c,A=await new(T);await A.click('#sxGo');await A.click('#bPlay');await A.wait_for_timeout(2500);chk(await E(A,"!!me&&me.code==='main'&&me.n==='เรด'&&$('#start').hidden"),'Play now: straight into the common room')
    f=await A.evaluate("()=>new Promise(r=>{let n=0;const t=performance.now();const g=()=>{n++;performance.now()-t>1000?r(n):requestAnimationFrame(g)};g()})");print('frames/s in game',f)
    await A.reload();await A.wait_for_timeout(900);chk(await E(A,"!$('#sxTitle').hidden&&!me"),'title after a reload')
    chk(not er,'no errors %s'%er[:3]);await b.close();print(ok,'ok',bad,'bad')
asyncio.run(m())
