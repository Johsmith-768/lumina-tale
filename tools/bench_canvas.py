"""What is made anew while fighting: python3 tools/bench_canvas.py PAGE [map] [job]. Counts canvases born / resized (MB) and garbage per 12 s window, by caller."""
import asyncio,sys
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
PG=sys.argv[1];MP=sys.argv[2] if len(sys.argv)>2 else'starfall';JB=sys.argv[3] if len(sys.argv)>3 else'rk'
HOOK="""(()=>{const C={};window.CC_=C;const D=Object.getOwnPropertyDescriptor(HTMLCanvasElement.prototype,'width'),H=Object.getOwnPropertyDescriptor(HTMLCanvasElement.prototype,'height');
const who=()=>(new Error().stack.split('\\n').slice(3,12).map(s=>(s.match(/at (?:Object\\.)?([\\w$.]+)/)||[])[1]).filter(x=>x&&!/^(rcv|CV2|set|get|https?|eval)$/.test(x)).slice(0,3).join('<'));
Object.defineProperty(HTMLCanvasElement.prototype,'height',{get:H.get,set(v){const o=H.get.call(this);H.set.call(this,v);if(this.width*v>300*150){const k=who(),q=C[k]=C[k]||[0,0];q[0]++;q[1]+=this.width*v*4/1e6}},configurable:true});
const L=['getImageData','putImageData','createPattern'];for(const n of L){const P=CanvasRenderingContext2D.prototype,f=P[n];P[n]=function(...a){const k=n+':'+who(),q=C[k]=C[k]||[0,0];q[0]++;return f.apply(this,a)}}
window.LT_=[];new PerformanceObserver(l=>{for(const e of l.getEntries())LT_.push(Math.round(e.duration))}).observe({entryTypes:['longtask']})})()"""
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--enable-precise-memory-info']);h.U='http://localhost:8765/%s.html'%PG;e=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=3);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js');await ctx.add_init_script(HOOK)
    A=await page(ctx,e,'A',sv('m',JB,120,'main',[],900000,70,None,{'str':99,'agi':80,'vit':90,'int':90,'dex':80,'luk':20}));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    await E("""(()=>{me.tut=9;overW=()=>false;const js=new Set([me.c]);let c=me.c;for(let i=0;i<4;i++){const p=Object.keys(NEXT).find(k=>[].concat(NEXT[k]).includes(c));if(!p)break;js.add(p);c=p}if(CLS[me.c].base)js.add(CLS[me.c].base);window.SK_=Object.keys(SKL).filter(k=>[].concat(SKL[k].j||SKL[k].c||[]).some(x=>js.has(x)));for(const k of SK_)me.sk[k]=SKL[k].m||SKL[k].mx||10;warp('%s',1300,1300);return SK_.length})()"""%MP)
    await A.wait_for_timeout(6000)
    await E("(()=>{let k=0;window.FT_=setInterval(()=>{me.hp=9e4;me.sp=1e4;me.dead=false;let bst=null,bd=1e9;for(const m of mobs.values())if(!m.dead){const d=Math.hypot(m.x-me.x,m.y-me.y);if(d<bd){bd=d;bst=m}}if(bst)me.at=bst.id;if(k++%4===0)try{useSk(SK_[(k/4|0)%SK_.length])}catch(e){}},250);return 1})()")
    for w in range(4):
      await A.evaluate("()=>{for(const k in CC_)delete CC_[k];LT_.length=0}");await A.wait_for_timeout(12000)
      r=await A.evaluate("()=>[Object.entries(CC_).sort((a,b)=>b[1][1]-a[1][1]||b[1][0]-a[1][0]).slice(0,14).map(x=>x[0]+' x'+x[1][0]+(x[1][1]?' '+x[1][1].toFixed(1)+'MB':'')),LT_.length,Math.max(0,...LT_)]")
      print(f'-- window {w+1}: long tasks {r[1]} max {r[2]}');[print('    ',x) for x in r[0]]
    print(e[:2]);await b.close()
asyncio.run(m())
