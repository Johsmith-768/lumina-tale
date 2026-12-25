# v0.9.9916 every armour, cape and pair of boots has its own art: draws without errors, inside the icon box, no two alike, fits the anvil, state of the canvas restored; icon speed
import asyncio,sys
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ok=n=0
    def chk(c,t):
        nonlocal ok,n
        n+=1;ok+=bool(c);print('OK ' if c else 'BAD',t)
    ctx=await b.new_context(viewport={'width':360,'height':648},device_scale_factor=2,locale='th-TH');await ctx.add_init_script(path='/tmp/fake3.js');A=await page(ctx,errs,'A',sv('มะลิ','kn',90,'main',[],100));E=lambda s:A.evaluate("s=>__g['(('+s+'))']",s);await A.wait_for_timeout(1500)
    r=await E("Object.keys(IT).filter(i=>['armor','garment','shoes'].includes(IT[i].sl)&&!GA[i])");chk(not r,'every piece has its own art %s'%r)
    r=await E("Object.keys(GA).filter(i=>!IT[i])");chk(not r,'no art without an item %s'%r)
    r=await E("""(()=>{const bad=[];for(const i in GA){const c=document.createElement('canvas');c.width=c.height=240;const x=c.getContext('2d'),og=g;g=x;x.setTransform(4,0,0,4,120,120);const a=x.getTransform().toString();try{GA[i](0)}catch(e){bad.push(i+' '+e.message)}g=og;if(x.getTransform().toString()!==a||x.globalAlpha!==1||x.globalCompositeOperation!=='source-over')bad.push(i+' state');const d=x.getImageData(0,0,240,240).data;let x0=240,x1=0,y0=240,y1=0;for(let Y=0;Y<240;Y++)for(let X=0;X<240;X++)if(d[(Y*240+X)*4+3]>60){x0=Math.min(x0,X);x1=Math.max(x1,X);y0=Math.min(y0,Y);y1=Math.max(y1,Y)}const L=(120/4-24/1.08)*4;if(x0<L-1||y0<L-1||x1>240-L+1||y1>240-L+1)bad.push(i+' '+[x0,y0,x1,y1].map(v=>Math.round((v-120)/4*10)/10))}return bad})()""");chk(not r,'draws inside the box %s'%r)
    r=await E("""(()=>{const S=[];for(const i in GA){const c=document.createElement('canvas');c.width=c.height=48;c.getContext('2d').drawImage(drawIcon(IT[i],i),0,0,48,48);const d=c.getContext('2d').getImageData(0,0,48,48).data,m=[];for(let k=3;k<d.length;k+=4)m.push(d[k]>120?1:0);S.push([i,m])}const o=[];for(let a=0;a<S.length;a++)for(let b=a+1;b<S.length;b++){let u=0,q=0;for(let k=0;k<2304;k++){u+=S[a][1][k]|S[b][1][k];q+=S[a][1][k]&S[b][1][k]}o.push([+(q/u).toFixed(3),S[a][0],S[b][0]])}return o.sort((a,b)=>b[0]-a[0]).slice(0,5)})()""");print('   most alike outlines',r);chk(r[0][0]<.92,'no two share an outline')
    r=await E("(()=>{const bad=[],c=document.createElement('canvas');c.width=332;c.height=178;const x=c.getContext('2d');for(const i in GA){x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,332,178);x.setTransform(1,0,0,1,166,96);rfArt(x,i,10,5200);const d=x.getImageData(0,0,332,178).data;let e=0;for(let X=0;X<332;X++)if(d[X*4+3]>200)e++;if(e>6)bad.push(i+' '+e)}return bad})()");chk(not r,'fits the anvil at +10 %s'%r)
    r=await E("(()=>{const K=Object.keys(GA),t=performance.now();for(let k=0;k<5;k++)for(const i of K)drawIcon(IT[i],i).getContext('2d').getImageData(0,0,1,1);return (performance.now()-t)/5/K.length})()");chk(r<8,'an icon takes %.2f ms, made once'%r)
    await E("(()=>{me.lv=99;for(const i in GA)addItem(i,1);return 0})()");await A.evaluate("()=>document.querySelector('[data-act=menu]').click()");await A.wait_for_timeout(200);await A.evaluate("()=>{const e=document.querySelector('[data-act=inv],[data-act=bag],[data-act=item]');e&&e.click()}");await A.wait_for_timeout(3500);await A.evaluate("()=>{const e=[...document.querySelectorAll('#dB button')].find(b=>b.textContent.trim()==='อุปกรณ์');e&&e.click()}");await A.wait_for_timeout(400);await A.evaluate("()=>{const e=document.querySelector('#dB');for(let x=e;x;x=x.parentElement)x.scrollTop=430}");await A.wait_for_timeout(300);await A.screenshot(path='/tmp/t359.png')
    chk(not errs,'no page errors %s'%errs[:2]);print('%d/%d'%(ok,n));await b.close()
asyncio.run(m())
