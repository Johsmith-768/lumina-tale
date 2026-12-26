# v0.9.9939 fights: the hunter's pictures are whole and made ahead of the hunt; damage numbers are copied pictures that look like the drawn text
import asyncio,sys
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'FAIL',n,x)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[]
    for gf in(2,0):
      ctx=await b.new_context(viewport={'width':360,'height':648},device_scale_factor=3);await ctx.add_init_script("localStorage.setItem('lumina-gfx','%d')"%gf);await ctx.add_init_script(path='/tmp/fake3.js')
      A=await page(ctx,e,'A',sv('m','rk',120,'main',[],900000,70));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
      await E("(me.tut=9,me.god=1,setMap('volcano'),me.x=me.tx=1500,me.y=me.ty=1500,0)");await A.wait_for_timeout(2500)
      r=await E("""(()=>{let cut=[],n=0,ink=1e9;for(const k of AHO)for(let i=0;i<AHF[k].length;i++){const s=ahMake(k,i),w=s.c.width,H=s.c.height,d=s.c.getContext('2d').getImageData(0,0,w,H).data;let q=0,c=0;for(let y=0;y<H;y++)for(let x=0;x<w;x++){const a=d[(y*w+x)*4+3];if(a>40){c++;if(x<1||y<1||x>=w-1||y>=H-1)q++}}if(q)cut.push(k+i+':'+q);ink=Math.min(ink,c);n++}AHC.clear();return[n,cut,ink]})()""")
      T(f'gfx{gf} 37 pictures, none cut',r[0]==37 and not r[1] and r[2]>3000,r)
      if gf==2:
        await E("(()=>{window.PK_=0;const f=ahMake;ahMake=function(k,i){PK_=Math.max(PK_,1);return f(k,i)};const r=R;AH.chk=0;me.eq.armor&&0;ahElig=()=>true;AH.pre=now()+34500;return 1})()")
        await A.wait_for_timeout(9000);r=await E("[AH.s,AHC.size]");T('quiet time: made one by one, nothing shown',r[0]==0 and 7<=r[1]<=12,r)
        await A.wait_for_timeout(26500);r=await E("[AH.s,AH.pre,AHC.size]");T('then the warning, all pictures ready',r[0]==1 and r[1]==0 and r[2]>=36,r)
        await A.wait_for_timeout(1500);n0=await E("AHC.size");await E("(window.MK_=0,(()=>{const f=ahMake;ahMake=function(k,i){MK_++;return f(k,i)}})(),AH.t=now(),0)");await A.wait_for_timeout(6000);r=await E("[AH.s,MK_]");T('no picture made during the hunt',r[0]==2 and r[1]<=1,r)
        await A.screenshot(path='/tmp/o/t381_hunt.png');await E("(ahEnd('x'),AH.pre=now()+99999,0)");T('decided but not eligible any more: no hunt',await E("(()=>{ahElig=()=>false;AH.pre=now()-1;AH.dd=null;ahTick(.03);return AH.s===0&&AH.pre===0})()"))
      # numbers: copy against drawn text
      r=await E("""(()=>{const K=DPR*Z,go=(f)=>{main.save();main.setTransform(1,0,0,1,0,0);main.globalAlpha=1;main.fillStyle='#5a6a8a';main.fillRect(0,0,300,160);main.setTransform(K,0,0,K,150,100);g=main;f();main.restore();return main.getImageData(0,0,300,160).data};const o=[];for(const[s,c,px]of[['12,345','#fff',17],['1,234,567','#ffb43a',23],['พลาด','#cfd6e6',17],['รวม','#ffe3a8',11]]){const lw=px===11?3:4,a=go(()=>{g.font=`600 ${px}px Mitr,sans-serif`;g.textAlign='center';g.lineWidth=lw;g.strokeStyle='rgba(20,10,10,.9)';g.strokeText(s,0,0);g.fillStyle=c;g.fillText(s,0,0)}),b=go(()=>numPut(s,c,px,lw,0,0,1));let q=0,n=0;for(let i=0;i<a.length;i+=4){const d=(Math.abs(a[i]-b[i])+Math.abs(a[i+1]-b[i+1])+Math.abs(a[i+2]-b[i+2]))/3;if(a[i]!==90||b[i]!==90){n++;q+=d}}o.push([s,n,+(q/n).toFixed(1)])}return o})()""")
      T(f'gfx{gf} numbers look the same',all(x[1]>100 and x[2]<26 for x in r),r)
      r=await E("(()=>{for(let i=0;i<300;i++){num(me.x,me.y,i*7,'#fff');if(i%9==0)draw0()}glyWarm();return[NUMC.size,nums.length,GLYW]})()");T(f'gfx{gf} number store bounded, signs known',r[0]<=72 and r[2]==1,r)
      await E("(()=>{nums.length=0;num(me.x-60,me.y-70,'12,345','#fff',1);num(me.x+60,me.y-70,'98,765','#ffe14a',1.35,0,{b:1,tag:'คริ!',tc:'#ffd'});return 1})()");await A.wait_for_timeout(250);await A.screenshot(path=f'/tmp/o/t381_num{gf}.png')
      await ctx.close()
    T('no errors',not e,e[:3]);await b.close()
  print('PASS' if not bad else 'FAILED',ok,'/',ok+bad)
asyncio.run(m())
