"""Pictures drawn on the screen every frame straight from main memory (willReadFrequently canvases: each may be uploaded to the graphics chip again and again).
python3 tools/mainmem.py PAGE  -> per map: size, draws in 3 s, who drew it"""
import asyncio,sys
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
HOOK="""(()=>{window.MM_=new Map();window.MO_=0;const P=CanvasRenderingContext2D.prototype,f=P.drawImage;let id=0;const ga=P.getContextAttributes||null;
const gc=HTMLCanvasElement.prototype.getContext;HTMLCanvasElement.prototype.getContext=function(k,o){if(k==='2d'&&o&&o.willReadFrequently&&!this._x2)this._mm=++id;if(k==='2d')this._x2=1;return gc.apply(this,arguments)};
P.drawImage=function(s){if(MO_&&s&&s._mm&&!this.canvas._mm&&s.width*s.height>2000){let r=MM_.get(s);if(!r)MM_.set(s,r=[0,s.width+'x'+s.height,(new Error).stack.split('\\n').slice(2,7).map(x=>(x.trim().match(/^at (?:Object\\.|Array\\.)?([\\w$.]+)/)||[])[1]||'?').join('<'),this.canvas.id||this.canvas.width+'']);r[0]++}return f.apply(this,arguments)}})()"""
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();h.U='http://localhost:8765/%s.html'%sys.argv[1];e=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=3);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js');await ctx.add_init_script(HOOK)
    A=await page(ctx,e,'A',sv('m','rk',120,'main',[],900000,70,{'basic':9,'aid':1,'hsp':10,'bb':10}));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);await E("(me.tut=9,me.god=1,0)")
    for mp,pos in(('field',"MAPS.field.town.x,MAPS.field.town.y+150"),('field','1600,2900'),('starfall','1300,1300'),('mfactory','1300,1300'),('dungeon','1300,1300'),('mushwood','1300,1300'),('volcano','1300,1300'),('abyss','1300,1300'),('cathedral','1300,1300'),('desert','1300,1300'),('peak','900,1290')):
      await E("(warp('%s',%s),0)"%(mp,pos));await A.wait_for_timeout(4500)
      await E("(()=>{const m=[...mobs.values()].filter(m=>!m.dead)[0];if(m){me.x=me.tx=m.x-60;me.y=me.ty=m.y;me.at=m.id;me.sp=9e3;me.hp=9e4;try{useSk('bb')}catch(e){}}return 0})()")
      await A.wait_for_timeout(1500);r=await A.evaluate("async()=>{MM_.clear();MO_=1;await new Promise(r=>setTimeout(r,3000));MO_=0;return[...MM_.values()].sort((a,b)=>b[0]-a[0]).slice(0,12)}")
      print('==',mp,len(r));[print('   ',x) for x in r]
    print(e[:2]);await b.close()
asyncio.run(m())
