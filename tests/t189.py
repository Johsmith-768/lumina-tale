exec(open('/tmp/t80.py').read().split('\nasync def main')[0])
# tower NPC end-to-end: requirements per level, tabs, 5-floor tower run + chest + cooldown, endless tower start/floors/death, mode memory
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':844});await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page2(ctx,errs,'A',sv('Alice','gx',20,'roomTW9',[],1000,jlv=50))
    await A.wait_for_timeout(1500)
    OPEN="()=>{const me=__g.me,n=__g.NPC.find(n=>n.k==='tower');me.x=n.x;me.y=n.y+40;me.tx=me.x;me.ty=me.y;__g.openNpc(n)}"
    DLG="()=>{const d=document.querySelector('#dB');return d?d.innerText:''}"
    async def st():return await A.evaluate("()=>({tabs:document.querySelectorAll('[data-twm]').length,go:(()=>{const b=document.querySelector('[data-twgo]');return b?!b.disabled:null})(),et:[...document.querySelectorAll('[data-etgo]')].map(e=>[+e.dataset.etgo,!e.disabled])})")
    R={}
    # Lv20
    await A.evaluate(OPEN);await A.wait_for_timeout(200);s=await st();R['lv20']=s;print('Lv20',s);assert s['tabs']==0 and s['go']==False
    t=await A.evaluate(DLG);assert '20' in t
    await A.evaluate("()=>document.querySelector('[data-twgo]').click()");await A.wait_for_timeout(1500);m=await A.evaluate("()=>__g.me.map");print('Lv20 click go ->',m);assert m=='field'
    # Lv50
    await A.evaluate("()=>{__g.me.lv=50}");await A.evaluate(OPEN);await A.wait_for_timeout(200);s=await st();print('Lv50',s);assert s['tabs']==0 and s['go']==True
    await A.evaluate("()=>document.querySelector('[data-twgo]').click()");await A.wait_for_timeout(2500);m=await A.evaluate("()=>__g.me.map");print('Lv50 enter ->',m);assert m=='tower'
    await A.evaluate("()=>{__g.me.god=1;__g.me.gm=1}")
    hud=[]
    for k in range(80):
        r=await A.evaluate("()=>{for(const m of [...__g.mobs.values()])hostHit(m.id,9e7,'zz');return [document.querySelector('#bossI').innerText,__g.mobs.size,__g.me.twT||0]}")
        if not hud or hud[-1]!=r[0]:hud.append(r[0])
        if r[2]:break
        await A.wait_for_timeout(1000)
    print('tower HUD seq',hud);tw=await A.evaluate("()=>[__g.me.twT>Date.now(),__g.invCount('gbox')]");print('chest',tw);assert tw[0] and tw[1]>=1
    await A.evaluate("()=>__g.warp('field',1600,1800)");await A.wait_for_timeout(2500)
    await A.evaluate(OPEN);await A.wait_for_timeout(200);t=await A.evaluate(DLG);print('cooldown text ok', 'นาที' in t or 'min' in t);assert 'นาที' in t or 'min' in t
    # Lv95: tabs + endless
    await A.evaluate("()=>{__g.me.lv=95;__g.closeDlg()}");await A.evaluate(OPEN);await A.wait_for_timeout(200);s=await st();print('Lv95',s);assert s['tabs']==2
    await A.evaluate("()=>document.querySelector('[data-twm=e]').click()");await A.wait_for_timeout(200);s=await st();print('endless tab',s);assert s['et'] and all(x[1] for x in s['et'])
    await A.evaluate("()=>document.querySelector('[data-twm=t]').click()");await A.wait_for_timeout(200);s=await st();assert s['go']==True
    await A.evaluate("()=>document.querySelector('[data-twm=e]').click()");await A.evaluate("()=>__g.closeDlg()")
    await A.evaluate(OPEN);await A.wait_for_timeout(200);s=await st();print('mode remembered',bool(s['et']));assert s['et']
    await A.evaluate("()=>document.querySelector('[data-etgo=\"1\"]').click()");await A.wait_for_timeout(2500);m=await A.evaluate("()=>__g.me.map");print('-> ',m);assert m=='etower'
    await A.evaluate("()=>{__g.me.god=1}")
    seen=[]
    for k in range(70):
        r=await A.evaluate("()=>{for(const m of [...__g.mobs.values()])hostHit(m.id,9e7,'zz');return [document.querySelector('#bossI').innerText,(__g.me.cn||{}).etb|0]}")
        if not seen or seen[-1]!=r[0]:seen.append(r[0])
        if r[1]>=3:break
        await A.wait_for_timeout(1000)
    print('endless HUD',seen[-4:]);rec=await A.evaluate("()=>(__g.me.cn||{}).etb|0");print('record',rec);assert rec>=3
    # die inside -> run over for me, respawn outside
    await A.evaluate("()=>{__g.me.god=0;__g.me.gm=0;__g.me.hp=0;__g.me.dead=true}");await A.wait_for_timeout(1500)
    print('dead dlg/hud',await A.evaluate("()=>[__g.me.map,__g.me.dead,document.querySelector('#bossI').innerText]"))
    await A.screenshot(path='/tmp/vx/t189.png')
    print('errs',errs);assert not errs
    await b.close();print('PASS t189')
asyncio.run(main())
