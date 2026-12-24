# v0.9.987 statue turns see-through when I stand behind it; baked water loop
exec(open('/tmp/t80.py').read().split('\nasync def main')[0])
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ctx=await b.new_context(viewport={'width':360,'height':648},device_scale_factor=3,locale='th-TH');await ctx.add_init_script("window.__duskT=0;localStorage.setItem('lumina-lang','th');localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page2(ctx,errs,'A',sv('มะลิ','rk',60,'fad',[],50000));ok=n=0;E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    def T(nm,c):
      nonlocal ok,n;n+=1;ok+=bool(c);print('ok  ' if c else 'FAIL',nm)
    async def go(x,y):await E("(closeDlg(),me.x=me.tx=%g,me.y=me.ty=%g,0)"%(x,y));await A.wait_for_timeout(1500)
    await E("(me.tut=0,me.qd=null,me.god=1,0)");await go(1600,1700);await A.wait_for_timeout(9000)
    T('solid from the front',await E("LSF===1"));T('all 32 water pictures ready',await E("[...TSP.keys()].filter(k=>/^lsw/.test(k)).length")==32)
    T('water pictures are small',await E("[...TSP].filter(e=>/^lsw/.test(e[0])).reduce((a,e)=>a+e[1].c.width*e[1].c.height,0)<600000"));await A.screenshot(path='/tmp/o/t348a.png')
    r=await E("""(()=>{const c=document.createElement('canvas');const f=i=>{const e=TSP.get('lsw'+i+'1');return e.c.getContext('2d').getImageData(0,0,e.c.width,e.c.height).data};let z=0;for(let i=0;i<32;i++){const d=f(i);let s=0;for(let k=3;k<d.length;k+=4)s+=d[k]>0;z+=s>200}return z})()""");T('every water picture has water',r==32)
    await go(1610,1560);T('see-through when behind',await E("LSF===0"));await A.screenshot(path='/tmp/o/t348b.png')
    await go(1590,1450);T('also further up behind the arch',await E("LSF===0"));await A.screenshot(path='/tmp/o/t348c.png')
    await go(1760,1560);T('beside it: solid',await E("LSF===1"));await go(1600,1360);T('far north: solid',await E("LSF===1"))
    k=await E("(()=>{let n=0;const P=CanvasRenderingContext2D.prototype,f=P.fill,s=P.stroke;P.fill=function(){n++;return f.apply(this,arguments)};P.stroke=function(){n++;return s.apply(this,arguments)};for(let i=0;i<30;i++)drawStatue(1e6+i*16);P.fill=f;P.stroke=s;return n/30})()");print('statue shapes per frame',k);T('statue under 30 shapes (was about 42)',k<30)
    T('no page errors',not errs);print(errs[:3]);print('%d/%d'%(ok,n));await b.close()
asyncio.run(main())
