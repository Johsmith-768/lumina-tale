# v0.9.9921: one account = one character (reload with a leftover entry, two copies of a friend), statue behind the player, safe zone sign
s=open('/tmp/t361.py').read();head=s[s.index('import asyncio'):s.index("    A=await pl('uA'")]
exec(head+'''
    A=await pl('uA','เรด','rk',120,[]);await A.wait_for_timeout(1500);k=await A.evaluate("()=>{const r=__fakefbLoad().rooms,o={};for(const a in r)for(const b in r[a])o[a+'/'+b]=r[a][b];return o}");put="o=>{for(const k in o)__fakefbWrite('rooms/'+k,o[k])}"
    await A.reload();await A.wait_for_timeout(300);await A.evaluate(put,k);await A.wait_for_timeout(500);await go(A);await A.wait_for_timeout(2500)
    chk(len(k)>=3 and await A.evaluate("k=>Object.keys(k).every(x=>{const[a,b]=x.split('/');return !!__fakefbLoad().rooms[a][b]})",k),'the old entries are still at the server');chk(await E(A,'others.size===0&&lobOthers.size===0')and await E(A,'isHost()'),'no second me, I lead the monsters at once');chk('ปาร์ตี้ 1' in await A.inner_text('#pchip') and await E(A,'gBonus()')==1,'party of one, no guild bonus');chk(await E(A,'KICKED')in(False,None,0) ,'not thrown out')
    # a friend who reloaded: the newer copy is shown
    B=await pl('uB','บีม','pr',60,[]);await B.wait_for_timeout(1500);j0=await E(B,'me.jt');kb=await B.evaluate("()=>{const r=__fakefbLoad().rooms,o={};for(const a in r)for(const b in r[a])if(r[a][b].by==='uB')o[a+'/'+b]=r[a][b];return o}");await B.reload();await B.wait_for_timeout(300);await B.evaluate(put,kb);await go(B);await B.wait_for_timeout(2500);j1=await E(B,'me.jt')
    chk(await till(lambda:E(A,"[...others.values()].filter(o=>o.by==='uB').length===1&&[...others.values()][0].p.jt===%d"%j1)),'one friend, the newest entry');chk(await E(A,'lobOthers.size')==1 and j1>j0,'party of two');chk(await E(B,"[...others.values()].filter(o=>o.by==='uA').length")==1,'he sees me once')
    # leaving takes the entry away
    n0=await A.evaluate("()=>Object.values(__fakefbLoad().rooms).flatMap(r=>Object.values(r)).filter(p=>p.by==='uB').length");await B.evaluate("()=>window.dispatchEvent(new PageTransitionEvent('pagehide'))");await A.wait_for_timeout(100);n1=await A.evaluate("()=>Object.values(__fakefbLoad().rooms).flatMap(r=>Object.values(r)).filter(p=>p.by==='uB').length");chk(n1<n0,'closing the page removes the live entries %s %s'%(n0,n1));await B.close()
    # statue + sign
    await A.evaluate("()=>{for(const s of['#toast','#log','#ncTb'])for(const e of document.querySelectorAll(s))e.style.visibility='hidden'}");await E(A,"(GFX=2,me.x=me.tx=SQS.x-25,me.y=me.ty=SQS.y-46,0)");await A.wait_for_timeout(1800);chk(await E(A,'LSF')==0,'statue is in the background');await A.screenshot(path='/tmp/t364_a.png');chk('เขตปลอดภัย' in await A.inner_text('#net'),'safe zone on the map name')
    await E(A,"(me.x=me.tx=SQS.x-25,me.y=me.ty=SQS.y+70,0)");await A.wait_for_timeout(1500);chk(await E(A,'LSF')==1,'statue is back in front');await A.screenshot(path='/tmp/t364_b.png');await E(A,"(me.x=me.tx=1600,me.y=me.ty=TOWN.y-TOWN.r+60,0)");await A.wait_for_timeout(1500);await A.screenshot(path='/tmp/t364_c.png');await E(A,"(me.x=me.tx=1600,me.y=me.ty=TOWN.y-TOWN.r-150,0)");await A.wait_for_timeout(1500);chk('เขตปลอดภัย' not in await A.inner_text('#net'),'gone outside the town')
    chk(not er,'no page errors %s'%er[:3]);print('%d/%d'%(ok,n));await b.close()
asyncio.run(m())
''')
