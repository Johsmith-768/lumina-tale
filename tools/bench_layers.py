"""What lies on the screen for the graphics chip: compositor layers over the game picture, and the script cost of each part of a frame. python3 tools/bench_layers.py PAGE [map] [x,y]"""
import asyncio,sys
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
MP=sys.argv[2] if len(sys.argv)>2 else'starfall';XY=sys.argv[3] if len(sys.argv)>3 else'1300,1100'
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();h.U='http://localhost:8765/%s.html'%sys.argv[1];e=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=3);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,e,'A',sv('m','rk',120,'main',[],900000,70));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);await E("(me.tut=9,me.god=1,warp('%s',%s),0)"%(MP,XY));await A.wait_for_timeout(8000)
    c=await ctx.new_cdp_session(A);L=[];c.on('LayerTree.layerTreeDidChange',lambda d:L.append(d));await c.send('DOM.enable');await c.send('LayerTree.enable');await A.wait_for_timeout(1500)
    ls=[l for l in(L[-1].get('layers')or[]) if l.get('drawsContent')];tot=0
    for l in ls:
      r=await c.send('LayerTree.compositingReasons',{'layerId':l['layerId']});nm=''
      if l.get('backendNodeId'):
        try:
          n=(await c.send('DOM.describeNode',{'backendNodeId':l['backendNodeId']}))['node'];at=n.get('attributes',[]);nm=n['nodeName']+''.join('#'+at[i+1] if at[i]=='id' else '' for i in range(0,len(at),2))
        except Exception:pass
      tot+=l['width']*l['height'];print('  ',nm,int(l['width']),'x',int(l['height']),'paints',l['paintCount'],','.join(r.get('compositingReasonIds',[]))[:90])
    print(sys.argv[1],'layers',len(ls),'area',round(tot/360/748,2),'screens')
    r=await E("(()=>{const N={};const w=(n,f)=>function(){const t=performance.now();try{return f.apply(this,arguments)}finally{const q=N[n]=N[n]||[0,0];q[0]++;q[1]+=performance.now()-t}};label=w('label',label);npcTag=w('npcTag',npcTag);drawMob=w('drawMob',drawMob);drawPlayer=w('drawPlayer',drawPlayer);drawDeco=w('drawDeco',drawDeco);numPut=w('numPut',numPut);mobSprite=w('mobSprite',mobSprite);if(typeof mmDraw!=='undefined')mmDraw=w('mmDraw',mmDraw);hud=w('hud',hud);const a=performance.now();for(let i=0;i<300;i++)draw0();const d=(performance.now()-a)/300;return[d.toFixed(2),Object.entries(N).map(([k,v])=>k+' x'+(v[0]/300).toFixed(1)+' '+(v[1]/300).toFixed(3)).join(' | ')]})()");print('   draw0 ms',r);await b.close()
asyncio.run(m())
