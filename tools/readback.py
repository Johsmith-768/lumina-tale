"""Who reads pictures back from the graphics chip while playing? (each such read waits until the chip has finished everything) : python3 tools/readback.py PAGE
Counts getImageData / toDataURL on canvases that are NOT made with willReadFrequently and are big enough to live on the chip, by caller."""
import asyncio,sys
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();h.U='http://localhost:8765/%s.html'%sys.argv[1];e=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=3)
    await ctx.add_init_script("""localStorage.setItem('lumina-gfx','2');window.RB={};window.RBN={};window.RBP='start';for(const[P,k]of[[CanvasRenderingContext2D.prototype,'getImageData'],[HTMLCanvasElement.prototype,'toDataURL']]){const f=P[k];P[k]=function(){const c=k==='toDataURL'?this:this.canvas,q=k==='toDataURL'?this.getContext('2d'):this;if(q&&!q.getContextAttributes().willReadFrequently&&c.width*c.height>128*129){const s=(new Error).stack.split('\\n').slice(2,6).map(x=>(x.trim().match(/^at (?:Object\\.|Array\\.)?([\\w$.]+)/)||[])[1]||'?').join('<')+' '+c.width+'x'+c.height;const o=RB[RBP]=RB[RBP]||{};o[s]=(o[s]||0)+1}return f.apply(this,arguments)}}""");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,e,'A',sv('m','rk',120,'main',[],900000,70,{'basic':9,'aid':1,'hsp':10,'bb':10,'bash':10,'mag':10}));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    await E("(()=>{me.tut=9;me.god=1;const o=Object.keys(IT);for(let i=0;i<60;i++){const id=o[(i*37)%o.length];if(IT[id])me.inv.push({u:'z'+i,id,q:1,r:0})}for(const s of['weapon','armor','head','wing']){const k=o.filter(k=>IT[k].sl===s&&canJob(IT[k],me.c)&&(IT[k].lv||0)<=120).pop();if(k){const x={u:'q'+k,id:k,n:1,q:1,r:9};me.inv.push(x);equip(x)}}return 0})()")
    for mp in['forest','field','starfall','field','dungeon','volcano','mushwood','peak','field']:
      await A.evaluate("k=>window.RBP=k",'enter '+mp);await E("(setMap('%s'),0)"%mp);await A.wait_for_timeout(3500)
      await A.evaluate("k=>window.RBP=k",'fight '+mp)
      for i in range(4):await E("(()=>{const m=[...mobs.values()].filter(m=>!m.dead).sort((a,b)=>Math.hypot(a.x-me.x,a.y-me.y)-Math.hypot(b.x-me.x,b.y-me.y))[0];if(m){me.x=me.tx=m.x-40;me.y=me.ty=m.y;me.at=m.id;me.hp=9e4;me.sp=9e3;try{useSk(['bb','hsp','mag','bash'][%d])}catch(e){}}return 0})()"%i);await A.wait_for_timeout(700)
    for q in('invUI()','skillUI()','questUI()','albumUI()','achUI()'):
      await A.evaluate("k=>window.RBP=k",'window '+q)
      try:await E("(closeDlg(),%s,0)"%q)
      except Exception:pass
      await A.wait_for_timeout(900)
    r=await A.evaluate("()=>RB");n=0
    for k,v in r.items():
      print(k);[print('    ',c,x) for x,c in sorted(v.items(),key=lambda z:-z[1])[:9]]
    await b.close()
asyncio.run(m())
