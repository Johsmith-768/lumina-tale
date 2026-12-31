# how long one picture takes, old build against new, same places (dbg_old.html / dbg.html), CPU slowed 4x; also what the main thread does in 6 s of walking
import sys,statistics as st;sys.path.insert(0,'/tmp')
import h
from h import *
PL=[('field',1432,1500,'town, potion shop'),('field',1740,1220,'town, north gate'),('field',1600,1690,'town, square'),('forest',2220,1240,'forest, east edge'),('forest',1545,1930,'forest, path'),('dungeon',2140,150,'tomb, last picture'),('canyon',1200,1300,'canyon')]
R={}
async def run(p,name,rd):
  h.U='http://localhost:8765/'+name;b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2.75,locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-lang','th')")
  A=await page(ctx,e,'x',sv('t','kn',60,'main',[],1000,30));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
  await E("(me.tut=9,me.god=1,me.rop=3|15<<3|3<<7,me.fin=7,me.tal=0,0)")
  cdp=await ctx.new_cdp_session(A);await cdp.send('Emulation.setCPUThrottlingRate',{'rate':4})
  for m,x,y,n in PL:
    await E(f"(MAP.id!=='{m}'&&setMap('{m}'),me.x=me.tx={x},me.y=me.ty={y},me.hp=9999,me.dead=false,0)");await A.wait_for_timeout(2600);await E("(mobs.clear(),0)")
    v=await E("(()=>{const f=[];for(let i=0;i<24;i++){const a=performance.now();draw0();g.getImageData(0,0,1,1);f.push(performance.now()-a)}f.sort((a,b)=>a-b);return[f[12],f[21]]})()")
    R.setdefault(n,{}).setdefault(name,[]).append(v)
  await E("(setMap('field'),me.x=me.tx=1500,me.y=me.ty=1500,me.hp=9999,me.dead=false,0)");await A.wait_for_timeout(2500)
  w=await A.evaluate("""()=>new Promise(res=>{const L=[];const O=new PerformanceObserver(l=>l.getEntries().forEach(e=>L.push(e.duration)));O.observe({entryTypes:['longtask']});let d=1;const me=__g.me,iv=setInterval(()=>{d=-d;me.tx=1650+d*180;me.ty=1330+d*150},1200),q=[];let l=performance.now();const f=t=>{const n=performance.now();q.push(n-l);l=n;requestAnimationFrame(f)};requestAnimationFrame(f);setTimeout(()=>{clearInterval(iv);res([q.length,L.filter(x=>x>120).length,Math.round(Math.max(0,...L))])},6000)})""")
  R.setdefault('walk',{}).setdefault(name,[]).append(w);
  mem=await A.evaluate("()=>performance.memory?Math.round(performance.memory.usedJSHeapSize/1e6):0");R.setdefault('heap MB',{}).setdefault(name,[]).append(mem);print(name,rd,e[:1]);await b.close()
async def main():
  async with async_playwright() as p:
    for r in range(3):
      for n in(('dbg_old.html','dbg.html') if r%2==0 else ('dbg.html','dbg_old.html')):await run(p,n,r)
  for k,v in R.items():
    if k=='heap MB' or k=='walk':print(k,v);continue
    a,b=[st.median(x[0] for x in v[n]) for n in('dbg_old.html','dbg.html')];c,d=[st.median(x[1] for x in v[n]) for n in('dbg_old.html','dbg.html')];print(f'{k:22} old {a:6.1f} ms  new {b:6.1f} ms  ({(b/a-1)*100:+.0f}%)   slowest tenth {c:.1f} / {d:.1f}')
asyncio.run(main())
