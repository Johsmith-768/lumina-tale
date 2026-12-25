# v0.9.9928 the shops are complete from the first frame: warp in, walk in, back from another map, after the graphics test
import asyncio,sys
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'FAIL',n,x)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    if 1:
      e=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=3);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
      A=await page(ctx,e,'A',sv('m','kn',99,'main',[],3000));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
      await E("(me.tut=9,setInterval(()=>mobs.clear(),30),0)")
      W="""(async(go)=>{const o=draw0,S=tsSpr,B=tsBake;const all=[];let miss=new Set(),fr=0,L=[],stall=0;tsSpr=(k,p)=>{const r=S(k,p);if(!r)miss.add(k+p);return r};tsBake=(k,...a)=>{const r=B(k,...a);if(!r){miss.add('b:'+k);if(/^(plot|lst)/.test(k))all.push(k)}return r};draw0=function(){miss=new Set();const a=performance.now();o();L.push([miss.size,[...miss].filter(x=>!x.startsWith('b:')).length,performance.now()-a])};go();await new Promise(r=>setTimeout(r,6000));draw0=o;tsSpr=S;tsBake=B;return{others:[...new Set(all)],frames:L.length,framesMissingAnything:L.filter(x=>x[0]).length,framesMissingShops:L.filter(x=>x[1]).length,mostShops:Math.max(...L.map(x=>x[1])),worst:+Math.max(...L.map(x=>x[2])).toFixed(0)}})"""
      go=lambda s:E(W+"(()=>{%s})"%s)
      far="(me.x=me.tx=600,me.y=me.ty=600,0)"
      for n,g in(('warp in, nothing ready',"TSP.clear();TSS.clear();TSWQ=null;me.x=me.tx=TOWN.x;me.y=me.ty=TOWN.y"),('walk in',"let i=0;const w=setInterval(()=>{i++;me.x=me.tx=TOWN.x+20;me.y=me.ty=TOWN.y+760-i*7;if(i>90)clearInterval(w)},33)"),('back from another map',"setMap('forest');setTimeout(()=>{setMap('field');me.x=me.tx=TOWN.x;me.y=me.ty=TOWN.y},1500)"),('1x test and back',"me.x=me.tx=TOWN.x;me.y=me.ty=TOWN.y;GPLR=1;DRSP=1;setTimeout(()=>{GPLR=0;DRSP=1},1500)")):
        await E(far);await A.wait_for_timeout(1500);r=await go(g);T(n+': no shop, statue or plot missing in any frame',r['framesMissingShops']==0 and not r['others'],r)
      await E(far);await E("(TSS.clear(),TSWQ=null,0)");await A.wait_for_timeout(2500);T('made ahead from the far corner',await E("TSS.size")>=12,await E("TSS.size"));T('memory of the stalls',await E("[...TSS.values()].reduce((a,e)=>a+e.c.width*e.c.height*4,0)")<14e6,await E("[...TSS.values()].reduce((a,e)=>a+e.c.width*e.c.height*4,0)"))
      T('no errors',not e,e[:2]);await b.close()
  print('PASS' if not bad else 'FAILED',ok,'/',ok+bad)
asyncio.run(m())
