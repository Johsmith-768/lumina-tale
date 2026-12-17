import asyncio,json,sys
from playwright.async_api import async_playwright
exec(open('/tmp/t80.py').read().split('\nasync def main')[0])
FT="""async(ms)=>{const d=[];let l=performance.now();await new Promise(r=>{const st=l;function f(){const n=performance.now();d.push(n-l);l=n;if(n-st<ms)requestAnimationFrame(f);else r()}requestAnimationFrame(f)});d.sort((a,b)=>a-b);const s=d.reduce((a,b)=>a+b,0);return{n:d.length,avg:+(s/d.length).toFixed(1),p95:+d[Math.floor(d.length*.95)].toFixed(1),max:+d[d.length-1].toFixed(1),long:d.filter(x=>x>50).length}}"""
WALK="""async(ms)=>{const m=__g.me,c=[[1450,1650],[1750,1650],[1750,1800],[1450,1800]];let i=0;const st=performance.now();while(performance.now()-st<ms){const[x,y]=c[i++%4];m.tx=x;m.ty=y;m.mv=true;await new Promise(r=>setTimeout(r,700))}}"""
async def run(page,tag):
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':412,'height':860},device_scale_factor=2.6,has_touch=True,is_mobile=True,locale='th-TH');await ctx.add_init_script(path='/tmp/fake3.js');await ctx.add_init_script("localStorage.setItem('lumina-hint-menu','1')")
    globals()['U']='http://localhost:8765/'+page
    inv=[{'u':'w','id':'shdag','q':1,'r':10,'c':[]},{'u':'a','id':'cotton','q':1,'r':10,'c':[]},{'u':'g','id':'hood','q':1,'r':10,'c':[]},{'u':'s','id':'sandal','q':1,'r':10,'c':[]}]
    P=await page2(ctx,errs,'A',sv('ทดสอบ','gx',110,'roomPF8',inv,0,jlv=50))
    await P.wait_for_timeout(2000);await P.evaluate("()=>{const G=__g;for(const u of['w','a','g','s'])G.equip(G.me.inv.find(x=>x.u===u));for(const e of document.querySelectorAll('[id^=tut],#toast'))e.remove()}")
    cdp=await ctx.new_cdp_session(P);await cdp.send('Emulation.setCPUThrottlingRate',{'rate':4})
    await P.evaluate("()=>{const m=__g.me;m.x=1600;m.y=1700;m.tx=m.x;m.ty=m.y}")
    r1=await P.evaluate(FT,3000)
    w=P.evaluate(WALK,5000);r2=await P.evaluate(FT,5000);await w
    await P.evaluate("()=>{const m=__g.me;m.x=900;m.y=900;m.tx=m.x;m.ty=m.y}");await P.wait_for_timeout(1500)
    r3=await P.evaluate(FT,4000)
    print(tag,'town idle',r1,'\n',tag,'town walk',r2,'\n',tag,'field',r3,'ERR',errs[:2])
    await b.close()
asyncio.run(run(sys.argv[1],sys.argv[2]))
