exec(open('/tmp/t80.py').read().split('\nasync def main')[0])
# Firebase bridge (online build) with a fake Firebase: sign-in gate, two players see each other, saves go to db, owner tools gated by config/owner
U2='http://localhost:8765/fbt.html'
async def pg(ctx,errs,tag,data,slot=0,uid='uX'):
    if slot:
        d=json.loads(data);d['slots']=[None]*3;d['slots'][slot]=json.loads(data)['slots'][0];d['sel']=slot;data=json.dumps(d)
    P=await ctx.new_page();P.on('pageerror',lambda e:errs.append(tag+' '+str(e)+' @@ '+(e.stack or '')[:200]))
    await P.add_init_script("window.__fakeUid="+json.dumps(uid)+";if(!sessionStorage.getItem('__ld')){sessionStorage.setItem('__ld','1');localStorage.setItem('lumina-online-v2',"+json.dumps(data)+")}")
    await P.goto(U2);await P.wait_for_timeout(500)
    g=await P.evaluate("()=>{const e=document.getElementById('fbGate');return !!e&&!e.hidden}");assert g,'gate not shown'
    await P.click('#fbA');await P.wait_for_timeout(800)
    await P.click('#sxTitle');await P.click('#bEnter');await P.click('[data-sx=lcode]');await P.fill('#lbCode','roomFB');await P.click('[data-sx=lcodego]');await P.wait_for_timeout(1500)
    return P
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':844})
    A=await pg(ctx,errs,'A',sv('Alice','rk',100,'roomFB',[],1000,jlv=50),uid='uAlice')
    B=await pg(ctx,errs,'B',sv('Bob','ab',90,'roomFB',[],1000,jlv=50),slot=1,uid='uBob')
    await A.wait_for_timeout(2500)
    oa=await A.evaluate("()=>[...__g.others.values()].map(o=>o.p.n)");ob=await B.evaluate("()=>[...__g.others.values()].map(o=>o.p.n)")
    print('A sees',oa,'B sees',ob);assert 'Bob' in oa and 'Alice' in ob
    # movement syncs
    await B.evaluate("()=>{const m=__g.me;m.tx=m.x+200;m.ty=m.y}");await A.wait_for_timeout(2000)
    xb=await B.evaluate("()=>__g.me.x|0");xa=await A.evaluate("()=>{const o=[...__g.others.values()][0];return +o.p.x|0}");print('B x',xb,'A sees',xa);assert abs(xb-xa)<40
    # chat bubble: B says something, A shows a bubble over Bob and a log line
    await B.evaluate("()=>chat('hello fb')");await A.wait_for_timeout(2500)
    bub=await A.evaluate("()=>{const o=[...__g.others.values()].find(o=>o.p.n==='Bob');return o&&o.bub}");print('A bubble over Bob:',bub);assert bub=='hello fb'
    # same peer id in lobby and map room
    ids=await A.evaluate("()=>{const r=window.__fakefbLoad().rooms;return Object.entries(r).map(([k,v])=>[k,Object.keys(v)])}");print('rooms',ids)
    # save reaches the database under the player's uid
    await A.evaluate("()=>{__g.me.z=4242;__g.save(true)}");await A.wait_for_timeout(1500)
    t=await A.evaluate("()=>{const t=window.__fakefbLoad();const u=(t.data||{}).users||{};return Object.fromEntries(Object.entries(u).map(([k,v])=>[k,Object.keys(v)]))}");print('db users',t);assert 'uAlice' in t
    s=await A.evaluate("()=>{const d=window.__fakefbLoad().data.users.uAlice;const k=Object.keys(d).find(k=>k.startsWith('s'));return JSON.parse(d[k].v).z}");print('saved z',s);assert s==4242
    # owner gate: not owner until config/owner is set
    own=await A.evaluate("()=>__g.cloud.gm");print('A owner?',own);assert own==False
    # room presence stays small: count bytes of what Alice publishes
    sz=await A.evaluate("()=>{const r=window.__fakefbLoad().rooms;let n=0;for(const k in r)for(const p in r[k])n+=JSON.stringify(r[k][p]).length;return n}");print('room bytes total',sz)
    # leaving removes the peer
    await B.close(run_before_unload=True);await A.wait_for_timeout(2500)
    oa=await A.evaluate("()=>[...__g.others.values()].map(o=>o.p.n)");print('after B left A sees',oa);assert 'Bob' not in oa
    await A.evaluate("()=>window.__fakefbWrite('config/owner','uBoss')")
    C=await pg(ctx,errs,'C',sv('Boss','kn',99,'roomFB',[],1000,jlv=50),slot=2,uid='uBoss')
    oc=await C.evaluate("()=>__g.cloud.gm");print('C owner?',oc);assert oc==True
    # write rate: count presence writes from C over 3 s
    n=await C.evaluate("()=>new Promise(r=>{let n=0;const w=window.__fakefbWrite;window.__fakefbWrite=(p,v)=>{if(String(p).startsWith('rooms'))n++;return w(p,v)};setTimeout(()=>r(n),3000)})")
    print('room writes in 3s (keys)',n)
    print('errs',errs);assert not errs
    await b.close();print('PASS t195')
asyncio.run(main())
