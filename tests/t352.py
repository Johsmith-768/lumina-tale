# v0.9.991 backup / help / news windows: tabs, copy, file, restore by code and by restore point, overwrite needs two taps, new player lands on restore, sizes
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
D=lambda c,l,n:[x for x in json.loads(sv(n,c,l,'main',[],50000))['slots'] if x][0]
def S(L):return json.dumps({'sel':0,'slots':L+[None]*(12-len(L))})
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();er=[]
    async def new(L,w=360,h=648):
        c=await b.new_context(viewport={'width':w,'height':h},locale='th-TH',accept_downloads=True);await c.add_init_script("if(!localStorage.getItem('__s')){localStorage.setItem('__s','1');localStorage.setItem('lumina-lang','th');localStorage.setItem('lumina-online-v2',"+json.dumps(S(L))+")}")
        A=await c.new_page();A.on('pageerror',lambda e:er.append(str(e)));await A.goto('http://localhost:8765/dbg.html');await A.wait_for_timeout(900);await A.click('#sxGo');await A.wait_for_timeout(300);return c,A
    E=lambda A,x:A.evaluate("x=>__g[x]",'('+x+')')
    async def openB(A):await A.click('#sxMore');await A.click('#selBox [data-sx=bak]');await A.wait_for_timeout(200)
    c,A=await new([D('rk',120,'เรด'),D('wz',62,'มะลิ')]);await openB(A);chk('เรด' in await A.inner_text('.who') and 'ยังไม่เคย' in await A.inner_text('.who'),'shows who is backed up');chk(await A.evaluate("()=>{const c=document.querySelector('.who canvas'),d=c.getContext('2d').getImageData(0,0,c.width,c.height).data;let n=0;for(let i=3;i<d.length;i+=4)if(d[i]>200)n++;return n/(d.length/4)}")>.25,'portrait drawn')
    await A.click('[data-bk=copy]');await A.wait_for_timeout(200);chk('คัดลอก' in await A.inner_text('#bkMsg1'),'copy says so')
    async with A.expect_download() as dl:await A.click('[data-bk=file]')
    f=await (await dl.value).path();code=open(f).read();chk(code.startswith('LFO1.'),'file holds the code')
    await A.click('#bakUI [data-bk=x]');await openB(A);chk('เมื่อสักครู่' in await A.inner_text('.who'),'last backup time')
    await A.click('#bakUI [data-t=in]');chk(await A.is_visible('#bkIn') and not await A.is_visible('[data-bk=copy]'),'restore tab');await A.set_input_files('#bkF',f);await A.wait_for_timeout(200);chk(await A.input_value('#bkIn')==code,'file fills the box');await A.click('[data-bk=load]');chk('ยังอยู่' in await A.inner_text('#bkMsg2'),'a character still here cannot be doubled')
    await E(A,"(slots[0]=null,writeLocal(),renderSlots(),0)");await A.click('[data-bk=load]');await A.wait_for_timeout(300);chk(await E(A,"slots.some(s=>s&&s.n==='เรด'&&s.lv===120)&&!document.getElementById('bakUI')"),'restored by code')
    await E(A,"(snapTake(slots[selSlot],true),slots[selSlot]=null,writeLocal(),renderSlots(),bakUI(false),0)");await A.click('#bakUI [data-t=in]');await A.click('[data-bk=snap]');await A.wait_for_timeout(300);chk(await E(A,"slots.some(s=>s&&s.n==='เรด')"),'restored by a restore point');await c.close()
    c,A=await new([D('rk',100-i,'ตัว%d'%i) for i in range(12)]);await openB(A);await A.click('#bakUI [data-t=in]');await A.fill('#bkIn',code);await A.click('[data-bk=load]');chk('เขียนทับ' in await A.inner_text('[data-bk=load]') and not await E(A,"slots.some(s=>s.n==='เรด')"),'full: asks before overwriting');await A.click('[data-bk=load]');await A.wait_for_timeout(300);chk(await E(A,"slots.some(s=>s.n==='เรด')"),'second tap does it');await c.close()
    c,A=await new([]);await A.click('#sxHave [data-sx=bak], #sxHave[data-sx=bak]');await A.wait_for_timeout(200);chk(await A.is_visible('#bkIn'),'new player: restore tab first');await A.fill('#bkIn',code);await A.click('[data-bk=load]');await A.wait_for_timeout(400);chk(await E(A,"!$('#sxSel').hidden&&valid(slots[selSlot])"),'lands on the character screen');await c.close()
    for w,h in((360,560),(390,844),(740,360),(1100,700)):
        c,A=await new([D('rk',120,'เรด')],w,h);await openB(A)
        for q in('[data-bk=copy]','#bakUI [data-bk=x]','#bakUI [data-t=in]'):
            await A.locator(q).scroll_into_view_if_needed();chk(await A.evaluate("q=>{const e=document.querySelector(q),r=e.getBoundingClientRect(),t=document.elementFromPoint(r.left+r.width/2,r.top+r.height/2);return e===t||e.contains(t)}",q),'%dx%d %s'%(w,h,q))
        chk(await A.evaluate("()=>{const d=document.querySelector('#bakUI>div');return d.scrollWidth<=d.clientWidth}"),'no sideways scroll');await A.click('#bakUI [data-bk=x]');await A.click('#sxMore');await A.click('[data-sx=help]');await A.click('[data-sx=helpx]');chk(await A.evaluate("()=>document.getElementById('sxHelp').hidden"),'help opens and closes');await A.click('[data-sx=ttl]');await A.click('#sxNewsAll');await A.wait_for_timeout(200);chk(await A.evaluate("()=>document.querySelectorAll('#newsAll li').length===__g.NEWS.length&&document.querySelectorAll('#newsAll li.new').length===1"),'news list complete');await A.click('#newsAll header button');chk(await A.locator('#newsAll').count()==0,'news closes');await c.close()
    c,A=await new([D('rk',120,'เรด')]);await A.click('#bPlay');await A.wait_for_timeout(1500);await E(A,'(bakUI(true),0)');await A.click('#bakUI [data-t=in]');chk('ออกจากห้องก่อน' in await A.inner_text('#bakUI section:not([hidden])') and await A.locator('#bkIn').count()==0,'in the game: backup only');await c.close()
    chk(not er,'no page errors %s'%er[:3]);await b.close();print('%d/%d'%(ok,ok+bad))
asyncio.run(m())
