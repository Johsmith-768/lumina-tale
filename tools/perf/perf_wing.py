exec(open('/home/claude/src/proj/tools/perf/perf.py').read().split('\nasync def main')[0])
# alone in Lumina Field at dusk, wings + refine 10 gear, GFX high — the owner's screenshot case
INV=[{'u':'w1','id':'wprism','q':1,'r':0,'c':[]},{'u':'w2','id':'rod','q':1,'r':10,'c':[]},{'u':'w3','id':'mantle','q':1,'r':10,'c':[]}]
async def run1(b,url,dusk=1,move=0,prof=False,throttle=4,wing=1,night='auto',fps='60'):
  errs=[];globals()['U']='http://localhost:8765/'+url
  ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=3,is_mobile=True,has_touch=True)
  await ctx.add_init_script(path='/tmp/fake3.js');await ctx.add_init_script("try{localStorage.setItem('lumina-gfx','2');localStorage.setItem('lumina-night','"+night+"');localStorage.setItem('lumina-fps','"+fps+"')}catch(e){}")
  A=await page2(ctx,errs,'A',sv('Alice','wz',99,'roomPW'+url[:6],INV if wing else INV[1:],1000,jlv=50))
  await A.evaluate("d=>{const me=__g.me;me.gm=1;me.god=1;for(const x of me.inv.filter(x=>/^w[123]$/.test(x.u)))__g.equip(x);window.__duskT=d;me.x=1900;me.y=1600}",dusk)
  cdp=await ctx.new_cdp_session(A);await cdp.send('Emulation.setCPUThrottlingRate',{'rate':throttle})
  await A.wait_for_timeout(2500)
  if move:await A.evaluate("()=>{window.__mvT=setInterval(()=>{const me=__g.me;const a=performance.now()/900;me.tx=1900+Math.cos(a)*220;me.ty=1600+Math.sin(a)*160},120)}")
  await A.wait_for_timeout(1000)
  top=None
  if prof:
    await cdp.send('Profiler.enable');await cdp.send('Profiler.setSamplingInterval',{'interval':200});await cdp.send('Profiler.start')
  r=await A.evaluate(MEAS,6000)
  if prof:
    pr=(await cdp.send('Profiler.stop'))['profile'];nodes={x['id']:x for x in pr['nodes']};cnt=collections.Counter(pr['samples']);tot=sum(cnt.values());self=collections.Counter()
    for nid,c in cnt.items():
      cf=nodes[nid]['callFrame'];self[cf['functionName'] or '('+cf['url'][-20:]+')']+=c
    top=[(k,round(v*100/tot,1)) for k,v in self.most_common(18)]
  await ctx.close();return r,top,errs
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--disable-gpu-vsync'])
    for it in json.loads(sys.argv[1]):
      r,top,errs=await run1(b,**it);print(json.dumps(it),'=>',r,('ERR '+str(errs[:2])) if errs else '')
      if top:print('  top:',top)
    await b.close()
asyncio.run(main())
