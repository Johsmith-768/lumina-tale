import sys;sys.path.insert(0,'/tmp')
from h import *
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=3,has_touch=True,is_mobile=True,locale='th-TH')
    d=json.loads(sv('m','rg',120,'main',[{'u':'a','id':'stbow','q':1,'r':9},{'u':'c','id':'darmor','q':1,'r':9},{'u':'w','id':'wprism','q':1}],900000,50,{'basic':9}));s=d['slots'][0];s['eq']={'weapon':'a','armor':'c','wing':'w'};import copy
    d['slots']=[copy.deepcopy(s) for _ in range(3)]
    for i,q in enumerate(d['slots']):q['name']='m%d'%i
    await ctx.add_init_script("localStorage.setItem('lumina-gfx','2');localStorage.setItem('lumina-online-v2',%s)"%json.dumps(json.dumps(d)))
    A=await ctx.new_page();A.on('pageerror',lambda x:e.append(str(x)));await A.goto('http://localhost:8765/dbg.html');await A.wait_for_timeout(500);await A.click('#sxTitle')
    r=await A.evaluate("""async()=>{const G=__g,o=[];for(let k=0;k<5;k++){await new Promise(r=>setTimeout(r,2500));let n=0,s=0;const t0=performance.now();for(let i=0;i<8;i++){const a=performance.now();G.sxLive(G.now()+i*40);s+=performance.now()-a;n++}o.push([G.sxScr,+(s/n).toFixed(1),G.PW.q.length,G.PW.done,+G.PW.ms.toFixed(0)])}return o}""");print(r,e[:2]);await b.close()
asyncio.run(main())
