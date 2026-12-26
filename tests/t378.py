# v0.9.9936 start screens: moving characters are played back from painted frames; loops fill, memory is bounded and freed, all four screens draw
import asyncio
from playwright.async_api import async_playwright
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'FAIL',n,x)
MB="[...SXF.values()].reduce((a,E)=>a+E.f.reduce((s,c)=>s+c.width*c.height*4,0),0)/1048576"
F="()=>new Promise(r=>{const a=[];let l=performance.now();const f=()=>{const n=performance.now();a.push(n-l);l=n;a.length<90?requestAnimationFrame(f):r(Math.round(1000/(a.reduce((x,y)=>x+y)/a.length)))};requestAnimationFrame(f)})"
INK="(()=>{const c=$('#sxFx'),d=c.getContext('2d').getImageData(0,0,c.width,c.height).data;let n=0;for(let i=3;i<d.length;i+=16)if(d[i]>200)n++;return n})()"
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[]
    for gf in(2,0):
      c=await b.new_context(viewport={'width':360,'height':647},device_scale_factor=3);await c.add_init_script("localStorage.setItem('lumina-lang','th');localStorage.setItem('lumina-gfx','%d')"%gf);await c.add_init_script(path='/tmp/fake3.js')
      A=await c.new_page();A.on('pageerror',lambda x:e.append(str(x)));await A.goto('http://localhost:8765/dbg.html');await A.wait_for_timeout(800)
      E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
      await A.screenshot(path=f'/tmp/o/t378_{gf}_first.png');await A.wait_for_timeout(13000 if gf==0 else 8000)
      ST="[SXF.size,Math.min(...[...SXF.values()].map(E=>E.f.length)),+(%s).toFixed(1),%s]"%(MB,INK)
      r=await E(ST);T(f'gfx{gf} title full',r[0]==5 and r[1]==19 and r[2]<100 and r[3]>2000,r)
      f=await A.evaluate(F);T(f'gfx{gf} title fps',f>=40,f);await A.screenshot(path=f'/tmp/o/t378_{gf}_title.png')
      await E("(()=>{looks[selSlot]=looks[selSlot]||{c:'rk',hair:HAIR[0],hs:1,ar:9,rf:9};sxScr='sel';sxFit();return 1})()")
      await A.wait_for_timeout(700);r=await E(ST);T(f'gfx{gf} sel starts at once',r[0]==1 and r[1]<30 and r[3]>300,r)
      await A.wait_for_timeout(5000);r=await E(ST);T(f'gfx{gf} sel full',r[0]==1 and r[1]==30 and r[2]<100,r)
      f=await A.evaluate(F);T(f'gfx{gf} sel fps',f>=40,f);await A.screenshot(path=f'/tmp/o/t378_{gf}_sel.png')
      # loop goes round without a jump: difference between neighbour frames, wrap included
      j=await E("(()=>{const L=[];const c=$('#sxFx'),x=c.getContext('2d',{willReadFrequently:true});const E0=[...SXF.values()][0];const op=sxPet;let P=null;const P0=GFX;for(let i=0;i<27;i++){GFX=0;sxLive(E0.z+2400*4+(i<12?i*40:480+(i-12)*128)+5);GFX=P0;const d=x.getImageData(0,0,c.width,c.height).data;let s=0;if(P)for(let k=0;k<d.length;k+=64)s+=Math.abs(d[k]-P[k])+Math.abs(d[k+3]-P[k+3]);if(P)L.push(Math.round(s/1000));P=d;if(i===26&&!window.__w1){window.__w1=1;i=-1;L.length=0}}return L})()")
      T(f'gfx{gf} wrap not worse than a swing',j[-1]<=max(j[:-1]),j)
      await E("(()=>{looks[selSlot]=Object.assign({},looks[selSlot],{c:'wl'});return 1})()");await A.wait_for_timeout(500);r=await E(ST);T(f'gfx{gf} other character replaces',r[0]==1 and r[1]<30,r)
      await E("(()=>{sxScr='new';sxFit();return 1})()");await A.wait_for_timeout(4500);r=await E(ST);T(f'gfx{gf} new',r[0]==1 and r[1]==19 and r[3]>200,r);await A.screenshot(path=f'/tmp/o/t378_{gf}_new.png')
      await A.set_viewport_size({'width':740,'height':360});await A.wait_for_timeout(5000);r=await E(ST);T(f'gfx{gf} turned',r[0]==1 and r[1]==19,r)
      await E("(()=>{$('#start').hidden=true;return 1})()");await A.wait_for_timeout(300);T(f'gfx{gf} freed',await E("SXF.size")==0)
      await c.close()
    T('no errors',not e,e[:2]);await b.close()
  print('PASS' if not bad else 'FAILED',ok,'/',ok+bad)
asyncio.run(m())
