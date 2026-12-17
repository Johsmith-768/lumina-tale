# in-game frame-rate: previous build vs current build, skills spammed through the real pushFx (interleaved, 3 reps, medians)
exec(open('/tmp/t80.py').read().split('\nasync def main')[0])
import statistics
SETS={'heavy':['ars','magnus','fmn','hmf','axt'],'real':['aim','heal','cxi','acn','sanct','ds'],'light':['ds','heal','env','mam','tsh']}
MEAS=r"""([ks,ms])=>new Promise(res=>{const me=__g.me;let i=0;const SELF=['ib','mb','b_end','b_thq','heal','sanct','hmf','axt'],AOE=['sg','ms','lov','crk','bb','ars','magnus','fmn'];const cast=setInterval(()=>{if(ks.length===6&&(i%2)){i++;return}const k=ks[(i++>>(ks.length===6?1:0))%ks.length];
  if(SELF.includes(k))__g.pushFx(k,me.x,me.y,0,0,0,10);else if(AOE.includes(k))__g.pushFx(k,0,0,me.x+150,me.y-30,0,10);else __g.pushFx(k,me.x,me.y-28,me.x+150,me.y-30,120,10)},450);
 const d=[];let last=0;const t0=performance.now();function f(ts){if(last)d.push(ts-last);last=ts;if(ts-t0<ms)requestAnimationFrame(f);else{clearInterval(cast);const avg=d.reduce((a,b)=>a+b,0)/d.length;res(+(1000/avg).toFixed(1))}}requestAnimationFrame(f)})"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];pages={}
    for nm in ['prev','new']:
      ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=3,is_mobile=True);await ctx.add_init_script("try{localStorage.setItem('lumina-gfx','2')}catch(e){}");await ctx.add_init_script(path='/tmp/fake3.js')
      globals()['U']='http://localhost:8765/'+('dbg_prev.html' if nm=='prev' else 'dbg.html')
      P=await page2(ctx,errs,'A',sv('Alice','rk',99,'roomGB'+nm,[],1000,jlv=50));await P.evaluate("()=>{__g.me.gm=1;__g.me.god=1}");pages[nm]=P
    await pages['prev'].wait_for_timeout(1500);res={}
    for rep in range(3):
      for sn,ks in SETS.items():
        for nm in ['prev','new']:
          P=pages[nm];await P.bring_to_front();await P.wait_for_timeout(600);r=await P.evaluate(MEAS,[ks,3500]);res.setdefault((sn,nm),[]).append(r);await P.wait_for_timeout(1500)
    for k,v in res.items():print(k,'median',statistics.median(v),v)
    print('errs',errs[:3]);await b.close()
asyncio.run(main())
