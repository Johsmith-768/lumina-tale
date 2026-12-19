# v0.9.80 own names: no distinctive names from the game that inspired Lumina Tale, in Thai or English builds; buff labels in Thai; ids unchanged
import asyncio,re
from playwright.async_api import async_playwright
exec(open('/tmp/t16.py').read().split('async def main')[0])
T=open('/tmp/t80.py').read();exec(T[T.find('async def page2'):T.find('async def main():')])
ok=[];bad=[]
def ck(c,m):(ok if c else bad).append(m);print(('PASS ' if c else 'FAIL ')+m)
BAN=['Kafra','คาฟร่า','Storm Gust','Lord of Vermilion','Meteor Storm','Impositio','Quicken','Baphomet',"Owl's Eye","Vulture's Eye",'Enlarge Weight','Improve Dodge','Fire Bolt','Cold Bolt','Lightning Bolt','Ignition Break','Ragnarok']
async def main():
  for f in ['/home/claude/src/proj/dist.html','/home/claude/src/proj/online/index.html']:
    s=open(f).read();hits=[w for w in BAN if w in s]
    ck(not hits,'%s has none of the old names %s'%(f.split('/')[-2]+'/'+f.split('/')[-1],hits))
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':760});await ctx.add_init_script(path='/tmp/fake3.js')
    await ctx.add_init_script("try{localStorage.setItem('lumina-lang','th')}catch(e){}")
    A=await page2(ctx,errs,'A',sv('Nm','kn',60,'roomNM',[],1000,jlv=50))
    await A.wait_for_timeout(2500);E=A.evaluate
    r=await E("()=>[__g.BUFN.ic,__g.BUFN.thq,__g.BUFN.impo,__g.BUFN.kyrie,!!__g.SKL.sg,!!__g.SKL.lov,!!__g.SKL.ms,__g.NPC.find(n=>n.k==='stor').n]")
    ck(r[:4]==['สมาธิพราน','เร่งดาบ','หัตถ์ประทานพลัง','โล่ศรัทธา'],'buff labels use the Thai skill names '+str(r[:4]))
    ck(all(r[4:7]) and 'ลูมิ' in r[7],'skill ids and the Lumi storage NPC unchanged')
    ck(not errs,'page errors: %d %s'%(len(errs),errs[:2]))
    await b.close()
  print('pass %d/%d'%(len(ok),len(ok)+len(bad)))
asyncio.run(main())
