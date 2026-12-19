exec(open('/tmp/t80.py').read().split('\nasync def main')[0])
import json,sys,collections
HOOK="window.__bcn=[];{const B=BroadcastChannel;window.BroadcastChannel=function(n){window.__bcn.push(n);return new B(n)};window.BroadcastChannel.prototype=B.prototype}"
CROWD=r"""([spec,move])=>new Promise(res=>{const n=[...new Set(window.__bcn)].find(x=>/\.field$|\.[a-z]+$/.test(x)&&x.split('.').length>1);const L=new BroadcastChannel(n),S=new BroadcastChannel(n);let base=null;
 L.onmessage=e=>{if(e.data.t==='p'&&!base){base=e.data.p;start()}};
 function start(){const fakes=spec.map((s,i)=>{const p=Object.assign({},base,s);for(const k of['m','k','ev','ba'])delete p[k];p.n='Fk'+i;p.jt=base.jt+100000+i;p.fid='FK'+i;p.hb=base.hb;return p});
  const cx=base.x,cy=base.y;let t0=performance.now();
  window.__crowdT=setInterval(()=>{const t=(performance.now()-t0)/1000;fakes.forEach((p,i)=>{const a=i/fakes.length*6.283,r=70+(i%3)*35,mv=move?Math.sin(t*.8+i)*40:0;p.x=Math.round(cx+Math.cos(a)*r+mv);p.y=Math.round(cy+Math.sin(a)*r*.6);p.f=mv>=0?1:-1;S.postMessage({t:'p',peer:'fakepeer'+i,p:Object.assign({},p),by:null})})},200);res(n)}
 S.postMessage({t:'hello'})})"""
MEAS=r"""(ms)=>new Promise(res=>{const d=[];let last=0;const t0=performance.now();function f(ts){if(last)d.push(ts-last);last=ts;if(ts-t0<ms)requestAnimationFrame(f);else{d.sort((a,b)=>a-b);const avg=d.reduce((a,b)=>a+b,0)/d.length;res({fps:+(1000/avg).toFixed(1),p50:+d[Math.floor(d.length*.5)].toFixed(1),p95:+d[Math.floor(d.length*.95)].toFixed(1),jank:d.filter(x=>x>34).length,n:d.length,others:__g.others.size,mobs:__g.mobs.size})}}requestAnimationFrame(f)})"""
MIX=['kn','wz','ht','pr','rk','wl','rg','ab','as','gx','ro','sc','bs','mt','ar','sw']
def spec(kind,n):
  out=[]
  for i in range(n):
    c='rg' if kind=='rg' else MIX[i%len(MIX)]
    s={'c':c,'wt':'','lv':90}
    if kind in('gear','rg'):s.update({'wr':7+i%4,'ar':7+i%4,'we':'fwaehu'[i%6]})
    out.append(s)
  return out
async def run(b,gfx,kind,n,move=True,prof=False,throttle=4,url='dbg.html'):
  errs=[];globals()['U']='http://localhost:8765/'+url
  ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=3,is_mobile=True,has_touch=True)
  await ctx.add_init_script(HOOK);await ctx.add_init_script(path='/tmp/fake3.js');await ctx.add_init_script(f"try{{localStorage.setItem('lumina-gfx','{gfx}')}}catch(e){{}}")
  A=await page2(ctx,errs,'A',sv('Alice','rg',100,'roomZ',[],1000,jlv=50))
  cdp=await ctx.new_cdp_session(A);await cdp.send('Emulation.setCPUThrottlingRate',{'rate':throttle})
  await A.wait_for_timeout(1500)
  await A.evaluate('window.__crowd=1')
  if n:await A.evaluate(CROWD,[spec(kind,n),move])
  await A.wait_for_timeout(3000)
  top=None
  if prof:
    await cdp.send('Profiler.enable');await cdp.send('Profiler.setSamplingInterval',{'interval':200});await cdp.send('Profiler.start')
  r=await A.evaluate(MEAS,6000)
  if prof:
    pr=(await cdp.send('Profiler.stop'))['profile'];nodes={x['id']:x for x in pr['nodes']};cnt=collections.Counter(pr['samples']);tot=sum(cnt.values());self=collections.Counter()
    for nid,c in cnt.items():
      cf=nodes[nid]['callFrame'];self[cf['functionName'] or '('+cf['url'][-20:]+')']+=c
    top=[(k,round(v*100/tot,1)) for k,v in self.most_common(22)]
  await ctx.close()
  return r,top,errs
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--disable-gpu-vsync'])
    plan=json.loads(sys.argv[1])
    for it in plan:
      r,top,errs=await run(b,**it)
      print(json.dumps(it,ensure_ascii=False),'=>',r,('ERR '+str(errs)) if errs else '')
      if top:print('  top self%:',top)
    await b.close()
asyncio.run(main())
