# v0.9.9933 entering maps and changing gear: the cover opens when the pictures near you are ready and always opens; the ground of the last maps is kept; own pictures are made one at a time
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
    e=[];ctx=await b.new_context(viewport={'width':360,'height':648},device_scale_factor=2);await ctx.add_init_script("window.__noent=0;localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,e,'A',sv('m','rk',120,'main',[],900000,70));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    await A.wait_for_timeout(1500);T('in the game the cover is open',await E("[ENT.on,fadeEl.style.opacity]")==[0,'0'])
    await E("(me.tut=9,0)")
    for mp in('forest','starfall','desert','field'):
      r=await E("""(async()=>{const a=MAPS['%s'].arrive,t=performance.now();me.hp=9e4;await warp('%s',a.x,a.y);const on=ENT.on,op=getComputedStyle(fadeEl).opacity;while(ENT.on)await new Promise(r=>setTimeout(r,10));const d=Math.round(performance.now()-t),near=[...mobs.values()].filter(m=>Math.hypot(m.rx-me.x,m.ry-me.y)<500).map(m=>m.t);await new Promise(r=>setTimeout(r,450));return[on,+op,d,MAP.id,getComputedStyle(fadeEl).opacity,[...new Set(near)].length,near.filter(t=>![0,1,2,3].some(q=>MSPR.has(t*16+q))).length]})()"""%(mp,mp))
      T('enter '+mp,r[0]==1 and r[1]>.9 and r[2]<1700 and r[3]==mp and r[4]=='0' and r[6]==0,r)
    r=await E("""(()=>{const g0=grdTile;let n=0;grdTile=function(){n++;return g0.apply(null,arguments)};const a=MAPS.starfall.theme;const l=GRDS.length;grdPat(GRDS[0].th);const same=n;grdTile=g0;return[l,same,l<=GRDN]})()""");T('ground kept, not painted again',r[0]>=2 and r[1]==0 and r[2],r)
    # a cover that gets no frames opens by itself
    r=await E("(async()=>{const k=entTick;entTick=()=>{};fadeEl.style.opacity='1';entBegin();await new Promise(r=>setTimeout(r,1900));entTick=k;return[ENT.on,fadeEl.style.opacity]})()");T('opens by itself without frames',r==[0,'0'],r)
    # new gear
    r=await E("""(async()=>{const o=Object.keys(IT),f=q=>o.filter(k=>q(IT[k])&&canJob(IT[k],me.c)&&(IT[k].lv||0)<=120).slice(-1)[0];let mx=0,per=0,l=HFN,made=0;const d0=draw0;draw0=function(){const n=HFN;try{return d0()}finally{per=HFN-n;made+=per;mx=Math.max(mx,per)}};for(const k of[f(I=>I.wt==='sword'),f(I=>I.sl==='armor'),f(I=>I.sl==='wing')]){const x={u:'q'+Math.random(),id:k,n:1,q:1,r:10};me.inv.push(x);equip(x)}const t=performance.now();await new Promise(r=>setTimeout(r,5000));draw0=d0;return[mx,made,HMF&&!HMF.gone,Math.round(5000/Math.max(1,made))]})()""");T('one new picture of me a frame, not every frame',r and r[0]<=1 and r[1]>8 and r[3]>=45,r)
    # look changes at once: the picture shown belongs to the new look
    r=await E("(async()=>{const k=HMK;unequip&&0;me.eq.wing=null;me.hr=(me.hr+1)%6;await new Promise(r=>setTimeout(r,400));return HMK!==k})()");T('a new look shows at once',r is True,r)
    T('no errors',not e,e[:2]);await b.close()
  print('PASS' if not bad else 'FAILED',ok,'/',ok+bad)
asyncio.run(m())
