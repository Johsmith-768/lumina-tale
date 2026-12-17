exec(open('/tmp/t80.py').read().split('\nasync def main')[0])
import base64
# archer-line pets: render every state, compare perf, in-game screenshot
JS=r"""()=>{const G=__g,c=document.createElement('canvas');c.width=400;c.height=400;const x=c.getContext('2d');const out={};
 const O=(e)=>Object.assign({f:1,wk:0,mv:false,sit:false,dead:false,hair:'#5a3a2a',hs:0,wr:0,ar:0,hv:'',we:'',atkA:-1e9,x:123},e);
 for(const cl of['ar','ht','rg','kn']){let n=0;for(const st of[{},{mv:true,wk:3},{sit:true},{dead:true},{f:-1},{x:undefined},{ar:10,wr:10}]){for(const t of[0,1234,99999,4e6]){G.drawCharTo(x,cl,O(st),t,200,300,2);n++}}
  let t0=performance.now();for(let i=0;i<200;i++)G.drawCharTo(x,cl,O({mv:i%2==0,wk:i/5}),i*16,200,300,2);out[cl]=+((performance.now()-t0)/200).toFixed(3)}
 return out}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':844});await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page2(ctx,errs,'A',sv('Alice','rg',100,'roomP',[],1000,jlv=50))
    B=await page2(ctx,errs,'B',sv('Bob','ht',70,'roomP',[],1000,jlv=40),slot=1)
    C=await page2(ctx,errs,'C',sv('Cat','ar',30,'roomP',[],1000,jlv=30),slot=2)
    await A.wait_for_timeout(2500)
    print('ms/char',await A.evaluate(JS))
    for g in (0,1):
      await A.evaluate(f"()=>{{try{{__g.setGfx&&__g.setGfx({g})}}catch(e){{}}}}")
    # put everybody next to Alice
    pos=await A.evaluate("()=>[__g.me.x,__g.me.y]")
    for i,P in enumerate((B,C)):
      await P.evaluate("([x,y])=>{const m=__g.me;m.x=x;m.y=y;m.tx=x;m.ty=y}",[pos[0]+60*(i+1),pos[1]+20])
    await A.wait_for_timeout(2500)
    await A.bring_to_front();await A.wait_for_timeout(800)
    await A.screenshot(path='/tmp/vx/pets_ingame.png')
    # walk Alice a bit to exercise moving pet
    await A.keyboard.down('d');await A.wait_for_timeout(700);await A.screenshot(path='/tmp/vx/pets_walk.png');await A.keyboard.up('d')
    print('others seen',await A.evaluate("()=>[...__g.others.values()].map(o=>o.p.c)"))
    print('ERR',errs);await b.close()
asyncio.run(main())
