# v0.9.979 Firebase bridge: after a lost connection the whole entry is written again (with 'by'), so players see each other again and the rules accept it
exec(open('/tmp/t195.py').read().split('\nasync def main')[0])
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ctx=await b.new_context(viewport={'width':390,'height':844})
    A=await pg(ctx,errs,'A',sv('Alice','rk',100,'roomFB',[],1000,jlv=50),uid='uAlice');B=await pg(ctx,errs,'B',sv('Bob','ab',90,'roomFB',[],1000,jlv=50),slot=1,uid="uBob");await A.wait_for_timeout(5000)
    see="()=>[...__g.others.values()].map(o=>[o.p.n,o.by,o.p.x|0])"
    s0=await A.evaluate(see);print('before',s0);assert s0 and s0[0][0]=='Bob'
    await B.evaluate("()=>__fakefbNet(false)");await A.wait_for_timeout(1500);s1=await A.evaluate(see);print('line lost',s1);assert s1==[]
    await B.evaluate("()=>{const m=__g.me;m.tx=m.x+120;m.ty=m.y}");await A.wait_for_timeout(1500);assert await A.evaluate(see)==[],'wrote while offline'
    await B.evaluate("()=>__fakefbNet(true)");await A.wait_for_timeout(2500);s2=await A.evaluate(see);x=await B.evaluate("()=>__g.me.x|0");print('back',s2,x);assert s2 and s2[0][0]=='Bob' and s2[0][1]=='uBob' and abs(s2[0][2]-x)<40
    r=await A.evaluate("()=>{const r=window.__fakefbLoad().rooms;return Object.values(r).every(v=>Object.values(v).every(e=>e.by))}");assert r
    # an update that comes in while the entry is gone (refused by the rules) heals by itself
    await B.evaluate("()=>{const r=__fakefbLoad().rooms;for(const k in r)for(const p in r[k])if(r[k][p].by==='uBob')__fakefbWrite('rooms/'+k+'/'+p,null)}");await B.evaluate("()=>{const m=__g.me;m.tx=m.x-150;m.ty=m.y}");await A.wait_for_timeout(2500);s3=await A.evaluate(see);print('healed',s3);assert s3 and s3[0][1]=='uBob'
    print('PASS t340 errors',errs[:3]);assert not errs;await b.close()
asyncio.run(main())
