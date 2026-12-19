import asyncio,json,base64
from playwright.async_api import async_playwright
exec(open('/tmp/t16.py').read().split('async def main')[0])
T=open('/tmp/t80.py').read();exec(T[T.find('async def page2'):T.find('async def main():')])
JS=r"""(ids)=>{const G=__g,me=G.me,out={};const cls={sword:'kn',mace:'pr',staff:'wz',dagger:'as',bow:'ht',katar:'as'};
 const render=()=>{const D=G.der(me),o={c:me.c,f:1,wk:0,mv:false,sit:false,dead:false,hair:G.HAIR[me.hr],hs:me.hs|0,wr:0,hrf:G.hrfOf(me),sd:G.shOf(me),wt:D.wt,hv:G.lookHv(me),ey:G.lookEv(me),mo:G.lookMv(me),we:G.weOf(D.el),ar:G.arOf(me),ws:G.wsOf(me),ax:G.axOf(me),skn:G.sknOf(me),atkA:0};
   const T=document.createElement('canvas');T.width=T.height=200;const og=G.g;G.g=T.getContext('2d');G.g.translate(100,170);G.g.scale(2,2);try{G.drawChar0(o.c,o,0)}catch(e){}G.g=og;return T};
 const diff=(a,b)=>{const A=a.getContext('2d').getImageData(0,0,200,200).data,B=b.getContext('2d').getImageData(0,0,200,200).data;let n=0;for(let i=3;i<A.length;i+=16)if(Math.abs(A[i]-B[i])>40||Math.abs(A[i-3]-B[i-3])+Math.abs(A[i-2]-B[i-2])+Math.abs(A[i-1]-B[i-1])>60)n++;return n};
 for(const id of ids){const I=G.IT[id];me.c=I.sl==='weapon'?(cls[I.wt]||'kn'):'kn';me.inv=[];me.eq={};me._eb=null;
  // base: same class with a basic item of that weapon type for the weapon case
  const base=render();G.addItem(id,1);const x=me.inv.find(i=>i.id===id);me.eq[I.sl]=x.u;me._eb=null;const on=render();
  out[id]={sl:I.sl,ic:I.ic,c:I.c||'',hv:I.hv||'',diff:diff(base,on),img:on.toDataURL(),icon:G.iconURL(id)}}
 return out}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':760});await ctx.add_init_script(path='/tmp/fake3.js')
    await ctx.add_init_script("try{localStorage.setItem('lumina-lang','th')}catch(e){}")
    A=await page2(ctx,errs,'A',sv('Look','kn',99,'roomLK',[],1000,jlv=50))
    await A.wait_for_timeout(2500)
    ids=await A.evaluate("()=>Object.keys(__g.IT).filter(k=>__g.IT[k].k==='eq'&&__g.IT[k].sl!=='skin')")
    r=await A.evaluate(JS,ids)
    json.dump(r,open('/tmp/eqlook.json','w'));print(len(r),errs[:2])
    await b.close()
asyncio.run(main())
