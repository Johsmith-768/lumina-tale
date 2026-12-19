# v0.9.73 Lv39-55 balance: new numbers in game, monster count/indexes unchanged, mini-boss of mushwood still derived, no nerfs
import asyncio
from playwright.async_api import async_playwright
exec(open('/tmp/t16.py').read().split('async def main')[0])
T=open('/tmp/t80.py').read();exec(T[T.find('async def page2'):T.find('async def main():')])
ok=[];bad=[]
def ck(c,m):(ok if c else bad).append(m);print(('PASS ' if c else 'FAIL ')+m)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':760});await ctx.add_init_script(path='/tmp/fake3.js')
    await ctx.add_init_script("try{localStorage.setItem('lumina-lang','th')}catch(e){}")
    A=await page2(ctx,errs,'A',sv('Bal','kn',45,'roomB4',[],1000,jlv=40))
    await A.wait_for_timeout(2000)
    r=await A.evaluate("()=>{const f=n=>{const T=__g.MT.find(T=>T.n===n&&!T.mini&&!T.boss);return T&&[T.lv,T.hp,T.exp,T.jx]};return {wolf:f('หมาป่าน้ำแข็ง'),golem:f('โกเลมน้ำแข็ง'),fk:f('อัศวินน้ำแข็ง'),ck:f('อัศวินศพ'),slug:f('ทากเรืองแสง'),bear:f('หมีเห็ด'),n:__g.MT.length,mini:__g.MT[__g.MINI.mushwood.t].exp,ver:__g.VER}}")
    print(r)
    ck(r['wolf']==[42,5040,2900,2340],'Frost Wolf '+str(r['wolf']))
    ck(r['golem']==[50,8640,6400,5120],'Ice Golem '+str(r['golem']))
    ck(r['fk']==[55,9600,7400,5920],'Frost Knight '+str(r['fk']))
    ck(r['ck']==[51,8220,6100,4880],'Corpse Knight '+str(r['ck']))
    ck(r['slug']==[39,5000,2600,2080] and r['bear']==[41,6000,3200,2560],'Glow Slug + Shroom Bear '+str([r['slug'],r['bear']]))
    ck(r['n']==163,'monster count unchanged (%d)'%r['n'])
    ck(tuple(map(int,r['ver'].split('.')))>=(0,9,73),'version '+r['ver'])
    ck(not errs,'page errors: %d %s'%(len(errs),errs[:2]))
    await b.close()
  print('pass %d/%d'%(len(ok),len(ok)+len(bad)))
asyncio.run(main())
