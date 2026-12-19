# renders tools/skins3_draft.js skins with the real game renderer (debug page) → mockups/skins3.jpg
import asyncio,json,base64,sys
from playwright.async_api import async_playwright
exec(open('/tmp/t16.py').read().split('async def main')[0])
T=open('/tmp/t80.py').read();exec(T[T.find('async def page2'):T.find('async def main():')])
CODE=open('/home/claude/src/proj/tools/skins3_draft.js').read()
REND=r"""async([keys,cls])=>{const out={};const G=__g;
 const mk=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};
 const draw=(ctx,k,c,sc,x,y,t,mv,atk)=>{const sv=G.g;G.g=ctx;ctx.save();ctx.setTransform(sc,0,0,sc,x,y);const o=Object.assign({},G.me,{skn:k,c,mv,f:1,dead:false,sit:false,lfk:null,atkA:atk?t-120:0,wk:mv?t/90:0,__w:0});
   const rp=G.RIMON;G.RIMON=1;try{G.drawChar0(c,o,t)}catch(e){out.err=(out.err||'')+k+':'+e.message+' '}G.RIMON=rp;ctx.restore();G.g=sv};
 for(const k of keys){const R={};for(const[nm,mv,atk,t]of[['idle',false,false,2000],['walk',true,false,2300],['atk',false,true,2600]]){const C=mk(520,560),x=C.getContext('2d');draw(x,k,cls,6.2,250,500,t,mv,atk);R[nm]=C.toDataURL('image/png')}
  const S=mk(160,190),sx=S.getContext('2d');sx.fillStyle='#5a9a48';sx.fillRect(0,0,160,190);sx.fillStyle='rgba(0,0,0,.18)';for(let i=0;i<30;i++)sx.fillRect((i*53)%160,(i*97)%160,3,2);draw(sx,k,cls,2,80,172,2000,false,false);R.small=S.toDataURL('image/png');out[k]=R}
 return out}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':760});await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page2(ctx,errs,'A',sv('Skin','kn',99,'roomSK',[],1000,jlv=50))
    await A.wait_for_timeout(2500)
    await A.evaluate("(c)=>{const r=__g['(()=>{'+c+'\\n;return 1})()'];return r}",CODE)
    ok=await A.evaluate("()=>['bmoon','neon','void'].map(k=>!!__g.SKN[k])");print('registered',ok)
    res={}
    for cls in sys.argv[1:] or ['kn']:
      res[cls]=await A.evaluate(REND,[['bmoon','neon','void'],cls])
      print(cls,res[cls].get('err'))
    json.dump(res,open('/tmp/skins3.json','w'))
    print(errs[:3])
    await b.close()
asyncio.run(main())
