import asyncio,json
from playwright.async_api import async_playwright
exec(open('/tmp/t16.py').read().split('async def main')[0])
T=open('/tmp/t80.py').read();exec(T[T.find('async def page2'):T.find('async def main():')])
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':760});await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page2(ctx,errs,'A',sv('Pf','kn',99,'roomSQ',[],1000,jlv=50))
    await A.wait_for_timeout(2000)
    r=await A.evaluate("""()=>{const G=__g,cv=document.createElement('canvas');cv.width=cv.height=200;const x=cv.getContext('2d'),sv=G.g;G.g=x;const t0=G.now(),out={};
      const cls={sword:'kn',mace:'pr',staff:'wz',dagger:'th',bow:'ht',katar:'as'};
      const time=(c,o)=>{const f=i=>{x.save();x.translate(100,170);x.scale(2,2);G.drawChar0(c,Object.assign({},o,{wk:i*.3}),t0+i*16);x.restore()};f(0);let best=1e9;for(let r=0;r<3;r++){const s=performance.now();for(let i=0;i<40;i++)f(i);best=Math.min(best,(performance.now()-s)/40)}return +best.toFixed(3)};
      const ids=Object.keys(G.WSX).concat(Object.keys(G.WSB),['lg_bow']);for(const id of ids){const I=G.IT[id];if(!I)continue;const c=cls[I.wt]||'kn';out[id]=[time(c,{c,f:1,mv:true,wt:I.wt,ws:id,hair:G.HAIR[0],name:'P',ax:[]}),time(c,{c,f:1,mv:true,wt:I.wt,ws:'',hair:G.HAIR[0],name:'P',ax:[]})]}
      G.g=sv;return out}""")
    for k,v in sorted(r.items(),key=lambda kv:-kv[1][0])[:25]:print(k,v)
    await b.close()
asyncio.run(main())
