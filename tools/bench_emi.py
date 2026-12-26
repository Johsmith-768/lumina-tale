"""Night glow of a crowd, paced as at 60 FPS: python3 tools/bench_emi.py PAGE... (the pages in /tmp/srv)
The clock given to emiPass moves 16.7 ms per call, so pictures kept for 110 ms live ~7 frames as on a phone, not 1-2 as on this slow machine."""
import asyncio,sys
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for rnd in range(2):
     for v in sys.argv[1:]:
      h.U='http://localhost:8765/%s.html'%v;e=[];ctx=await b.new_context(viewport={'width':360,'height':648},device_scale_factor=2);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2');window.__duskT=1");await ctx.add_init_script(path='/tmp/fake3.js')
      A=await page(ctx,e,'A',sv('m','rk',120,'main',[],900000,70));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
      await E("""(()=>{me.tut=9;me.x=me.tx=TOWN.x;me.y=me.ty=TOWN.y+190;const C=['rk','kn','pr','wz','hu','as'],wk=Object.keys(WEV);for(let i=0;i<16;i++){const c=C[i%6],pr={n:'เพื่อน'+i,c,lv:60+i,hr:i%6,hs:i%5,wr:i%2?10:0,ar:i%3===0?8:0,wt:DEFW[c]||'sword',ey:i%4==3?'':wk[i%wk.length],hp:80,mhp:100,x:TOWN.x+(i%4-1.5)*80,y:TOWN.y+60+(i/4|0)*85};others.set('zz'+i+'abcdef',{p:pr,by:null,lu:now()+1e9,rx:pr.x,ry:pr.y,s:{},f:1,wk:i,bub:'',bt:0,atkA:0,shout:null,emo:'',et:0})}return 1})()""")
      await A.wait_for_timeout(5000)
      r=await E("""(()=>{try{draw(now());let Q=null;/* catch the queue as draw() fills it */
 const got=[];EMQ.push=function(...a){got.push(...a);return Array.prototype.push.apply(this,a)};draw(now());delete EMQ.push;Q=got;
 const px=()=>cv.getContext('2d').getImageData(0,0,1,1);const kinds={};for(const q of Q)kinds[q.k]=(kinds[q.k]||0)+1;let t=now();px();const a=performance.now();for(let i=0;i<60;i++){EMQ.length=0;for(const q of Q)Array.prototype.push.call(EMQ,q);t+=16.7;emiPass(t);px()}const all=(performance.now()-a)/60;let js=0;for(let i=0;i<60;i++){EMQ.length=0;for(const q of Q)Array.prototype.push.call(EMQ,q);t+=16.7;const a=performance.now();emiPass(t);js+=performance.now()-a;px()}js=+(js/60).toFixed(2);const by={};for(const K of Object.keys(kinds)){const Z=Q.filter(q=>q.k===K||(K==='wing'&&q.k==='body'));const a=performance.now();for(let i=0;i<30;i++){EMQ.length=0;for(const q of Z)Array.prototype.push.call(EMQ,q);t+=16.7;emiPass(t);px()}by[K]=+((performance.now()-a)/30).toFixed(1)}return JSON.stringify({n:Q.length,kinds,js,by,ms:+all.toFixed(2),DRS})}catch(x){return String(x.stack)}})()""")
      print(v,r,e[:1],flush=True);await ctx.close()
    await b.close()
asyncio.run(m())
