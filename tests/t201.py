exec(open('/tmp/t185.py').read().split('\nasync def main():')[0])
# v0.9.2 mailbox: owner gift -> mail (not auto-added), claim once, persists; system mail (Christmas welcome); GM char can't claim gifts; menu entry; weight guard
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':844});await ctx.add_init_script(path='/tmp/fake3.js')
    A=await pg(ctx,errs,'A',sv('Owner','kn',99,'roomML',[],1000,jlv=50),'uOwner',True)
    B=await pg(ctx,errs,'B',sv('Bob','ab',60,'roomML',[],1000,jlv=40),'uBob',False,slot=1)
    await A.wait_for_timeout(2500)
    await B.evaluate("()=>{const me=__g.me;me.cn=me.cn||{};me.cn.m915=1;me.ml=(me.ml||[]).filter(m=>m.id!=='exp0915'&&!/^xm/.test(m.id||'')&&!/คริสต์มาส|Christmas/.test(m.t||''))}")
    for P in (A,B): await P.evaluate("()=>{if(__g.xmOn)__g.xmOn('off')}")  # the Christmas season is on by date from mid-Dec; this test turns it on itself later
    await A.wait_for_timeout(1500)
    for P in (A,B): await P.evaluate("()=>{const me=__g.me;me.ml=(me.ml||[]).filter(m=>!/^xm/.test(m.id||'')&&!/คริสต์มาส|Christmas/.test(m.t||''))}")  # v0.9.17 adds a one-time EXP mail for Lv>20
    z0=await B.evaluate("()=>[__g.me.z,__g.me.inv.filter(x=>x.id==='orange').reduce((a,x)=>a+x.q,0)]")
    # owner sends a gift to everyone
    await A.evaluate("()=>{document.querySelector('[data-act=menu]').click();document.querySelector('[data-act=mod]').click()}");await A.wait_for_timeout(300)
    await A.evaluate("()=>document.querySelector('[data-gmtab=gift]').click()");await A.wait_for_timeout(300)
    await A.select_option('#gmGi','orange');await A.fill('#gmGq','7');await A.fill('#gmGz','1234');await A.fill('#gmGm','ทดสอบจดหมาย');await A.evaluate("()=>document.querySelector('[data-gmgift]').click()");await A.wait_for_timeout(3500)
    z1=await B.evaluate("()=>[__g.me.z,__g.me.inv.filter(x=>x.id==='orange').reduce((a,x)=>a+x.q,0)]");print('B before/after gift (not auto)',z0,z1);assert z1==z0
    chip=await B.evaluate("()=>{const e=document.getElementById('mlI');return e&&!e.hidden?e.textContent:''}");print('B chip',chip);assert int(chip or 0)>=1
    L=await B.evaluate("()=>__g.mailList().map(m=>[m.t,m.got,m.z,JSON.stringify(m.it)])");print('B mails',L);assert len(L)==1 and L[0][0]=='ทดสอบจดหมาย'
    # open from the chip, read, claim
    await B.evaluate("()=>document.getElementById('mlI').click()");await B.wait_for_timeout(300)
    await B.evaluate("()=>document.querySelector('#dB [data-mlo]').click()");await B.wait_for_timeout(200)
    await B.evaluate("()=>document.querySelector('#dB .pri[data-mlc]').click()");await B.wait_for_timeout(300)
    z2=await B.evaluate("()=>[__g.me.z,__g.me.inv.filter(x=>x.id==='orange').reduce((a,x)=>a+x.q,0)]");print('after claim',z2);assert z2==[z0[0]+1234,z0[1]+7]
    await B.evaluate("()=>{__g.mailUI();const b=document.querySelector('#dB [data-mlc]');if(b)b.click()}");await B.wait_for_timeout(300)
    z3=await B.evaluate("()=>[__g.me.z,__g.me.inv.filter(x=>x.id==='orange').reduce((a,x)=>a+x.q,0),!document.getElementById('mlI').hidden]");print('no double claim',z3);assert z3[:2]==z2 and not z3[2]
    # GM test character (owner) can't claim the gift
    await A.evaluate("()=>{__g.me.gm=1;__g.me.ml=(__g.me.ml||[]).filter(m=>m.id!=='exp0915')}")
    r=await A.evaluate("()=>{__g.mailUI();const b=document.querySelector('#dB [data-mlc]');if(b)b.click();return [__g.mailList().length,__g.mailList()[0]&&__g.mailList()[0].got]}");print('GM char',r);assert r==[1,0]
    # system mail: Christmas welcome + menu entry
    await B.evaluate("()=>__g.xmOn('on')");await B.wait_for_timeout(2600)
    L=await B.evaluate("()=>__g.mailList().filter(m=>!m.got).map(m=>m.t)");print('B unread',L);assert any(('คริสต์มาส' in x or 'Christmas' in x) for x in L)
    m=await B.evaluate("()=>{document.querySelector('[data-act=menu]').click();const e=document.querySelector('[data-act=mail]');return e?e.textContent:''}");print('menu',m);assert ('จดหมาย' in m or 'Mail' in m) and '1' in m
    await B.evaluate("()=>document.querySelector('[data-act=mail]').click()");await B.wait_for_timeout(300)
    s0=await B.evaluate("()=>__g.me.inv.filter(x=>x.id==='xsock').reduce((a,x)=>a+x.q,0)")
    await B.evaluate("()=>document.querySelector('#dB [data-mlc]').click()");await B.wait_for_timeout(300)
    s1=await B.evaluate("()=>[__g.me.inv.filter(x=>x.id==='xsock').reduce((a,x)=>a+x.q,0),__g.ser().ml.length,__g.ser().ml[0].got]");print('socks',s0,s1);assert s1==[s0+20,1,1]
    # same mail is not added twice
    await B.evaluate("()=>__g.xmOn('on')");await B.wait_for_timeout(2300);n=await B.evaluate("()=>__g.ser().ml.length");assert n==1
    # weight guard
    r=await B.evaluate("()=>{__g.mailAdd({id:'heavy',t:'หนัก',it:[['orange',99999]]});__g.mailUI();const id=__g.mailList().find(m=>m.mid==='heavy').id;document.querySelector(`#dB [data-mlc=\"${id}\"]`).click();return __g.mailList().find(m=>m.mid==='heavy').got}");print('heavy got',r);assert r==0
    print('errs',errs);assert not errs;print('PASS t201')
    await b.close()
asyncio.run(main())
