# new pictures the graphics chip gets while walking straight across a map (first use of a picture, or used again after it was drawn on): python3 tools/bench_upload.py PAGE map,map [seconds]
import asyncio,sys
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
IN="""(()=>{const P=CanvasRenderingContext2D.prototype,V=new WeakMap(),S=new WeakMap();window.UP_=null;for(const k of['fill','stroke','fillRect','clearRect','fillText','strokeText','putImageData']){const f=P[k];P[k]=function(){if(this.canvas!==window.CV_)V.set(this.canvas,(V.get(this.canvas)||0)+1);return f.apply(this,arguments)}}
const d=P.drawImage;P.drawImage=function(s){const me=this.canvas;if(me!==window.CV_)V.set(me,(V.get(me)||0)+1);else if(window.UP_&&(s.getContext||(window.ImageBitmap&&s instanceof ImageBitmap))){const v=V.get(s)||0;if(S.get(s)!==v){const nw=!S.has(s);S.set(s,v);const L=(new Error().stack||'').split('\\n').slice(2,5).map(x=>(x.match(/at (\\S+)/)||[])[1]);UP_.push([performance.now(),s.width*s.height,(nw?'':'again ')+L.join('<')])}}return d.apply(this,arguments)}})()"""
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();h.U='http://localhost:8765/%s.html'%sys.argv[1];SEC=int(sys.argv[3]) if len(sys.argv)>3 else 15
    for mp in sys.argv[2].split(','):
      e=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=3,has_touch=True,is_mobile=True,locale='th-TH');await ctx.add_init_script(IN);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
      A=await page(ctx,e,'A',sv('m','rk',120,'main',[],900000,70));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
      await E("(()=>{me.tut=9;me.god=1;window.CV_=cv;setMap('%s');me.x=me.tx=WS*.2;me.y=me.ty=WS*.3;return 0})()"%mp);await A.wait_for_timeout(5000)
      await E("(()=>{window.UP_=[];let k=0;const Q=[[.8,.3],[.8,.7],[.2,.7],[.2,.3]];window.WI_=setInterval(()=>{const q=Q[k%4];me.hp=9e4;me.at=0;me.tx=WS*q[0];me.ty=WS*q[1];if(Math.hypot(me.x-me.tx,me.y-me.ty)<40)k++},200);return 0})()");await A.wait_for_timeout(SEC*1000)
      r=await A.evaluate("""()=>{const U=UP_,T={},n=U.length;let px=0;for(const u of U){const q=T[u[2]]=T[u[2]]||[0,0,0];q[0]++;q[1]+=u[1];q[2]=Math.max(q[2],u[1]);px+=u[1]}const big=U.filter(u=>u[1]>3e5).length;return{n,mp:px/1e6,big,top:Object.entries(T).sort((a,b)=>b[1][1]-a[1][1]).slice(0,9).map(([k,v])=>[k,v[0],+(v[1]/1e6).toFixed(1),+(v[2]/1e6).toFixed(2)])}}""")
      print(mp,'dpr',await E("DPR+' z '+Z.toFixed(2)"),'| pictures/s',round(r['n']/SEC,1),'| million px/s',round(r['mp']/SEC,2),'| over .3 Mpx',r['big'],e[:1]);[print('    ',t) for t in r['top']];await ctx.close()
    await b.close()
asyncio.run(m())
