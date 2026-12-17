exec(open('/tmp/t80.py').read().split('\nasync def main')[0])
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':844});await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page2(ctx,errs,'A',sv('Alice','kn',90,'roomT',[{'u':'a1','id':'tsword85','q':1,'r':0,'c':[]},{'u':'a2','id':'starpend','q':1,'r':0,'c':[]}],1000,jlv=50))
    B=await page2(ctx,errs,'B',sv('Bob','pr',60,'roomT',[],1000,jlv=40),slot=1)
    await A.wait_for_timeout(2500)
    await A.evaluate("()=>{const G=__g;G.equip(G.me.inv.find(x=>x.u==='a1'));G.equip(G.me.inv.find(x=>x.u==='a2'))}")
    host=await A.evaluate("__g.isHost()");print('A host',host)
    H,O=(A,B) if host else (B,A)
    mid=await H.evaluate("()=>{const G=__g,me=G.me;const t=3;const m=G.spawnMob(t,me.x+200,me.y,-2);m.ex=1;m.hp=G.MT[t].hp*3;return m.id}")
    await A.wait_for_timeout(3000)
    r=await O.evaluate("id=>{const m=__g.mobs.get(id);return m?[m.ex,m.hp]:null}",mid);print('other sees elite',r)
    assert r and r[0]==1
    r=await B.evaluate("()=>{const o=[...__g.others.values()][0];return o&&o.p?[o.p.ws,o.p.ax]:null}");print('B sees A look',r)
    assert r[0]=='tsword85' and r[1]==['starpend']
    # kill on host -> both get triple exp
    e0=await O.evaluate("__g.me.exp")
    await H.evaluate("id=>{const G=__g;const m=G.mobs.get(id);m.x=G.me.x+50;m.y=G.me.y;G.dealt(m,1e8)}",mid)
    await A.wait_for_timeout(3000)
    print('other exp gain',(await O.evaluate("__g.me.exp"))-e0, 'card tier ec_f', await A.evaluate("__g.ico({id:'ec_f',q:1}).includes('cd-e')"))
    print('ERR',errs);await b.close()
asyncio.run(main())
