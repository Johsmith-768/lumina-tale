# v0.99602 one new picture a frame, townspeople ahead, one set of poses for bright and dark, light holes as before
import asyncio,sys
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ok=n=0
    def T(t,c,x=''):
      nonlocal ok,n;n+=1;ok+=bool(c);print('OK  ' if c else 'FAIL',t,'' if c else x)
    ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=2,locale='th-TH',has_touch=True,is_mobile=True);await ctx.add_init_script("localStorage.setItem('lumina-lang','th')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,e,'A',sv('ลูน่า','rk',120,'main',[],900000,42));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    await E("(window.__noent=0,0)")
    await E("""(()=>{me.tut=9;window.CT_=[];let c=0,dp=0;const d0=draw0,m0=drawMobRaw,n0=drawChar;const h0=hRend0;let mk=0;const ms=MSPR.set.bind(MSPR);MSPR.set=(k,v)=>{mk++;return ms(k,v)};hRend0=function(cv,q,w){if(w>60)mk++;return h0.apply(this,arguments)};const f0=npcFrame;npcFrame=function(n,i){const a=NPCC[n.k]?NPCC[n.k].fr.filter(Boolean).length:0,r=f0.apply(this,arguments);if(NPCC[n.k]&&NPCC[n.k].fr.filter(Boolean).length>a)mk++;return r};draw0=function(){mk=0;const on=ENT.on;const r=d0.apply(this,arguments);if(!on)CT_.push(mk);return r};return 0})()""")
    await E("(warp('forest',1200,1200),0)");await A.wait_for_timeout(4000);await A.evaluate('CT_.length=0');await A.wait_for_timeout(4000);await E("(warping=false,warp('field',1600,1700),0)");await A.wait_for_timeout(7000)
    r=await A.evaluate("()=>[CT_.length,Math.max(...CT_),CT_.filter(x=>x>1).length,CT_.filter(x=>x).length]");T('new pictures: seldom two in one frame',r[0]>100 and r[2]<=max(3,r[0]*.03),r);print('  frames, most, two or more, one or more',r)
    r=await E("NPC.filter(n=>Math.hypot(n.x-me.x,n.y-me.y)<450).map(n=>NPCC[n.k]?NPCC[n.k].fr.filter(Boolean).length:0)");T('townspeople near me are complete',len(r)>2 and min(r)>=6,r)
    r=await E("(()=>{const k0=HFS.size;const o=meOpts();o.name=me.n;const k=LK;LK=0;const a=hStore(me.c,o,4e6,DPR*Z,false,false,-1,true,me.n);LK=.7;const c=hStore(me.c,Object.assign({},o),4e6,DPR*Z,false,false,-1,true,me.n);LK=k;return[a===c,Array.isArray(a.em)]})()");T('bright and dark share the picture',r==[True,True],r)
    r=await E("(()=>{const Q=(f)=>{const c=document.createElement('canvas');c.width=c.height=120;const q=c.getContext('2d',{willReadFrequently:true});q.fillStyle='#000';q.fillRect(0,0,120,120);q.globalCompositeOperation='destination-out';f(q);return q.getImageData(0,0,120,120).data};const a=Q(q=>{const g=q.createRadialGradient(60,60,0,60,60,50);g.addColorStop(0,'rgba(0,0,0,.85)');g.addColorStop(.6,'rgba(0,0,0,.51)');g.addColorStop(1,'rgba(0,0,0,0)');q.fillStyle=g;q.fillRect(10,10,100,100)}),b=Q(q=>{q.globalAlpha=.85;q.drawImage(dkHole(),10,10,100,100)});let m=0;for(let i=3;i<a.length;i+=4)m=Math.max(m,Math.abs(a[i]-b[i]));return m})()");T('light holes look the same',r<=6,r)
    await E("(me.x=me.tx=TOWN.x,me.y=me.ty=TOWN.y,me.at=0,0)");await A.wait_for_timeout(40000);r=await E("[...BWS].filter(k=>k[0]==='M').length");T('standing in town: monsters next door are prepared',r>=1,r)
    T('no page errors',not e,e[:2]);print(f'{ok}/{n}');await b.close()
asyncio.run(m())
