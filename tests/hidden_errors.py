# bug hunt: lists errors that a try/catch swallows (CDP pause on every exception) while visiting every map, job, skill, NPC dialog and menu page.
import asyncio,sys,json,collections
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];C=collections.Counter();stage=['']
    ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('มะลิ','jm',110,'hx',[],999999,50,{'basic':9,'aid':1}));EA=lambda s:A.evaluate("s=>__g['(('+s+'))']",s);W=A.wait_for_timeout
    await W(1500);cdp=await ctx.new_cdp_session(A)
    def paused(e):
      d=(e.get('data') or {}).get('description','')[:110].split('\n')[0];f=[c['functionName']+':'+str(c['location']['lineNumber']+1)+':'+str(c['location'].get('columnNumber')) for c in e['callFrames'][:3]]
      if e.get('reason') in('exception','promiseRejection'):C[(d,' < '.join(f))]+=1;stage.append((stage[0],d))
      asyncio.ensure_future(cdp.send('Debugger.resume'))
    cdp.on('Debugger.paused',paused);await cdp.send('Debugger.enable');await cdp.send('Debugger.setPauseOnExceptions',{'state':'all'})
    async def T(name,js,w=250):
      stage[0]=name;k=sum(C.values())
      try:await asyncio.wait_for(EA(js),8)
      except Exception as e:print('!!',name,str(e)[:160].replace('\n',' '))
      await W(w)
      if sum(C.values())>k:print(name,'→',sum(C.values())-k)
    await T('start',"(gUser=true,me.tut=9,window.__duskT=0,setInterval(()=>{me.hp=99999;me.sp=9999},50),0)",800)
    for c in await EA("Object.keys(CLS)"):await T('job '+c,"(me.c=%s,me._jbk='',me._eb=null,me.atkA=now(),jobUI(NPC.find(n=>n.k==='job')),0)"%json.dumps(c),200)
    await T('close',"(me.c='jm',closeDlg(),0)")
    for i in range(await EA("NPC.length")):await T('npc %d %s'%(i,await EA("NPC[%d].n"%i)),"(me.x=me.tx=NPC[%d].x,me.y=me.ty=NPC[%d].y+40,closeDlg(),(typeof talk==='function'?talk:openNpc)(NPC[%d]),0)"%(i,i,i),220)
    await EA("(closeDlg(),0)")
    for mp in await EA("Object.keys(MAPS)"):
      if mp not in('arena',):await T('map '+mp,"(warp(%s,900,900),0)"%json.dumps(mp),1500)
    for sel in await A.evaluate("()=>[...document.querySelectorAll('#menu button,[data-tab],[data-m]')].map((e,i)=>{e.dataset.zz=i;return i}).slice(0,60)"):
      stage[0]='menu %d'%sel;k=sum(C.values());await A.evaluate("i=>{const e=document.querySelector('[data-zz=\"'+i+'\"]');if(e)e.click()}",sel);await W(200)
      if sum(C.values())>k:print(stage[0],sum(C.values())-k)
    print('---');[print(v,k) for k,v in C.most_common(40)];print('page errors',errs[:3]);await b.close()
asyncio.run(m())
