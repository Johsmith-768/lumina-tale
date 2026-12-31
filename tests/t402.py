# v0.99603 big monsters: pictures in steps, ahead of time; same picture as made in one go; nothing long when the mini boss turns up
import asyncio,sys
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ok=n=0
    def T(t,c,x=''):
      nonlocal ok,n;n+=1;ok+=bool(c);print('OK  ' if c else 'FAIL',t,'' if c else x)
    ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=3,locale='th-TH',has_touch=True,is_mobile=True);await ctx.add_init_script("localStorage.setItem('lumina-lang','th')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,e,'A',sv('ลูน่า','rk',120,'main',[],900000,42));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);await E("(me.tut=9,me.god=1,window.__noent=0,0)");await A.wait_for_timeout(1000)
    r=await E("(()=>{const o=[];for(let i=0;i<MT.length;i++){const T=MT[i];if(!T||!mobBig(T))continue;const px=()=>{const s=MSPR.get(i*16),c=s.c;return[c.width,c.height,c.getContext('2d').getImageData(0,0,c.width,c.height).data]};MSPR.clear();SPB=9;MKN=0;const R0=Math.random;Math.random=()=>.5;const a=(mobSprite(T,i,0),px());MSPR.clear();BGJ=null;let k=0,mx=0;for(;;){const t=performance.now(),d=bigStep(['b',i,0,0]);mx=Math.max(mx,performance.now()-t);k++;if(d||k>30)break}const b=px();Math.random=R0;let df=0;if(a[0]===b[0]&&a[1]===b[1])for(let j=0;j<a[2].length;j++)df=Math.max(df,Math.abs(a[2][j]-b[2][j]));else df=999;o.push([T.n,df,k,Math.round(mx)])}MSPR.clear();BWS.clear();BWQ.length=0;return o})()")
    T('every boss and mini boss: same picture, in steps',len(r)>20 and all(x[1]==0 and x[2]>5 for x in r),[x for x in r if x[1] or x[2]<6]);print('  ',len(r),'big ones, longest step ms',max(x[3] for x in r))
    await E("(warping=false,warp('mushwood',900,900),0)");await A.wait_for_timeout(9000)
    r=await E("[MINI.mushwood.t,[...Array(MFR).keys()].filter(q=>MSPR.has(MINI.mushwood.t*16+q)).length,BWQ.length]");T('mushroom forest: the mini boss is ready long before it comes',r[1]==10,r)
    await E("(()=>{window.MM_=0;const f=mobMake;mobMake=function(T,ti){if(ti===MINI.mushwood.t)MM_++;return f.apply(this,arguments)};const m=spawnMob(MINI.mushwood.t,me.x+90,me.y);return 0})()");await A.wait_for_timeout(1500);T('when it comes no picture of it is made',await A.evaluate('MM_')==0,await A.evaluate('MM_'));await A.screenshot(path='/tmp/t402.png')
    # a big one nobody expected: one picture at once, the others step by step
    await E("(()=>{const i=MT.findIndex(T=>T&&T.boss&&!T.minion&&!MSPR.has(MT.indexOf(T)*16));window.BI_=i;spawnMob(i,me.x-100,me.y);return 0})()");await A.wait_for_timeout(700);a=await E("[...Array(MFR).keys()].filter(q=>MSPR.has(BI_*16+q)).length");await A.wait_for_timeout(9000);c=await E("[...Array(MFR).keys()].filter(q=>MSPR.has(BI_*16+q)).length");T('an unexpected boss: first one, then all',a>=1 and c==10,[a,c])
    T('no page errors',not e,e[:2]);print(f'{ok}/{n}');await b.close()
asyncio.run(m())
