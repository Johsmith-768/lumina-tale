import asyncio,json
from playwright.async_api import async_playwright
exec(open('/tmp/t80.py').read().split('\nasync def main')[0])
SNAP="""()=>{const me=__g.me;return JSON.stringify({c:me.c,lv:me.lv,z:me.z,map:me.map,st:me.st,sk:me.sk,hot:me.hot,eq:Object.fromEntries(Object.entries(me.eq).filter(([k,v])=>v).map(([k,v])=>[k,(me.inv.find(x=>x.u===v)||{}).id])),inv:me.inv.map(x=>x.id+':'+x.q+':'+(x.r|0)+':'+(x.pf|0)+':'+(x.c||[]).join('/')).sort(),vis:me.vis,ast:me.ast,free:me.free,skp:me.skp,ms:me.ms})}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':412,'height':735},device_scale_factor=1,has_touch=True,is_mobile=True);await ctx.add_init_script(path='/tmp/fake3.js');await ctx.add_init_script("localStorage.setItem('lumina-lang','th');localStorage.setItem('lumina-hint-menu','1')")
    d=json.loads(sv('เซฟ','pr',70,'roomSV1',[{'u':'w','id':'tmace','q':1,'r':6,'pf':2},{'u':'r','id':'hwater','q':7},{'u':'c','id':'c_ckng','q':1},{'u':'k','id':'hrosary','q':1}],0,jlv=50))
    s=d['slots'][0];s['sk']={'heal':10,'hl':5,'magnus':10,'sanct':5,'kyrie':3};s['hot']=['heal','hl','i:hwater','magnus']+['']*14;s['eq']={'weapon':'w','acc1':'k'};s['map']='cathedral'
    P=await page2(ctx,errs,'A',json.dumps(d))
    await P.wait_for_timeout(2000)
    await P.evaluate("()=>{const me=__g.me;me.z+=1234;__g.insertCard('c','w');me.st.int+=3;me.free=Math.max(0,me.free-5);__g.save(true)}")
    await P.wait_for_timeout(1500)
    a=await P.evaluate(SNAP);print('map before',json.loads(a)['map'])
    await P.reload();await P.wait_for_timeout(2500)
    # rejoin same slot
    await P.click('#sxTitle');await P.click('#bEnter');await P.click('[data-sx=lcode]');await P.fill('#lbCode','roomSV1');await P.click('[data-sx=lcodego]');await P.wait_for_timeout(2500)
    bb=await P.evaluate(SNAP);A=json.loads(a);B=json.loads(bb)
    for k in A:
      if A[k]!=B[k]:print('DIFF',k,'\n  before',A[k],'\n  after ',B[k])
    print('compared',len(A),'fields')
    print('me after reload?',await P.evaluate("!!(window.__g&&__g.me)"))
    await b.close();print('ERR',errs);open('/tmp/snapA.json','w').write(a)
asyncio.run(main())
