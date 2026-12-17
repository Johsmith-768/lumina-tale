exec(open('/tmp/t80.py').read().split('\nasync def main')[0])
# v0.8.29: every shield has its own look; switching shield changes own sd and what others see
SH=['guard','bshield','kshield','dshield','stshield','xs_abyss','xs_coni','xs_aseraph','xs_waste','xs_void','xs_chrono','xs_bone','xs_valk','xs_plague','xs_shogun']
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':700});await ctx.add_init_script(path='/tmp/fake3.js')
    inv=[{'u':'s'+str(i),'id':k,'q':1,'r':i%11,'c':[]} for i,k in enumerate(SH)]
    A=await page2(ctx,errs,'A',sv('Alice','kn',99,'roomT90',inv,1000,jlv=50))
    B=await page2(ctx,errs,'B',sv('Bob','ab',99,'roomT90',[],1000,jlv=50),slot=1)
    await A.wait_for_timeout(1500)
    seen=[]
    for k in SH:
      sd=await A.evaluate(f"()=>{{const me=__g.me;me.lv=130;__g.equip(me.inv.find(x=>x.id==='{k}'));return shOf(me)}}")
      await A.wait_for_timeout(600)
      o=await B.evaluate("()=>{const o=[...__g.others.values()][0];return o&&o.p.sd}")
      print(k,sd,o);assert sd==o;seen.append(sd[0])
    print('looks',seen);assert len(set(seen))==len(SH)
    print('errs',errs);assert not errs
    await b.close();print('PASS t190')
asyncio.run(main())
