# v0.9.9929 very slow drawing: sharpness steps down by itself, saving mode for this visit only; map edges have no hole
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
    e=[];ctx=await b.new_context(viewport={'width':360,'height':648},device_scale_factor=2);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,e,'A',sv('m','kn',99,'main',[],3000));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    await E("(me.tut=9,setInterval(()=>mobs.clear(),30),0)")
    # (with the screen shaking the offset is random, so there only pure magenta is counted)
    # edges: paint the old picture magenta, then green, draw the same frozen frame on top; anything that differs was left unpainted
    maps=['field','desert','volcano','canyon','starfall','abyss','tower','dungeon','cathedral','icecastle']
    for mp in maps:
      await E("(setMap('%s'),0)"%mp);await A.wait_for_timeout(1300)
      r=await E("""(()=>{const pn=performance.now.bind(performance),dn=Date.now,mr=Math.random,t=pn(),d=dn(),out={};const one=c=>{main.setTransform(1,0,0,1,0,0);main.globalAlpha=1;main.fillStyle=c;main.fillRect(0,0,cv.width,cv.height);let s=7;Math.random=()=>(s=s*16807%2147483647)/2147483647;draw0();g=main;return main.getImageData(0,0,cv.width,cv.height).data};
       try{performance.now=()=>t;Date.now=()=>d;const lg=logic;logic=()=>{};try{for(const[n,x,y]of[['in',WS/2,WS/3],['near',150,WS/2],['l',20,WS/2],['r',WS-20,WS/2],['t',WS/3,20],['b',WS/3,WS-20],['lt',20,20],['rt',WS-20,20],['lb',20,WS-20],['rb',WS-20,WS-20]]){for(const s of[0,30]){me.x=me.tx=cam.x=x;me.y=me.ty=y;cam.y=y-26;const k=shake,ak=AMB.shk;AMB.shk=1;shake=s;one('#000');shake=s;const a=one('#ff00ff');shake=s;const b=one('#00ff00');shake=k;AMB.shk=ak;let q=0;for(let i=0;i<a.length;i+=4)if(s?(a[i]>225&&a[i+1]<30&&a[i+2]>225):(Math.abs(a[i+1]-b[i+1])>40&&Math.abs(a[i]-b[i])>40))q++;if(q)out[n+s]=q}}}finally{logic=lg}}finally{performance.now=pn;Date.now=dn;Math.random=mr}return out})()""")
      T('no hole at the edges of '+mp,not r,r)
    # a very slow phone
    await E("(setMap('starfall'),0)");await A.wait_for_timeout(9000)
    await E("(window.__bz=setInterval(()=>{},1e6),window.__on=1,(function f(){if(!window.__on)return;const t=performance.now();while(performance.now()-t<280);requestAnimationFrame(f)})(),window.__to=[],(o=>{toast=function(s){__to.push(s);return o.apply(this,arguments)}})(toast),0)")
    await A.wait_for_timeout(7000);r=await E("[DRS,DPR,NOGLW,GFX]");T('lowest sharpness within 7 s',r[0]==.5 and r[1]==1 and r[2]==1,r)
    await A.wait_for_timeout(9000);r=await E("[GFX,localStorage.getItem('lumina-gfx'),__to.filter(s=>s.includes('🐢')).length]");T('saving mode once, own setting kept',r==[0,'2',1],r)
    await A.wait_for_timeout(7000);T('told only once',await E("__to.filter(s=>s.includes('🐢')).length")==1)
    await E("(window.__on=0,0)");await A.wait_for_timeout(3000);T('game runs on',await E("GFX===0&&DRS<=1&&!!me"))
    T('no errors',not e,e[:2]);await b.close()
  print('PASS' if not bad else 'FAILED',ok,'/',ok+bad)
asyncio.run(m())
