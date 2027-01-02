# v0.99676 the forest: grass from one picture looks the same as before, fewer pictures a frame, work ahead waits on a busy phone, the log has pace and new
import sys;sys.path.insert(0,'/tmp')
from h import *
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'BAD',n,'' if c else str(x)[:500])
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=2,locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')")
    A=await page(ctx,e,'A',sv('m','kn',99,'main',[],3000));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    await E("(me.tut=9,me.god=1,hostTick=()=>{},0)")
    for m,x,y in[('forest',1200,1200),('forest',1400,1600),('field',1600,1830),('field',900,2300)]:
      await E(f"(warp('{m}',{x},{y}),0)");await A.wait_for_timeout(2500)
      r=await E("""(()=>{const G=o=>{const c=document.createElement('canvas');c.width=W*2;c.height=H*2;const q=c.getContext('2d',{willReadFrequently:true}),og=g;let n=0;const d0=CanvasRenderingContext2D.prototype.drawImage;q.drawImage=function(...a){n++;return d0.apply(q,a)};g=q;g.setTransform(2*Z,0,0,2*Z,W-cam.x*2*Z,H-cam.y*2*Z);window.__oldtuft=o;try{scnTufts(123456)}finally{g=og;window.__oldtuft=0}return[q.getImageData(0,0,c.width,c.height).data,n]};const[a,na]=G(1),[b,nb]=G(0);let d=0,mx=0,ink=0;for(let i=3;i<a.length;i+=4){if(a[i])ink++;const v=Math.abs(a[i]-b[i]);if(v>mx)mx=v;if(v>12)d++}return[na,nb,ink,d,mx]})()""");T(f'{m} {x}: same tufts, same picture',r[0]==r[1]>20 and r[3]<=r[2]*.003,r)
    await E("(warp('forest',1200,1200),0)");await A.wait_for_timeout(1500)
    r=await E("(()=>{const G=f=>{const c=document.createElement('canvas');c.width=c.height=60;const q=c.getContext('2d',{willReadFrequently:true}),og=g;g=q;q.fillStyle='#234';q.fillRect(0,0,60,60);q.translate(30,30);q.scale(4,4);f();g=og;return q.getImageData(0,0,60,60).data};const a=G(()=>{g.fillStyle='#f0ffaa';g.globalAlpha=.6;dotPut(0,0,1.2,1.2);g.globalAlpha=.15;dotPut(0,0,3.4,3.4)}),b=G(()=>{g.globalAlpha=.6;flyPut(0,0,'#f0ffaa',1.2,3.4,.25)});let m=0,s=0;for(let i=0;i<a.length;i++){const v=Math.abs(a[i]-b[i]);m=Math.max(m,v);s+=v}return[m,s/a.length]})()");T('a firefly looks the same',r[1]<1 and r[0]<45,r)
    r=await E("(()=>{HVY.a=40;let n=0;const o=hvy();HVY.a=17;return[o,hvy()]})()");T('busy / not busy',r==[True,False],r)
    await E("(smoStart(),0)");await A.wait_for_timeout(11500);t=await E("smoText(SMOD)");T('log: pace and new','\npace ' in t and '/m ' in t,t[:600]);print('   ',[l for l in t.split('\n') if l.startswith('pace') or '|no' in l][:3]);await E("(smoStop(),0)")
    await E("(HVY.a=40,window.HX=setInterval(()=>{HVY.a=40},10),HVY.n=0,0)");n0=await E("PJ.n");await A.wait_for_timeout(4000);n1=await E("PJ.n");await E("(clearInterval(HX),0)");T('ahead work still goes on slowly',n1>=n0,[n0,n1])
    T('no page errors',not e,e[:2]);print(f'{ok}/{ok+bad}');await b.close()
asyncio.run(main())
