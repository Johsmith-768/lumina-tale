exec(open('/tmp/t80.py').read().split('\nasync def main')[0])
# (vfx cleared before each key: the global effect cap would otherwise drop low-priority pieces)
# v0.8.17: archer/priest/thief/merchant skill effects — every key, bright + dark map, gfx 2 and 0, no errors; heal still shows its number
SELF={'hide','raid','rct','hmf','axt','b_epo','b_ic','b_adrn','b_pwt','aid','heal','b_agi','b_bless','b_ang','b_kyrie','b_impo','sanct'}
AOE={'ars','fmn','as','snare','clay','magnus','grm','crv','resu'}
SK=['ds','as','b_ic','blitz','snare','clay','aim','ars','heal','aid','b_agi','b_bless','b_ang','b_kyrie','b_impo','sanct','magnus','resu','adr','hl',
    'hide','env','snb','grm','b_epo','bst','raid','cxi','rct','dil','tsh','fmn','mam','crv','b_adrn','b_pwt','hmf','acn','axt','fln']
async def run(b,gfx,errs):
    ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2);await ctx.add_init_script(f"try{{localStorage.setItem('lumina-gfx','{gfx}')}}catch(e){{}}");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page2(ctx,errs,'A',sv('Alice','ab',99,'roomW'+str(gfx),[],1000,jlv=50));await A.evaluate("()=>{__g.me.gm=1;__g.me.god=1}")
    dark=await A.evaluate("()=>Object.entries(__g.MAPS).filter(([k,m])=>m.dark).map(([k])=>k)")
    for mp in ['field',(dark or ['dungeon'])[0]]:
        await A.evaluate("m=>__g.warp(m,1200,1200)",mp);await A.wait_for_timeout(1800)
        miss=[]
        for k in SK:
            n0=await A.evaluate("()=>{for(let i=__g.fxs.length-1;i>=0;i--)if(__g.fxs[i].k==='vfx')__g.fxs.splice(i,1);return 0}")
            await A.evaluate("""([k,self,aoe])=>{const me=__g.me,kk=k==='hl'?'adr':k,c=k==='hl'?4:1;
              if(self)__g.pushFx(kk,me.x,me.y,0,0,k==='heal'?321:k==='sanct'?12:0,0);else if(aoe)__g.pushFx(kk,me.x+140,me.y-20,me.x+140,me.y-20,0,0);else __g.pushFx(kk,me.x,me.y-28,me.x+140,me.y-20,120,c)}""",[k,k in SELF,k in AOE])
            n1=await A.evaluate("()=>__g.fxs.filter(e=>e.k==='vfx').length")
            if n1<=n0:miss.append(k)
            await A.wait_for_timeout(180)
        await A.wait_for_timeout(3000)
        left=await A.evaluate("()=>__g.fxs.filter(e=>e.k==='vfx').length")
        print('gfx',gfx,mp,'no-vfx',miss,'left',left,'errs',len(errs))
        assert not miss and left==0
    await ctx.close()
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    for gfx in (2,0):await run(b,gfx,errs)
    print('ERR',errs[:5]);assert not errs;await b.close()
asyncio.run(main())
