exec(open('/tmp/t80.py').read().split('\nasync def main')[0])
import sys
# v0.8.36: auto counter-attack also in GM god mode, when the mob misses, and with a locked (idle) target
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':700});await ctx.add_init_script(path='/tmp/fake3.js')
    inv=[{'u':'k1','id':'lg_dag','q':1,'r':10,'c':[]}]
    A=await page2(ctx,errs,'A',sv('JoHHH','sc',120,'roomRT',inv,1000,jlv=50))
    await A.wait_for_timeout(1500)
    for god,lk in ((1,0),(0,0),(0,1)):
      await A.evaluate("()=>{__g.warp('starfall',1200,1200)}");await A.wait_for_timeout(3500)
      r=await A.evaluate(f"""()=>{{try{{const me=__g.me;me.lv=130;__g.equip(me.inv.find(x=>x.id==='lg_dag'));me.gm={god};me.god={god};me.hp=me.mhp||9999;__g.mobs.clear();me.at=0;me.lk=0;me.x=1200;me.y=1200;me.tx=me.x;me.ty=me.y;
        const i=__g.MT.findIndex(m=>m.lv===112&&m.d==='lgolem');__g.spawnMob(i,1260,1200,-2);const m=[...__g.mobs.values()].find(q=>q.t===i);window.__m=m;if({lk}){{me.at=m.id;me.lk=1}}return [i,m&&m.hp,__g.mobs.size,__g.isHost(),__g.me.map]}}catch(e){{return String(e.stack).slice(0,400)}}}}""")
      await A.wait_for_timeout(6000)
      s=await A.evaluate("()=>{const m=window.__m||{},me=__g.me;return {mobhp:m.hp,me_at:me.at,rt:me.rt,hb:Object.keys(me.hb||{}).length,dead:me.dead,hp:me.hp}}")
      print('god',god,'locked',lk,r,s);assert s['mobhp']<r[1]*0.99,'no counter-attack'
    print('errs',errs[:3]);assert not errs;await b.close();print('PASS t194')
asyncio.run(main())
