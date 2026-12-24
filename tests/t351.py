# v0.9.990 delete account: guest, Google (fresh login, wrong account, failures), local only, second tab, owner blocked, sizes, English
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
SL=json.dumps({'sel':0,'slots':[D('rk',120,'เรด'),D('wz',62,'มะลิ')]+[None]*10})
F='http://localhost:8765/fbt.html';G='http://localhost:8765/dbg.html'
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();er=[]
    async def ctx(lang='th',w=360,h=648,extra=''):
        c=await b.new_context(viewport={'width':w,'height':h},locale='th-TH');await c.add_init_script("if(!localStorage.getItem('__seed')){localStorage.setItem('__seed','1');localStorage.setItem('lumina-online-v2',"+json.dumps(SL)+");localStorage.setItem('lumina-lang','"+lang+"');localStorage.setItem('lumina-storage',JSON.stringify({inv:[],z:777,ts:5}));localStorage.setItem('lumina-snap','[]')};window.__fakeUid='uDel';"+extra);return c
    async def page(c,url,gate=None):
        A=await c.new_page();A.on('pageerror',lambda e:er.append(str(e)));await A.goto(url);await A.wait_for_timeout(900)
        if gate:await A.click(gate);await A.wait_for_timeout(1200)
        return A
    E=lambda A,x:A.evaluate("x=>__g[x]",'('+x+')')
    keys=lambda A:A.evaluate("()=>Object.keys(localStorage).filter(k=>k.startsWith('lumina-')).sort()")
    tree=lambda A:A.evaluate("()=>{const t=__fakefbLoad();return[Object.keys(((t.data||{}).users||{}).uDel||{}),Object.keys(((t.data||{}).users||{}).uOther||{})]}")
    async def openD(A):
        if not await A.evaluate("()=>document.getElementById('sxTitle').hidden"):await A.click('#sxGo');await A.wait_for_timeout(300)
        await A.click('#sxMore');await A.click('#bDelAcc');await A.wait_for_timeout(200)
    SEED="()=>{for(const k of ['s0','s1','stor','dead'])__fakefbWrite('data/users/uDel/'+k,{v:JSON.stringify(k[0]==='s'&&k!=='stor'?JSON.parse(localStorage.getItem('lumina-online-v2')).slots[+k[1]]:{l:[],inv:[],z:1,ts:1}),t:1});__fakefbWrite('data/users/uOther/s0',{v:'{}',t:1})}"
    # guest
    c=await ctx();A=await page(c,F,'#fbA');await A.evaluate(SEED);await openD(A);t=await A.inner_text('#delUI');chk('ตัวละคร 2 ตัว' in t and 'เรด' in t and 'Guest' in t and 'คลาวด์' in t,'the list names what goes');await A.screenshot(path='/tmp/t351_ask.png')
    chk(await A.is_disabled('[data-da=go]'),'button locked');await A.fill('#daIn','ลบ');chk(await A.is_disabled('[data-da=go]'),'half a word: still locked');await A.click('.bb [data-da=x]');chk(await A.locator('#delUI').count()==0 and len(await keys(A))>2 and len((await tree(A))[0])==4,'keep: nothing changes')
    # a second tab of the same browser is in the game
    B=await c.new_page();await B.goto(F);await B.wait_for_timeout(900);await B.click('#fbA');await B.wait_for_timeout(800);await B.evaluate("()=>{window.__nokick=0}");await B.click('#sxGo');await B.click('#bPlay');await B.wait_for_timeout(1500);chk(await E(B,'!!me'),'second tab plays');await A.wait_for_timeout(300)
    await openD(A);await A.fill('#daIn',' ลบบัญชี ');await A.click('[data-da=go]');await A.wait_for_selector('#daEnd',timeout=8000);await A.screenshot(path='/tmp/t351_done.png')
    r=await tree(A);chk(r[0]==[] and r[1]==['s0'],'cloud: all of mine gone, others untouched %s'%r);chk(await keys(A)==['lumina-lang'],'browser: only the language stays %s'%await keys(A));chk(await A.evaluate("()=>__fakeAuth.join()+(!!firebase.auth().currentUser)")=='deletefalse','sign-in deleted');chk(await A.evaluate("()=>{const g=document.getElementById('fbGate');return !g||g.hidden}"),'sign-in gate does not cover the message')
    chk(await E(B,'KICKED'),'second tab stopped saving');await B.evaluate("()=>{__g['(save(true),storSave(),0)']}");await B.close();r=await tree(A);chk(r[0]==[] and await keys(A) in(['lumina-lang'],['lumina-lang','lumina-sess']),'second tab brings nothing back %s %s'%(r,await keys(A)))
    await A.click('#daEnd');await A.wait_for_timeout(1500);chk(await A.is_visible('#fbA'),'back to the sign-in gate');await A.click('#fbA');await A.wait_for_timeout(1000);await A.click('#sxGo');await A.wait_for_timeout(500);chk(await E(A,"!slots.some(valid)&&!$('#sxNew').hidden&&STOR.z===0"),'a fresh start: create a character');await c.close()
    # Google, signed in long ago
    c=await ctx(extra="window.__fakeOld=1;");A=await page(c,F,'#fbG');await A.evaluate(SEED);await openD(A);chk('Google' in await A.inner_text('#delUI'),'says the Google account itself stays')
    for code,w in(('auth/popup-closed-by-user','Google อีกครั้ง'),('auth/user-mismatch','ไม่ตรง'),('auth/network-request-failed','ยืนยันตัวไม่สำเร็จ')):
        await A.evaluate("c=>{__fakeReErr=c}",code);await A.fill('#daIn','ลบบัญชี');await A.click('[data-da=go]');await A.wait_for_timeout(700);chk(w in await A.inner_text('#daMsg') and len((await tree(A))[0])==4 and len(await keys(A))>2 and not await E(A,'KICKED'),'login not confirmed (%s): nothing deleted'%code)
    # cloud fails half way
    await A.evaluate("()=>{const f=firebase.database();window.__or=f.ref;f.ref=p=>{const r=__or(p);if(/uDel\\/s1$/.test(p))r.remove=async()=>{throw{code:'PERMISSION_DENIED'}};return r}}")
    await A.click('[data-da=go]');await A.wait_for_timeout(1500);chk('ไม่ครบ' in await A.inner_text('#daMsg') and len(await keys(A))>2 and 'delete' not in await A.evaluate("()=>__fakeAuth.join()"),'cloud error: told, browser copy and sign-in kept');await A.screenshot(path='/tmp/t351_err.png')
    await A.evaluate("()=>{firebase.database().ref=__or;__fakeDelErr='auth/network-request-failed'}");await A.click('[data-da=go]');await A.wait_for_timeout(1500);chk('ปิดบัญชีเข้าเกมไม่สำเร็จ' in await A.inner_text('#daMsg') and (await tree(A))[0]==[],'sign-in error: told');await A.click('[data-da=go]');await A.wait_for_selector('#daEnd',timeout=8000);chk(await A.evaluate("()=>__fakeAuth.slice(-2).join()")=='reauth,delete','second try works, after a fresh login');await c.close()
    # no cloud (one file, or no permission)
    c=await ctx();A=await page(c,G);await openD(A);chk('คลาวด์' not in await A.inner_text('#delUI'),'local only: no word of a cloud');await A.fill('#daIn','ลบบัญชี');await A.click('[data-da=go]');await A.wait_for_selector('#daEnd',timeout=20000);await A.click('#daEnd');await A.wait_for_timeout(1500);chk(await keys(A) in(['lumina-lang'],) or not await E(A,'slots.some(valid)'),'local only: gone after reload');await c.close()
    # Claude version db + owner
    FK="(()=>{const S=window.__S={s0:{},stor:{}};const d=p=>({get:async()=>({exists:false,data:()=>null}),set:async()=>{},delete:async()=>{delete S[p.split('/').pop()]},onSnapshot:()=>()=>{}});const db={doc:d,collection:()=>({get:async()=>({docs:Object.keys(S).map(id=>({id,data:()=>null}))})})};window.claude={use:async n=>n==='db'?db:n==='user'?{id:async()=>'u_1',isOwner:async()=>!!window.__own,can:async()=>true}:null}})();"
    c=await ctx(extra=FK);A=await page(c,G);await openD(A);await A.fill('#daIn','ลบบัญชี');await A.click('[data-da=go]');await A.wait_for_selector('#daEnd',timeout=20000);chk(await A.evaluate("()=>Object.keys(__S).length")==0,'Claude cloud emptied');await c.close()
    c=await ctx(extra=FK+'window.__own=1;');A=await page(c,G);await openD(A);chk('เจ้าของเกม' in await A.inner_text('#delUI') and await A.locator('[data-da=go]').count()==0,'the owner is protected');await c.close()
    for w,h in((360,560),(390,844),(1100,700),(740,360)):
        c=await ctx(w=w,h=h);A=await page(c,G);await openD(A);await A.fill('#daIn','ลบบัญชี');await A.locator('[data-da=go]').scroll_into_view_if_needed();r=await A.evaluate("()=>{const q=document.querySelector('[data-da=go]'),r=q.getBoundingClientRect(),h=document.elementFromPoint(r.left+r.width/2,r.top+r.height/2);return[h===q,r.bottom<=innerHeight,q.scrollWidth<=q.clientWidth+1]}");chk(all(r),'%dx%d button reachable %s'%(w,h,r));await c.close()
    c=await ctx('en');A=await page(c,G);await openD(A);t=await A.inner_text('#delUI');chk('DELETE' in t and 'Delete forever' in t,'English');await A.fill('#daIn','delete');chk(await A.is_enabled('[data-da=go]'),'any letter case');await A.screenshot(path='/tmp/t351_en.png');await c.close()
    chk(not er,'no page errors %s'%er[:3]);await b.close();print('%d/%d'%(ok,ok+bad))
asyncio.run(m())
