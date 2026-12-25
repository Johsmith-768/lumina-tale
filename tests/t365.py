# v0.9.9922 art rule: icons, characters, wings with one thin outer line; shield with a heart; cost of the new drawing
import asyncio,sys,base64
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'FAIL',n,x)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':360,'height':700},device_scale_factor=3,locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-lang','th');localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,e,'A',sv('มะลิ','kn',90,'main',[],3000));await A.wait_for_timeout(1500);E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    r=await E("""(()=>{const R={n:0,bad:[],blank:[],dark:[],ms:0};const t0=performance.now();for(const k in IT){const I=IT[k];const old=g;let c;try{c=drawIcon(I,k,2)}catch(x){R.bad.push(k+x);continue}if(g!==old)R.bad.push('g '+k);R.n++;c.__k=k;const d=c.getContext('2d').getImageData(0,0,96,96).data;let a=0,s=0;for(let i=3;i<d.length;i+=4)if(d[i]>200){a++;if(d[i-3]+d[i-2]+d[i-1]<60)s++}if(a<60)R.blank.push(k);if(s/a>.72)R.dark.push(k+' '+(s/a).toFixed(2))}R.ms=(performance.now()-t0)/R.n;return R})()""")
    T('every icon draws, nothing left behind',not r['bad'],r['bad'][:3]);T('no empty icon',not r['blank'],r['blank'][:5]);T('no icon turned into a black blob',len(r['dark'])==0,r['dark'][:8]);T('cost of one icon',r['ms']<14,'%.1f ms (with reading back)'%r['ms'])
    q=await E("(()=>{const o={k:Object.keys(MATI),no:[],same:[]},H=new Map();for(const k in IT){const I=IT[k];if(I.ic!=='gem')continue;if(MATI[k]&&!I.n)o.no.push(k);if(!MATI[k]&&!ICV[k]&&!GA[k])o.no.push(k);const d=drawIcon(I,k,1).getContext('2d').getImageData(0,0,48,48).data;let h='';for(let i=3;i<d.length;i+=16)h+=d[i]>120?1:0;if(H.has(h)&&(MATI[k]||MATI[H.get(h)]))o.same.push(k+'='+H.get(h));H.set(h,k)}for(const k of o.k)if(!IT[k])o.no.push('no item '+k);o.n=o.k.length;return o})()")
    T('23 materials, each with a shape of its own',q['n']==23 and not q['no'] and not q['same'],(q['n'],q['no'],q['same']))
    await E("(me.inv=[],Object.keys(MATI).forEach(k=>addItem(k,3)),0)");await E("(me.x=me.tx=TOWN.x,invUI(),0)");await A.wait_for_timeout(900);await A.screenshot(path='/tmp/o/au/inv.png');await A.keyboard.press('Escape')
    s=await E("(()=>{const c=drawIcon(IT.bshield,'bshield',6),x=c.getContext('2d');const q=(a,b)=>[...x.getImageData(a*6,b*6,1,1).data];return[q(24,25),q(24,12),q(24,38)]})()")
    T('shield: heart in the middle, no red bar at top and bottom',s[0][0]>150 and s[0][1]<110 and all(not(v[0]>150 and v[1]<90) for v in s[1:]),s)
    w=await E("(()=>{const o={};for(const k in WNG){SFCB=9;const c=wingFrame(k,WNG[k],1,false,3),d=c.getContext('2d').getImageData(0,0,c.width,c.height).data;let n=0;for(let i=0;i<d.length;i+=4)if(d[i+3]>150&&d[i]+d[i+1]+d[i+2]<110)n++;o[k]=n}return o})()")
    T('every wing has a dark outer line',all(v>250 for v in w.values()),w)
    await E("(gUser=true,me.tut=9,window.__duskT=0,me.x=me.tx=TOWN.x+40,me.y=me.ty=TOWN.y+90,0)");await A.wait_for_timeout(1500)
    for i,k in enumerate(['wseraph','wphoenix','wprism','wfrost']):
        ev=await E("Object.keys(IT).filter(k=>IT[k].ic==='pwing')")
    for i,k in enumerate(ev[:6]):
        await E("(me.inv=[],me.eq={},equip(addItem('%s',1)),0)"%k);await A.wait_for_timeout(900);await A.screenshot(path='/tmp/o/au/w%d.png'%i,clip={'x':90,'y':240,'width':180,'height':200})
    f=await A.evaluate("()=>new Promise(r=>{let n=0,t=performance.now();const q=()=>{if(++n>60)r((performance.now()-t)/60);else requestAnimationFrame(q)};requestAnimationFrame(q)})");print('frame',round(f,1),'ms')
    T('no errors',not e,e[:2]);await b.close()
  print('PASS' if not bad else 'FAILED',ok,'/',ok+bad)
asyncio.run(m())
