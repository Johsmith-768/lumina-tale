exec(open('/tmp/t80.py').read().split('\nasync def main')[0])
import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    for loc in ['th-TH','en-US']:
      ctx=await b.new_context(locale=loc,viewport={'width':412,'height':735},device_scale_factor=2)
      P=await page2(ctx,errs,'A',sv('Alice','kn',90,'roomT',[],50000,jlv=50))
      r=await P.evaluate("""()=>{const IT=__g.IT,me=__g.me;const pick=(sl,f)=>Object.keys(IT).find(k=>IT[k].k==='eq'&&IT[k].sl===sl&&(!f||f(IT[k]))&&(!IT[k].jobs||IT[k].jobs.includes('kn')||IT[k].jobs.includes('sw')));
        const ids={weapon:pick('weapon',I=>I.wt==='sword'&&I.el==='f')||pick('weapon',I=>I.wt==='sword'),armor:pick('armor'),garment:pick('garment'),shoes:pick('shoes'),shield:pick('shield'),head:'crown'in IT?null:null};
        const hv=Object.keys(IT).find(k=>IT[k].sl==='head'&&IT[k].hv==='crown')||Object.keys(IT).find(k=>IT[k].sl==='head');ids.head=hv;
        const out={};for(const[sl,id]of Object.entries(ids)){if(!id)continue;const x=__g.addItem(id,1,{r:sl==='weapon'?10:sl==='shield'?9:8});out[sl]=[id,__g.equip(x)]}
        me.x=1600;me.y=1700;me.tx=me.x;me.ty=me.y;for(const m of [...__g.mobs.values()])__g.mobs.delete(m.id);return [out,__g.der(me).el]}""")
      print(loc,r)
      await P.wait_for_timeout(1500)
      await P.screenshot(path=f'/tmp/t171_{loc[:2]}.png')
      # perf: time 200 drawChar calls
      pf=await P.evaluate("""()=>{const C=document.createElement('canvas');C.width=C.height=300;const x=C.getContext('2d');const o={f:1,wk:0,mv:false,sit:false,dead:false,hair:'#555',hs:0,wr:10,ar:10,sd:'k10',wt:'sword',we:'f',hv:'crown',atkA:0};
        let t0=performance.now();for(let i=0;i<200;i++)__g.drawCharTo(x,'kn',o,i*16,150,250,2);const a=performance.now()-t0;o.wr=0;o.ar=0;o.sd='k0';o.we='';t0=performance.now();for(let i=0;i<200;i++)__g.drawCharTo(x,'kn',o,i*16,150,250,2);return [a/200,(performance.now()-t0)/200]}""")
      print('ms/char full vs plain',pf)
      await ctx.close()
    print('errs',errs);await b.close()
asyncio.run(main())
