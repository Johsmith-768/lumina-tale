import sys;sys.path.insert(0,'/tmp')
import h
from h import *
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for name in('old','dbg','old','dbg'):
      h.U=f'http://localhost:8765/{name}.html';e=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=2,locale='th-TH');P=await ctx.new_page()
      await P.add_init_script("localStorage.setItem('lumina-gfx','2');localStorage.setItem('lumina-online-v2',"+json.dumps(sv('m','kn',60,'main',[],3000))+")")
      await P.add_init_script("window.__duskT=0;window.LF=[];let l=0;const f=t=>{if(l)LF.push([t-l,t]);l=t;requestAnimationFrame(f)};requestAnimationFrame(f)")
      c=await ctx.new_cdp_session(P);await P.goto(h.U);await c.send('Emulation.setCPUThrottlingRate',{'rate':4});await P.wait_for_timeout(1500);await P.click('#sxTitle');await P.wait_for_timeout(7000)
      await P.click('#bEnter');await P.click('[data-sx=lcode]');await P.fill('#lbCode','main');await P.evaluate("LF.length=0");await P.click('[data-sx=lcodego]');await P.wait_for_timeout(9000)
      r=await P.evaluate("LF.map(x=>Math.round(x[0]))");print(name,'start: longest',sorted(r,reverse=True)[:6],'over 100ms',sum(x>100 for x in r))
      await P.evaluate("s=>__g[s]","(me.tut=9,closeDlg(),0)");await P.evaluate("LF.length=0")
      # a walk round the whole village, teleport in steps of 6
      r=await P.evaluate("s=>__g[s]","""(async()=>{const Q=[[1600,1760],[1870,1830],[1870,1380],[1600,1370],[1330,1380],[1330,1830],[1600,1830],[1600,2200],[2150,2200],[2150,1620]];me.x=me.tx=Q[0][0];me.y=me.ty=Q[0][1];me.god=1;for(let i=1;i<Q.length;i++){let[a,b]=Q[i];for(;;){const dx=a-me.x,dy=b-me.y,d=Math.hypot(dx,dy);if(d<9)break;me.x+=dx/d*8;me.y+=dy/d*8;me.tx=me.x;me.ty=me.y;await new Promise(r=>requestAnimationFrame(r))}}const L=LF.map(x=>Math.round(x[0])).sort((a,b)=>b-a);return[L.length,L.slice(0,8),L[L.length>>1],L.filter(x=>x>80).length]})()""");print('   walk: frames, longest, middle, over 80ms',r,e[:1]);await ctx.close()
    await b.close()
asyncio.run(main())
