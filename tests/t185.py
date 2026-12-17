exec(open('/tmp/t80.py').read().split('\nasync def main')[0])
# v0.8.25: owner tools via shared db doc gm/state — notice (now/scheduled), pin, bonus, gifts, mute/kick, invisible
async def pg(ctx,errs,tag,data,by,owner,slot=0):
    if slot:
        d=json.loads(data);d['slots']=[None]*3;d['slots'][slot]=json.loads(data)['slots'][0];d['sel']=slot;data=json.dumps(d)
    P=await ctx.new_page();P.on('pageerror',lambda e:errs.append(tag+' '+str(e)))
    await P.add_init_script(f"window.__fakeBy='{by}';window.__fakeOwner={1 if owner else 0};")
    await P.add_init_script(path='/tmp/fakedb.js')
    await P.add_init_script("if(!sessionStorage.getItem('__ld')){sessionStorage.setItem('__ld','1');localStorage.setItem('lumina-online-v2',"+json.dumps(data)+");localStorage.removeItem('lumina-storage');}")
    await P.goto(U);await P.wait_for_timeout(400);await P.click('#sxTitle');await P.click('#bEnter');await P.click('[data-sx=lcode]');await P.fill('#lbCode',[x for x in json.loads(data)['slots'] if x][0].get('code') or 'main');await P.click('[data-sx=lcodego]');await P.wait_for_timeout(800);return P
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':844});await ctx.add_init_script(path='/tmp/fake3.js');await ctx.add_init_script("try{localStorage.setItem('lumina-lang','th')}catch(e){}")
    A=await pg(ctx,errs,'A',sv('Owner','kn',99,'roomGM',[],1000,jlv=50),'uOwner',True)
    B=await pg(ctx,errs,'B',sv('Bob','ab',99,'roomGM',[],1000,jlv=50),'uBob',False,slot=1)
    await A.wait_for_timeout(2500)
    # open owner tools via menu action
    await A.evaluate("()=>{document.querySelector('[data-act=menu]').click();document.querySelector('[data-act=mod]').click()}");await A.wait_for_timeout(300)
    tabs=await A.evaluate("()=>[...document.querySelectorAll('[data-gmtab]')].map(e=>e.dataset.gmtab)");print('tabs',tabs);assert len(tabs)==5
    # 1 announce now + scheduled
    await A.fill('#gmTx','ทดสอบประกาศ บอสโลกมาแล้ว!');await A.evaluate("()=>document.querySelector('[data-gmsay]').click()");await A.wait_for_timeout(1500)
    ban=await B.evaluate("()=>{const e=document.getElementById('gmBan');return e?e.textContent:''}");print('B banner',ban);assert 'ทดสอบประกาศ' in ban
    await A.fill('#gmTx','ประกาศล่วงหน้า');await A.select_option('#gmAt','10');await A.evaluate("()=>document.querySelector('[data-gmsay]').click()");await A.wait_for_timeout(1500)
    ban2=await B.evaluate("()=>{const e=document.getElementById('gmBan');return e?e.textContent:''}");print('B banner after scheduled',ban2);assert 'ล่วงหน้า' not in ban2
    await A.screenshot(path='/tmp/vx/t185_say.png')
    # 2 pin
    await A.fill('#gmPn','เซิร์ฟเวอร์ปิดปรับปรุง 22:00');await A.evaluate("()=>document.querySelector('[data-gmpin=\"1\"]').click()");await A.wait_for_timeout(1200)
    chip=await B.evaluate("()=>document.getElementById('gmI').textContent");print('B chip',chip);assert 'ปรับปรุง' in chip
    # 3 bonus EXP x2
    await A.evaluate("()=>{document.querySelector('[data-gmtab=ev]').click()}");await A.wait_for_timeout(200);await A.select_option('#gmBe','2');await A.evaluate("()=>document.querySelector('[data-gmbon=\"1\"]').click()");await A.wait_for_timeout(1500)
    chip=await B.evaluate("()=>document.getElementById('gmI').textContent");print('B chip',chip);assert 'EXP ×2' in chip
    ex=await B.evaluate("()=>{const me=__g.me,e0=me.exp;gainExp(10,10);return me.exp-e0}");print('exp gained',ex);assert ex==20
    await A.screenshot(path='/tmp/vx/t185_ev.png')
    # 4 gifts: all + to Bob
    await A.evaluate("()=>document.querySelector('[data-gmtab=gift]').click()");await A.wait_for_timeout(200)
    await A.select_option('#gmGi','gbox');await A.fill('#gmGq','2');await A.fill('#gmGm','ของขวัญทดสอบ');await A.evaluate("()=>document.querySelector('[data-gmgift]').click()");await A.wait_for_timeout(300)
    await A.select_option('#gmGi','orange');await A.fill('#gmGq','7');await A.select_option('#gmGto','uBob');await A.evaluate("()=>document.querySelector('[data-gmgift]').click()");await A.wait_for_timeout(2000)
    await B.evaluate("()=>{__g.mailUI();const b=document.querySelector('#dB [data-mlall]');if(b)b.click()}");await B.wait_for_timeout(300)  # v0.9.2: gifts wait in the mailbox
    g=await B.evaluate("()=>[__g.invCount('gbox'),__g.invCount('orange'),__g.me.gc.length]");print('B gifts',g);assert g[0]>=2 and g[1]>=7 and g[2]==2
    await A.screenshot(path='/tmp/vx/t185_gift.png')
    # reload B: gifts must not be given twice
    await B.evaluate("()=>{__g.save(true)}");await B.wait_for_timeout(300)
    # 5 player list + mute
    await A.evaluate("()=>document.querySelector('[data-gmtab=pl]').click()");await A.wait_for_timeout(300)
    rows=await A.evaluate("()=>[...document.querySelectorAll('[data-gmsan]')].map(e=>e.dataset.gmsan+':'+e.dataset.k)");print('pl buttons',rows[:6]);assert any(r.startswith('uBob:mute') for r in rows)
    await A.screenshot(path='/tmp/vx/t185_pl.png')
    await A.evaluate("()=>document.querySelector('[data-gmsan=\"uBob\"][data-k=mute]').click()");await A.wait_for_timeout(1500)
    msg=await B.evaluate("()=>{const L0=document.querySelectorAll('#log *').length;chat('hello');const tx=document.body.innerText;return tx.includes('ปิดแชท')||tx.toLowerCase().includes('muted')}");print('B muted toast',msg);assert msg
    await A.evaluate("()=>{gmTab='pl';}");await A.evaluate("()=>document.querySelector('[data-gmsan=\"uBob\"][data-k=clear]')&&document.querySelector('[data-gmsan=\"uBob\"][data-k=clear]').click()");await A.wait_for_timeout(1000)
    # 6 invisible
    seen0=await B.evaluate("()=>__g.others.size");await A.evaluate("()=>{document.querySelector('[data-gmtab=ev]').click()}");await A.wait_for_timeout(200);await A.evaluate("()=>document.querySelector('[data-gmgi]').click()");await A.wait_for_timeout(2500)
    seen1=await B.evaluate("()=>__g.others.size");print('B sees others',seen0,'->',seen1);assert seen0>=1 and seen1==seen0-1
    await A.evaluate("()=>{document.querySelector('[data-gmtab=ev]')&&document.querySelector('[data-gmtab=ev]').click()}");await A.wait_for_timeout(200);await A.evaluate("()=>document.querySelector('[data-gmgi]').click()");await A.wait_for_timeout(2500)
    seen2=await B.evaluate("()=>__g.others.size");print('after visible',seen2);assert seen2==seen0
    # 7 kick Bob
    await A.evaluate("()=>document.querySelector('[data-gmtab=pl]').click()");await A.wait_for_timeout(300);await A.evaluate("()=>document.querySelector('[data-gmsan=\"uBob\"][data-k=kick]').click()");await A.wait_for_timeout(2000)
    k=await B.evaluate("()=>{const e=document.getElementById('kick');return e?e.innerText:''}");print('B kicked',k[:80]);assert 'เตะ' in k or 'kick' in k.lower()
    print('ERR',errs[:5]);assert not errs;await b.close()
asyncio.run(main())
